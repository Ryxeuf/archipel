"""Isolated PERF-01B oracle. Runs both activation states."""
from pathlib import Path
import subprocess

for options in ([],["--enabled"]):
    outcome = subprocess.run(["node","test_perf_render.cjs",*options],
                             cwd=Path(__file__).parent,timeout=30)
    assert outcome.returncode == 0, "opt-in render probe"
