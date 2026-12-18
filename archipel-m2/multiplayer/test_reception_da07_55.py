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
const s=W.ship, normal=()=>!read().includes('Vivres faibles')&&!read().includes('Vivres épuisés');
let pass=normal();
s.inv.food=3; s.foodHours=23.99;
pass=pass&&normal();
s.foodHours=24;
pass=pass&&read().includes('Vivres faibles');
s.inv.food=1; s.foodHours=0;
pass=pass&&read().includes('Vivres faibles');
s.inv.food=0;
pass=pass&&read().includes('Vivres épuisés')&&!read().includes('Vivres faibles');
s.inv.food=5;
pass=pass&&normal();
console.log(pass && read().includes('Coque') && read().includes('Vivres'));
'''
result = subprocess.check_output(['node', '-e', probe + hud + scenario], text=True, timeout=8)
assert result.strip() == 'true', 'Missing HUD food warning'
