"""Suivre le pourcentage du trajet en cours."""
# devpilot-cases-v1 [["manual_short","archipel-m2/multiplayer/navigation.cjs",5,"Measure the accepted manual course from the ship to its final target."],["manual_clipped","archipel-m2/multiplayer/navigation.cjs",240,"600 requested. Recompute from the clipped target AFTER both coordinates change. Do not reuse the original distance."],["named","archipel-m2/multiplayer/navigation.cjs",100,"Named destinations also need the distance. Use the common accepted path after capability validation."],["quarter","archipel-m2/multiplayer/play.html",1,"Round and clamp the fraction traveled, not the remaining distance. Support manual targets."],["eta","archipel-m2/multiplayer/play.html",1,"Append to the ordinary status. Keep destination and remaining seconds. Never return the new indicator alone."],["lower_bound","archipel-m2/multiplayer/play.html",1,"Round and clamp the fraction traveled, not the remaining distance. Support manual targets."],["arrival","archipel-m2/multiplayer/play.html",1,"Round and clamp the fraction traveled, not the remaining distance. Support manual targets."],["invalid","archipel-m2/multiplayer/play.html",1,"Hide the new indicator for this case. Preserve ordinary status, combat and old saves."],["legacy","archipel-m2/multiplayer/play.html",1,"Hide the new indicator for this case. Preserve ordinary status, combat and old saves."],["idle","archipel-m2/multiplayer/play.html",1,"Hide the new indicator for this case. Preserve ordinary status, combat and old saves."]]
from pathlib import Path
import subprocess

import json
import math
directory=Path(__file__).parent
world=json.loads(subprocess.check_output(['node','test_spawn.cjs'],cwd=directory,stderr=subprocess.PIPE,timeout=10))
world['playerScene']=None
x,y=world['ship']['x'],world['ship']['y']
world['ship']['x']=x+100
world['time']=31
values=[]
for command,expected in [
    (dict(kind='course',x=x+103,y=y+4),5),
    (dict(kind='course',x=x+600,y=y),240),
    (dict(kind='course',id='p0'),100),
]:
    command.update(initialDistance=9999,departureHour=9999)
    packet=dict(world=world,command=command,seconds=0,phase=0,idle=0)
    result=json.loads(subprocess.check_output(['node','navigation.cjs'],cwd=directory,
        stderr=subprocess.PIPE,input=json.dumps(packet)+'\n',text=True,timeout=10))
    if result.get('reason') or not result.get('world'):
        raise RuntimeError('invalid navigation fixture')
    target=result['world']['ship']['target']
    distance=math.hypot(target['x']-world['ship']['x'],target['y']-y)
    if not math.isclose(distance,expected):
        raise RuntimeError('navigation distance changed')
    value=target.get('initialDistance')
    if type(value) not in (float,int) or not -1e12<=value<=1e12:
        value=None
    values.append(value)

source=Path(__file__).with_name('play.html').read_text()
start=source.index('function sailingStatus(')
function=source[start:source.index('function updateCoastalPassage(',start)]
probe=r'''
const W={time:30,combat:{stage:'idle'},ship:{x:0,y:0}}, COMBAT_TITLE='Combat';
const displayedShip=()=>W.ship,docked=()=>null,island=()=>({name:'Port-Libre'});
const dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y),navigationSpeed=()=>1;
const results=[];
function has(text){results.push(Number(sailingStatus().includes(text)))}
function lacks(text){results.push(Number(!sailingStatus().includes(text)))}
'''
scenario=r'''
W.ship.target={manual:true,x:75,y:0,initialDistance:100};
has('Trajet 25 %');has('75 s');
W.ship.x=-60;has('Trajet 0 %');
W.ship.x=74.8;has('Trajet 100 %');
W.ship.target.initialDistance=0;lacks('Trajet');
delete W.ship.target.initialDistance;lacks('Trajet');
W.ship.target=null;lacks('Trajet');
'''
output=subprocess.check_output(
    ['node','-e',probe+function+'\n'+scenario+'\nconsole.log(JSON.stringify(results))'],
    stderr=subprocess.PIPE,timeout=10)
flags=json.loads(output)
if (not isinstance(flags,list) or len(flags)!=7
        or any(type(v) is not int or v not in (0,1) for v in flags)):
    raise RuntimeError('invalid navigation observations')
values.extend(flags)
print('DEVPILOT_VALUES_V1 '+json.dumps(values,allow_nan=False),flush=True)
assert values==[5, 240, 100, 1, 1, 1, 1, 1, 1, 1], 'DA09-009 missing behavior'
