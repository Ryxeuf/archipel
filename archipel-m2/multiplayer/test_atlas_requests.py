"""Trusted regression for malformed internal atlas request collections."""
import copy
import json
from pathlib import Path
import subprocess

root=Path(__file__).resolve().parent
world=json.loads(subprocess.check_output(["node","test_spawn.cjs"],cwd=root,timeout=20))
world["playerScene"]=None

def atlas(requests):
    packet=dict(world=copy.deepcopy(world),seconds=0,phase=0,idle=0,
                command=dict(kind="atlas",fresh=False,requests=requests))
    return json.loads(subprocess.check_output(["node","navigation.cjs"],
        cwd=root,input=json.dumps(packet)+"\n",text=True,timeout=10))

normal=atlas(["1,0"])
assert "world" in normal and not normal.get("error"), ("valid",normal.get("error"))
empty=atlas([])
assert "world" in empty and not empty.get("error"), ("empty",empty.get("error"))
for requests in (None, {}, 5, "1,0"):
    result=atlas(requests)
    assert "world" in result and not result.get("error"), ("malformed",requests,result.get("error"))
    assert result["world"]==empty["world"], ("malformed not ignored",requests)
mixed=atlas([None, 42, {}, "1,0", "bogus", "999,999"])
assert "world" in mixed and not mixed.get("error"), ("mixed",mixed.get("error"))
assert mixed["world"]==normal["world"], "invalid elements must be ignored"
print("Atlas malformed requests PASS")
