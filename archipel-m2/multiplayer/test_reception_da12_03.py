"""Compter les lots complets par marché."""
from pathlib import Path
import subprocess

source=Path(__file__).with_name('play.html').read_text()
start=source.index('function renderTradeBook(')
function=source[start:source.index('function openTradeBook(',start)]
probe=r'''
const nodes={},$=id=>nodes[id]??={setAttribute(){}}, clean=x=>x.replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim();
function check(...terms){const v=read();for(const t of terms)if(!v.includes(t))process.exit(42)}
function absent(...terms){const v=read();for(const t of terms)if(v.includes(t))process.exit(42)}

const W={time:30},NAMES={wood:'Bois'},esc=String,marketProfile=()=>({production:'wood'}),timeInLog=()=> 'J1',servicePort=()=>null;
let q={buy:8,sell:6,stock:7,t:6},ports=[{id:'a',name:'A'},{id:'b',name:'B'}];
const knownPorts=()=>ports,observedQuote=p=>p.id==='a'?q:null;
let gain=3;
const bestObservedTrade=()=>gain?{source:{port:ports[0]},destination:{port:ports[1]},margin:gain}:null;
function read(){renderTradeBook();return clean($('tradeBookRows').innerHTML+' '+$('tradeBookOpportunity').textContent)}
'''
scenario=r'''
for(const stock of [5,9,10,17]){
  q.stock=stock;
  const n=Math.floor(stock/5);
  check(stock+' u');
  if(!read().match(new RegExp('\\b'+n+(n===1?' lot complet':' lots complets')+'\\b')))process.exit(42);
}
q.stock=4;check('Lot incomplet');absent('lot complet','lots complets');
q.stock=0;check('Rupture');absent('lot complet','lots complets');
q=null;absent('lot complet','lots complets');
'''
result=subprocess.run(['node','-e',probe+function+'\n'+scenario],timeout=10)
if result.returncode!=42:
    result.check_returncode()
assert result.returncode==0, 'DA12-003 missing behavior'
