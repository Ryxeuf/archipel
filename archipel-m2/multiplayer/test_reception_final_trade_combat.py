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

world["ship"].update(x=52,y=85,gold=10000)
world["ship"]["inv"]["wood"] = 10
world["seen"]["p0"] = True
order = dict(kind="crew", orders=[dict(action="trade", args=["wood","sell",40,"p0"])])
normal = execute(world, order)["world"]
assert normal["ship"]["inv"]["wood"] == 5 and normal["ship"]["gold"] > 10000
world["combat"]["stage"] = "engaged"
result = execute(world, order)
assert result["world"] == world, "Port trade allowed during combat"
