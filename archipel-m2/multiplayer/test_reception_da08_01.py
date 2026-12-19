"""DA08-001 · Signaler les avaries critiques."""
from pathlib import Path
import subprocess

source = Path(__file__).with_name('play.html').read_text()
start = source.index('function renderGameHud(')
function = source[start:source.index('function renderScene(', start)]
probe = r'''
const nodes={},$=id=>nodes[id]??={setAttribute(){}}, clean=x=>x.replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim();
function check(...terms){const v=read();for(const t of terms)if(!v.includes(t))process.exit(42)}
function absent(...terms){const v=read();for(const t of terms)if(v.includes(t))process.exit(42)}

const s={hp:40,gold:3,crew:1,inv:{food:5},foodHours:0},W={ship:s,time:2},CONFIG={foodPersonHours:24},paused=false;
const load=()=>4,capacity=()=>10,chartVisible=()=>true,deckVisible=()=>false,deckChartVisible=()=>false;
function read(){renderGameHud();return clean($('playHud').innerHTML)}
'''
scenario = r'''
s.hp=25;
 check('25 %','Coque critique');
s.hp=50;
check('Coque endommagée');
absent('Coque critique');
s.hp=51;
absent('Coque endommagée','Coque critique')
'''
result = subprocess.run(['node', '-e', probe + function + scenario], timeout=10)
if result.returncode != 42:
    result.check_returncode()
assert result.returncode == 0, 'DA08-001 missing behavior'
