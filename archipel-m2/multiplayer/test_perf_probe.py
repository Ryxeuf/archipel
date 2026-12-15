"""Maintainer-controlled opt-in diagnostics contract; not a real browser benchmark."""
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent
for args in ([],["--enabled"]):
    subprocess.run(["node","test_perf_probe.cjs",*args],cwd=root,check=True,timeout=60)
