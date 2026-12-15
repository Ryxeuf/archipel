"""Trusted aggregate M2 regression runner; works from any current directory."""
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
for command in (["node","test_motion.cjs"],
                [sys.executable,"-B","test_atlas.py"],
                [sys.executable,"-B","test_positions.py"],
                [sys.executable,"-B","test_navigation_http.py"]):
    print("CHECK", command, flush=True)
    subprocess.run(command, cwd=root, check=True, timeout=25)
print("M2 regression suite PASS")
