#!/usr/bin/env python3
"""Run the standalone game, asset and browser checks in release order."""

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SUITES = (
    'first_passage', 'consolidation', 'construction', 'combat', 'adventures', 'progression',
    'pilot_resource_states',
    'capabilities', 'expedition', 'economy', 'voyage_edges', 'pilot_assets', 'pilot_terrain', 'pilot_deck',
)


def run(label, *command, source=None):
    print(f'\n{label}', flush=True)
    subprocess.run(command, cwd=ROOT, input=source, text=True, check=True)


def main():
    python = (sys.executable, '-B')
    run('HTML autonome', *python, 'tools/embed.py', '--check')
    html = (ROOT / 'index.html').read_text()
    script = html.split('<script>', 1)[1].split('</script>', 1)[0]
    run('Syntaxe JavaScript', 'node', '--check', source=script)
    for suite in SUITES:
        run(f'Chromium · {suite}', *python, f'tests/test_{suite}.py')
    run('Préparation des sprites', *python, '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_prepare_assets.py')
    run('Sprites incorporés', *python, 'tools/prepare_assets.py', '--check')


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.returncode) from None
