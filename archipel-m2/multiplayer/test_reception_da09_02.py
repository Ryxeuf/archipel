"""Distinguer les heures dans les longues traversées."""
from pathlib import Path
import subprocess

source=Path(__file__).with_name('play.html').read_text()
start=source.index('function seaDuration(')
function=source[start:source.index('function seaTime(',start)]
probe=r''''''
scenario=r'''
for(const [v,label] of [[0,'0 s'],[59.2,'1 min 00 s'],[3599,'59 min 59 s'],[3599.2,'1 h 00 min 00 s'],[3723,'1 h 02 min 03 s'],[90001,'25 h 00 min 01 s']]){
  if(seaDuration(v)!==label)process.exit(42);
}
'''
result=subprocess.run(['node','-e',probe+function+'\n'+scenario],timeout=10)
if result.returncode!=42:
    result.check_returncode()
assert result.returncode==0, 'DA09-002 missing behavior'
