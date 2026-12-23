#!/usr/bin/env python3
"""Run standalone or multiplayer checks from the repository."""

import argparse
import os
from pathlib import Path
import shutil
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


def solo():
    python = (sys.executable, '-B')
    run('HTML autonome', *python, 'tools/embed.py', '--check')
    html = (ROOT / 'index.html').read_text()
    script = html.split('<script>', 1)[1].split('</script>', 1)[0]
    run('Syntaxe JavaScript', 'node', '--check', source=script)
    for suite in SUITES:
        run(f'Chromium · {suite}', *python, f'tests/test_{suite}.py')
    run('Préparation des sprites', *python, '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_prepare_assets.py')
    run('Sprites incorporés', *python, 'tools/prepare_assets.py', '--check')


M2 = ROOT / 'archipel-m2' / 'multiplayer'
# Pin the delivered behaviours. Future acceptance specs may be red before delivery.
RECEPTIONS = """
    noscript accessibility queue_crew queue_menu queue_missions
    final_course_id final_route_manual final_trade_combat
    da07_54 da07_55 da07_56 da07_57
    da08_01 da08_02 da08_03 da08_04 da08_05 da08_06 da08_07 da08_08 da08_09 da08_10
    da09_01 da09_02 da09_04 da09_06 da09_07 da09_09
    da12_01 da12_02 da12_03 da12_04
""".split()


def multiplayer(suite):
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE', '0') not in ('', '0'):
        raise SystemExit('M2 tests require Python assertions. Unset PYTHONOPTIMIZE and remove -O.')
    python = [sys.executable, '-B']
    if suite == 'e2e':
        if not shutil.which('chromedriver'):
            raise SystemExit('Missing chromedriver in PATH. Install a driver matching Chrome or Chromium.')
        for options in ([], ['--enabled'], ['--voyage', '8'], ['--encounters']):
            run('M2 Chromium ' + ' '.join(options), *python, M2 / 'test_perf_chromium.py', *options)
        return
    scripts = ['test_m2_regressions.py']
    if suite == 'm2':
        scripts += [
            'test_course_guard.py', 'test_adventure_course.py', 'test_atlas_requests.py', 'test_crew_orders.py',
            'test_offline_restart.py', 'test_knowledge_http.py', 'test_exchange_http.py', 'test_contract_http.py',
            'test_social_http.py',
            'test_perf_collector.py', 'test_perf_render.py', 'test_perf_network.py',
            'test_perf_probe.py', 'test_geography_order.cjs', 'test_geography_candidate.cjs', 'test_geography_v3.cjs', 'test_geography_v3.py',
        ]
        scripts += [f'test_reception_{name}.py' for name in RECEPTIONS]
    elif suite == 'receptions':
        scripts = sorted(p.name for p in M2.glob('test_reception_*.py'))
        if not scripts:
            raise SystemExit('No M2 acceptance scripts found')
    failures = []
    for script in scripts:
        command = ['node'] if script.endswith('.cjs') else python
        result = subprocess.run([*command, script], cwd=M2, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True)
        if result.returncode:
            print(f'FAIL {script} ({result.returncode})', file=sys.stderr)
            print(result.stdout, file=sys.stderr)
            failures.append(script)
    if failures:
        raise SystemExit(f'{len(failures)}/{len(scripts)} failed: ' + ', '.join(failures))
    print(f'{suite}: {len(scripts)} passed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('suite', nargs='?', default='solo',
                        choices=('solo', 'fast', 'm2', 'receptions', 'e2e'),
                        help='solo (default), fast M2, m2 CI, all receptions including backlog, e2e Chromium')
    suite = parser.parse_args().suite
    if suite == 'solo':
        solo()
    else:
        multiplayer(suite)


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.returncode) from None
