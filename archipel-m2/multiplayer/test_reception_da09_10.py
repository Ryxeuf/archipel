"""Chronométrer les heures de jeu depuis le départ."""
# devpilot-cases-v1 [["manual_short","archipel-m2/multiplayer/navigation.cjs",31,"Store absolute world time on the final accepted target. Ignore client departureHour, including for named courses."],["manual_clipped","archipel-m2/multiplayer/navigation.cjs",31,"Store absolute world time on the final accepted target. Ignore client departureHour, including for named courses."],["named","archipel-m2/multiplayer/navigation.cjs",31,"Store absolute world time on the final accepted target. Ignore client departureHour, including for named courses."],["elapsed","archipel-m2/multiplayer/play.html",1,"Use nonnegative whole elapsed hours across midnight. Zero is a valid departure."],["eta","archipel-m2/multiplayer/play.html",1,"Append to the ordinary status. Keep destination and remaining seconds. Never return the new indicator alone."],["zero","archipel-m2/multiplayer/play.html",1,"Use nonnegative whole elapsed hours across midnight. Zero is a valid departure."],["future","archipel-m2/multiplayer/play.html",1,"Use nonnegative whole elapsed hours across midnight. Zero is a valid departure."],["combat","archipel-m2/multiplayer/play.html",1,"Hide the new indicator for this case. Preserve ordinary status, combat and old saves."],["legacy","archipel-m2/multiplayer/play.html",1,"Hide the new indicator for this case. Preserve ordinary status, combat and old saves."],["idle","archipel-m2/multiplayer/play.html",1,"Hide the new indicator for this case. Preserve ordinary status, combat and old saves."]]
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
    value=target.get('departureHour')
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
W.ship.target={manual:true,x:75,y:0,departureHour:23};
has('En route depuis 7 h');has('75 s');
W.ship.target.departureHour=0;has('En route depuis 30 h');
W.ship.target.departureHour=35;has('En route depuis 0 h');
W.combat.stage='engaged';lacks('En route depuis');
W.combat.stage='idle';delete W.ship.target.departureHour;lacks('En route depuis');
W.ship.target=null;lacks('En route depuis');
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
assert values==[31, 31, 31, 1, 1, 1, 1, 1, 1, 1], 'DA09-010 missing behavior'
