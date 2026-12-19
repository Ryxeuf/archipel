"""Classer les relevés commerciaux par fraîcheur."""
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
const times={B:0,C:25,E:25},knownPorts=()=>ports,observedQuote=p=>p.id in times?{...q,t:times[p.id]}:null;
let gain=3;
const bestObservedTrade=()=>gain?{source:{port:ports[0]},destination:{port:ports[1]},margin:gain}:null;
function read(){renderTradeBook();return clean($('tradeBookRows').innerHTML+' '+$('tradeBookOpportunity').textContent)}
'''
scenario=r'''
gain=0;
ports=['A','B','C','D','E','F'].map(id=>({id,name:id}));
const initial=JSON.stringify(ports);
function order(expected){
  read();
  const actual=Array.from($('tradeBookRows').innerHTML.matchAll(/data-trade-port="([^"]+)"/g),m=>m[1]).join('');
  if(actual!==expected||JSON.stringify(ports)!==initial)process.exit(42);
}
order('CEBADF');
times.B=40;
order('BCEADF');
'''
result=subprocess.run(['node','-e',probe+function+'\n'+scenario],timeout=10)
if result.returncode!=42:
    result.check_returncode()
assert result.returncode==0, 'DA09-007 missing behavior'
