"""DA08-002 · Afficher les heures de vivres restantes."""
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
check('Vivres 5','60 h');
s.foodHours=1;
check('59 h');
s.inv.food=1;
check('11 h','Vivres faibles');
s.inv.food=0;
check('0 h','Vivres épuisés');
absent('-1 h')
'''
result = subprocess.run(['node', '-e', probe + function + scenario], timeout=10)
if result.returncode != 42:
    result.check_returncode()
assert result.returncode == 0, 'DA08-002 missing behavior'
