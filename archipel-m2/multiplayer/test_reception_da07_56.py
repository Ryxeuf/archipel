from pathlib import Path
import subprocess

source = Path(__file__).with_name('play.html').read_text()
hud = source[source.index('function renderGameHud()'):source.index('function renderScene(')]
probe = r'''
const nodes={}, $=id=>nodes[id]??={setAttribute(){}};
const paused=false, deckVisible=()=>false, deckChartVisible=()=>false, chartVisible=()=>true;
const CONFIG={foodPersonHours:24}, W={time:1,ship:{x:2,y:3,hp:80,gold:7,crew:1,inv:{food:8},foodHours:0}};
let used=2, limit=10;
const load=()=>used, capacity=()=>limit, seaDistance=n=>Math.round(n)+' u';
function read(){
  renderGameHud();
  return $('playHud').innerHTML.replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim();
}
'''
scenario = r'''
const check=msg=>read().includes(used+'/'+limit)&&read().includes(msg);
let pass=check('8 u libres');
used=0; pass=pass&&check('10 u libres');
used=10; pass=pass&&check('Cale pleine');
used=12; pass=pass&&check('Cale pleine')&&!read().includes('-2');
limit=20; pass=pass&&check('8 u libres');
console.log(pass && read().includes('Coque') && read().includes('Vivres'));
'''
result = subprocess.check_output(['node', '-e', probe + hud + scenario], text=True, timeout=8)
assert result.strip() == 'true', 'Missing HUD free capacity'
