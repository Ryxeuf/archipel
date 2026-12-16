"""Protected independent assertion, with a bound on the Node process."""
from pathlib import Path
import subprocess

result = subprocess.run(["node", "test_perf_collector.cjs"],
                        cwd=Path(__file__).parent, timeout=10)
assert result.returncode == 0, "collector contract"
