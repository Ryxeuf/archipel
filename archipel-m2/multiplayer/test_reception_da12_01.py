"""Accorder le nombre de personnes à bord."""
from pathlib import Path
import subprocess

source=Path(__file__).with_name('play.html').read_text()
start=source.index('function expeditionMetrics(')
function=source[start:source.index('function expeditionCargo(',start)]
probe=r'''
const nodes={},$=id=>nodes[id]??={setAttribute(){}}, clean=x=>x.replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim();
function check(...terms){const v=read();for(const t of terms)if(!v.includes(t))process.exit(42)}
function absent(...terms){const v=read();for(const t of terms)if(v.includes(t))process.exit(42)}

const W={ship:{hp:72,crew:1,inv:{food:5},gold:50}},DAY_HOURS=24,CONFIG={foodPersonHours:24},seaNumber={format:String};
let used=7;
const load=()=>used,capacity=()=>10,seaDistance=String,seaTime=String,navigationSpeed=()=>1,hullModel=()=>({label:'Sloop'}),fittingLocation=()=>false;
const document={createElement:()=>({append(...a){this.text=a.map(x=>x.textContent).join(' ')}})};
$('expeditionMetrics').replaceChildren=(...a)=>out=a.map(x=>x.text).join('|');
let out;
const e={distance:25,seconds:10,autonomyHours:24,dailyFishing:2,woodUsed:0,repairAmount:0,foodUsed:4,fishCaught:1,wages:20,unpaidWages:0,weather:[]};
function read(advanced=true){expeditionMetrics(e,advanced);return out}
'''
scenario=r'''
for(const mode of [false,true]){
  for(const crew of [0,1,3,0]){
    W.ship.crew=crew;
    const rows=read(mode).split('|');
    if(!rows.includes('Personnes à bord '+(crew+1)+(crew?' personnes':' personne')))process.exit(42);
    if(!crew&&!rows.includes('Équipage Capitaine seul'))process.exit(42);
  }
}
'''
result=subprocess.run(['node','-e',probe+function+'\n'+scenario],timeout=10)
if result.returncode!=42:
    result.check_returncode()
assert result.returncode==0, 'DA12-001 missing behavior'
