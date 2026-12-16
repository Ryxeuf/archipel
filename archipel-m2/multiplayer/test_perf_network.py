"""Isolated PERF-01C oracle. Runs both activation states."""
from pathlib import Path
import subprocess

for options in ([],["--enabled"]):
    outcome = subprocess.run(["node","test_perf_network.cjs",*options],
                             cwd=Path(__file__).parent,timeout=30)
    assert outcome.returncode == 0, "network probe"
