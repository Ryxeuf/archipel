"""Chronométrer les heures de jeu depuis le départ."""
from pathlib import Path
import subprocess

import json
import math
directory=Path(__file__).parent
world=json.loads(subprocess.check_output(['node','test_spawn.cjs'],cwd=directory,timeout=10))
world['playerScene']=None
x,y=world['ship']['x'],world['ship']['y']
world['ship']['x']=x+100
world['time']=31
for command,expected in [
    (dict(kind='course',x=x+103,y=y+4),5),
    (dict(kind='course',x=x+600,y=y),240),
    (dict(kind='course',id='p0'),100),
]:
    command.update(initialDistance=9999,departureHour=9999)
    packet=dict(world=world,command=command,seconds=0,phase=0,idle=0)
    result=json.loads(subprocess.check_output(['node','navigation.cjs'],cwd=directory,
        input=json.dumps(packet)+'\n',text=True,timeout=10))
    if result.get('reason') or not result.get('world'):
        raise RuntimeError('invalid navigation fixture')
    target=result['world']['ship']['target']
    distance=math.hypot(target['x']-world['ship']['x'],target['y']-y)
    if not math.isclose(distance,expected):
        raise RuntimeError('navigation distance changed')
    value=target.get('departureHour')
    assert type(value) in (float,int) and math.isclose(value,31), 'DA09-010 missing behavior'

source=Path(__file__).with_name('play.html').read_text()
start=source.index('function sailingStatus(')
function=source[start:source.index('function updateCoastalPassage(',start)]
probe=r'''
const W={time:30,combat:{stage:'idle'},ship:{x:0,y:0}}, COMBAT_TITLE='Combat';
const displayedShip=()=>W.ship,docked=()=>null,island=()=>({name:'Port-Libre'});
const dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y),navigationSpeed=()=>1;
function has(text){if(!sailingStatus().includes(text))process.exit(42)}
function lacks(text){if(sailingStatus().includes(text))process.exit(42)}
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
result=subprocess.run(['node','-e',probe+function+'\n'+scenario],timeout=10)
if result.returncode!=42:
    result.check_returncode()
assert result.returncode==0, 'DA09-010 missing behavior'
