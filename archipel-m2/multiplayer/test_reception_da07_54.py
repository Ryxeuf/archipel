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
const check=v=>read().includes('Distance '+v+' u');
// Keep a placeholder at rest so the HUD does not change its number of cells.
const idle=()=>read().includes('Distance —');
let pass=idle();
W.ship.target={manual:true,x:5,y:7};
pass=pass&&check(5);
W.ship.x=5;
pass=pass&&check(4);
W.ship.target={id:'port',x:5,y:16};
pass=pass&&check(13);
W.ship.target=null;
pass=pass&&idle();
console.log(pass && read().includes('Coque') && read().includes('Vivres'));
'''
result = subprocess.check_output(['node', '-e', probe + hud + scenario], text=True, timeout=8)
assert result.strip() == 'true', 'Missing dynamic HUD distance'
