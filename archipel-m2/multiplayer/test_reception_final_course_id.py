"""Independent behavioral reception; execute against actual navigation rules."""
import copy
import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
world = json.loads(subprocess.check_output(["node", "test_spawn.cjs"], cwd=root, timeout=20))
world["playerScene"] = None
world["ship"]["target"] = None

def execute(initial, command):
    packet = dict(world=copy.deepcopy(initial), seconds=0, phase=0, idle=0, command=command)
    result = json.loads(subprocess.check_output(["node", "navigation.cjs"], cwd=root,
        input=json.dumps(packet)+"\n", text=True, timeout=10))
    assert "world" in result and not result.get("error"), result
    return result

for bad in (0, False, [], {}, 123):
    result = execute(world, dict(kind="course", id=bad, x=150, y=85))
    assert result.get("reason") and result["world"] == world, "Malformed destination identifier accepted"
valid = execute(world, dict(kind="course", x=150, y=85))
assert not valid.get("reason") and valid["world"]["ship"]["target"]["manual"]
