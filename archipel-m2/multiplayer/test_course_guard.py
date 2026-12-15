"""Trusted B03 regression; baseline intentionally rejects this test until guard is fixed."""
import copy
import json
import math
import os
from pathlib import Path
import subprocess

os.chdir(Path(__file__).resolve().parent)
world = json.loads(subprocess.check_output(["node", "test_spawn.cjs"], timeout=20))
world["playerScene"] = None
world["ship"]["target"] = None
limit = 2**53 - 1

def course(x, y, initial=world):
    packet = dict(world=copy.deepcopy(initial), seconds=0, phase=0, idle=0,
                  command=dict(kind="course", x=x, y=y))
    result = json.loads(subprocess.check_output(
        ["node", "navigation.cjs"], input=json.dumps(packet)+"\n",
        text=True, timeout=10))
    assert not result.get("error"), result
    return result

for x,y in [(limit+1,85),(-limit-1,85),(52,limit+1),(52,-limit-1),(1e308,1e308)]:
    previous = copy.deepcopy(world)
    previous["ship"]["target"] = {"x":60,"y":85,"manual":True}
    result = course(x,y,previous)
    assert result.get("reason") and result["world"]["ship"]["target"] == previous["ship"]["target"], ("extreme",x,y,result.get("reason"))

for x,y in [(150.25,85.5),(-85.72,90.125),(52.5,85.25),(150,85),(limit,85),(-limit,85),(52,limit),(52,-limit)]:
    result = course(x,y)
    assert not result.get("reason"), ("valid",x,y,result.get("reason"))
    target = result["world"]["ship"]["target"]
    dx,dy = x-world["ship"]["x"], y-world["ship"]["y"]
    distance = math.hypot(dx,dy)
    fraction = min(1,240/distance)
    assert target and target.get("manual") and math.isclose(target["x"],world["ship"]["x"]+dx*fraction,abs_tol=1e-7) and math.isclose(target["y"],world["ship"]["y"]+dy*fraction,abs_tol=1e-7), ("clamp",x,y,target)

print("M2 course magnitude guard PASS")
