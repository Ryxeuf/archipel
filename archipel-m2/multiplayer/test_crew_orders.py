"""Independent regression for malformed internal crew-order envelopes."""
import copy
import json
from pathlib import Path
import subprocess

root=Path(__file__).resolve().parent
world=json.loads(subprocess.check_output(["node","test_spawn.cjs"],cwd=root,timeout=20))

def crew(orders):
    packet=dict(world=copy.deepcopy(world),seconds=0,phase=0,idle=0,
                command=dict(kind="crew",orders=orders))
    return json.loads(subprocess.check_output(["node","navigation.cjs"],
        cwd=root,input=json.dumps(packet)+"\n",text=True,timeout=10))

empty=crew([])
assert "world" in empty and not empty.get("error"), ("empty",empty.get("error"))
# A malformed collection must behave exactly like no orders.
for orders in (None, {}, 5, "invalid"):
    result=crew(orders)
    assert "world" in result and not result.get("error"), ("collection",orders,result.get("error"))
    assert result["world"]==empty["world"], ("collection mutated world",orders)
# Test a harmless valid dispatch (unknown action is ignored by perform).
# Verify valid effective order separately using stop-independent role update
# only if the existing fixture exposes such a valid action; this oracle
# deliberately makes no assumptions about service-port or crew availability.
valid={"action":"unknown-for-regression","args":[]}
normal=crew([valid])
assert normal["world"]==empty["world"]
mixed=crew([None, 42, [], "bad", {}, {"action":None,"args":[]},
            {"action":"trade","args":None},valid])
assert "world" in mixed and not mixed.get("error"), ("mixed",mixed.get("error"))
assert mixed["world"]==normal["world"], "invalid envelopes changed the world"
print("Crew order envelopes PASS")
