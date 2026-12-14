"""Offline check for 350 standard records and the residue-assisted case 197."""
import ast,hashlib,json
from pathlib import Path
from collections import Counter
assert __debug__
root=Path(__file__).resolve().parent
def sha(name):return hashlib.sha256((root/name).read_bytes()).hexdigest()
f=(root/'inventory.txt').read_text().splitlines()
meta=ast.literal_eval(f[0])
assert meta['solver']==sha('solver.py') and meta['driver']==sha('replay.py')
assert len(f)==352 and meta['flint']=='0.9.0'
meta['python']='3.14.4'
keys=set();nodes=cpu=0;cnt=Counter()
for i,line in enumerate(f[1:]):
    j,l,*t=line.split()
    key=(l,*map(int,t[:4]))
    assert i==int(j) and key not in keys
    keys.add(key)
    alt=i==197
    p=root/('alt197.json' if alt else 'desktop195/%d.json'%i)
    x=json.loads(p.read_bytes())
    assert tuple(x['key'])==key
    assert x['meta']==(dict(meta,square197=sha('square197.py')) if alt else meta)
    s,c,u=x['result']
    assert s=='complete' and c['nodes']>0 and u>0
    nodes+=c['nodes'];cpu+=u;cnt[l]+=1
assert cnt==dict(def5=50,new7=32,pos5=61,signed7=207,fresh22=1)
print('350 standard + residue-assisted 197',cnt,'nodes',nodes,'cpu',cpu)
