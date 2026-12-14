"""Collect immutable records from the Ubuntu replay. Never import remote code."""
from pathlib import Path
from collections import Counter
import subprocess,hashlib,ast,json,sys
assert __debug__
here=Path(__file__).resolve().parent
dst=here/'desktop195'
dst.mkdir(exist_ok=True)
remote='/home/drews/upstream195.0wfc4bNY'
lines=(here/'inventory.txt').read_text().splitlines()
meta=ast.literal_eval(lines[0])
for key,f in [('driver','replay.py'),('solver','solver.py')]:
    assert hashlib.sha256((here/f).read_bytes()).hexdigest()==meta[key]
meta['python']='3.14.4'
assert len(lines)==352 and meta['flint']=='0.9.0'
records=subprocess.check_output(['ssh','-T','-o','BatchMode=yes','drewdesktop','wsl.exe -d Ubuntu --exec /bin/bash -s'],input=f"""set -eu
cd {remote}
export PYTHONPATH=$PWD/deps
test ! -s jobs.err
if [ -e verified ];then python3 -B replay.py verify >&2;fi
python3 -B - <<'END'
from replay import *
for i in range(351):
    p=here/'results'/f'{{i}}.json'
    if p.exists():
        verify(p,i)
        print(i,hashlib.sha256(p.read_bytes()).hexdigest(),p.read_text())
END
""".encode())
count=Counter();cpu=nodes=0;seen=set()
for row in records.splitlines():
    raw,h,b=row.split(b' ',2);i=int(raw)
    assert 0<=i<351 and i not in seen and hashlib.sha256(b).hexdigest()==h.decode()
    d=json.loads(b);key=lines[i+1].split()
    assert int(key[0])==i and d['key']==[key[1],*map(int,key[2:6])] and d['meta']==meta
    r=d['result']
    assert r[0]=='complete' and r[1]['nodes']>0 and r[2]>0
    p=dst/f'{i}.json'
    if p.exists():assert p.read_bytes()==b
    else:
        with p.open('xb') as out:out.write(b)
    count[key[1]]+=1;cpu+=r[2];nodes+=r[1]['nodes'];seen.add(i)
print(count,'verified',len(seen),'cpu',cpu,'nodes',nodes,'missing',sorted(set(range(351))-seen))
if len(seen)==351:
    files=[here/x for x in ['replay.py','solver.py','inventory.txt','collect195.py']]+sorted(dst.glob('*.json'))
    assert len(files)==355
    (here/'desktop195.sha256').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(here)}\n' for p in files))
