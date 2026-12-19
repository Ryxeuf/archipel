"""Déduire les arrivages du besoin commercial."""
from pathlib import Path
import subprocess

source=Path(__file__).with_name('play.html').read_text()
start=source.index('function renderMarketEconomy(')
function=source[start:source.index('function bestObservedTrade(',start)]
probe=r'''
const nodes={},$=id=>nodes[id]??={setAttribute(){}}, clean=x=>x.replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim();
function check(...terms){const v=read();for(const t of terms)if(!v.includes(t))process.exit(42)}
function absent(...terms){const v=read();for(const t of terms)if(v.includes(t))process.exit(42)}

const port={id:'a',stock:{wood:1,food:4,iron:2}},GOODS=['wood','food','iron'],NAMES={wood:'Bois',food:'Vivres',iron:'Fer'};
const marketProfile=()=>({production:'wood',targets:{wood:8,food:10,iron:3},output:2}),recordMarketObservation=()=>{},ECONOMY={interval:6,merchantSpeed:1},CONFIG={npcSpeed:1},W={npcs:[]};
const esc=String,marketHistory=()=>[],regionalIncoming=()=>[],dist=()=>2,seaDuration=String,merchantSourceLabel=()=> 'Port';
function read(){renderMarketEconomy(port);return clean($('marketEconomyBody').innerHTML)}
'''
scenario=r'''
const before=JSON.stringify(port);
check('reste 6 u','reste 1 u');
W.npcs=Array.from({length:5},(_,i)=>({name:'Navire'+i,goods:'food',qty:1,target:'a'}));
W.npcs.push({name:'Fer',goods:'iron',qty:10,target:'a'},{goods:'food',qty:5,target:'b'});
check('manque 6 u · reste 1 u','manque 1 u · reste 0 u');
if(JSON.stringify(port)!==before)process.exit(42);
W.npcs=[];port.stock.food=10;port.stock.iron=3;absent('reste ');
'''
result=subprocess.run(['node','-e',probe+function+'\n'+scenario],timeout=10)
if result.returncode!=42:
    result.check_returncode()
assert result.returncode==0, 'DA09-008 missing behavior'
