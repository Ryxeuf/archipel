#!/bin/sh
set -eu
cd -P "$(dirname "$0")"

fail() {
    echo "$1" >&2
    exit 1
}

exec 9>"$(git rev-parse --git-path archipel-deploy.lock)"
flock -n -E 75 9 || {
    code=$?
    [ "$code" -eq 75 ] && exit 0
    exit "$code"
}

branch=$(git symbolic-ref --quiet --short HEAD) || fail "HEAD détachée"
[ "$branch" = main ] || fail "Branche main requise"
changes=$(git status --porcelain --untracked-files=no)
[ -z "$changes" ] || fail "Fichiers suivis modifiés"

export GIT_TERMINAL_PROMPT=0
export GIT_SSH_COMMAND="${GIT_SSH_COMMAND:-ssh -o BatchMode=yes}"

git pull --quiet --no-rebase --ff-only origin main

commit=$(git rev-parse HEAD)
remote=$(git rev-parse FETCH_HEAD)
[ "$commit" = "$remote" ] || fail "Commits locaux détectés"

marker=$(git rev-parse --git-path archipel-deployed)

if [ "${1:-}" != "--force" ] && [ -f "$marker" ] &&
   [ "$(cat "$marker")" = "$commit" ]; then
    exit 0
fi

printf '%s Déploiement %.12s\n' "$(date -u '+%FT%TZ')" "$commit"

docker compose config --quiet

rm -f "$marker"

docker compose up -d --build --force-recreate \
    --wait --wait-timeout 120 app m2

printf '%s\n' "$commit" > "$marker.tmp"
mv -f "$marker.tmp" "$marker"

echo "Archipel déployé avec succès"