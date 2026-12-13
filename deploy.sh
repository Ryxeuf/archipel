#!/bin/sh
# Met à jour le clone qui contient ce script, y compris depuis cron.
set -eu
cd -P "$(dirname "$0")"

# Le noyau libère le verrou même si le processus est interrompu.
exec 9>"$(git rev-parse --git-path archipel-deploy.lock)"
if flock -n -E 75 9; then
    :
else
    status=$?
    [ "$status" -eq 75 ] && exit 0
    exit "$status"
fi

if [ "$(git symbolic-ref --quiet --short HEAD)" != main ]; then
    echo "Déploiement interrompu : le clone doit être sur main." >&2
    exit 1
fi
if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
    echo "Déploiement interrompu : des fichiers suivis ont été modifiés." >&2
    exit 1
fi

export GIT_TERMINAL_PROMPT=0
export GIT_SSH_COMMAND="${GIT_SSH_COMMAND:-ssh -o BatchMode=yes}"
avant=$(git rev-parse HEAD)
git pull --quiet --no-rebase --ff-only origin main
apres=$(git rev-parse HEAD)
if [ "$apres" != "$(git rev-parse FETCH_HEAD)" ]; then
    echo "Déploiement interrompu : main contient des commits locaux." >&2
    exit 1
fi
if [ "$avant" != "$apres" ]; then
    printf '%s Archipel mis à jour : %.12s -> %.12s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" "$avant" "$apres"
fi

# En cas d'échec, la prochaine exécution doit réessayer même sans nouveau commit.
revision=$(git rev-parse --git-path archipel-deployed)
if [ ! -f "$revision" ] || [ "$(cat "$revision")" != "$apres" ]; then
    docker compose up -d --build --wait --wait-timeout 90
    printf '%s\n' "$apres" > "$revision"
fi
