"""Bind the exact partition stream, successful logs, and prior four-group proof."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import ast,sys
assert __debug__
root=Path('sector')
def digest(f):
 h=sha256()
 with f.open('rb') as src:
  for chunk in iter(lambda:src.read(2**20),b''):h.update(chunk)
 return h.hexdigest()
for src in ('main618','check618'):
 a=(root/(src+'.med')).open('rb');b=(root/(src+'.big')).open('rb')
 counts=Counter();spans=Counter()
 with (root/(src+'.txt')).open('rb') as f:
  for line in f:
   if line[0:1].isdigit():
    low,hi,rest=line.split(b' ',2);h=int(hi);l=int(low)
    assert l<=h and len(rest.split())==15
    k=(h>=2**23)+(h>=2**31)
    counts[k]+=1;spans[k]+=h-l+1
    if k:assert (a if k==1 else b).readline()==line
   else:last=line
  assert last.startswith(b'complete') and not a.read(1) and not b.read(1)
 a.close();b.close()
 assert counts[0]==(6057218 if src=='main618' else 5645978)
 print(src,[counts[j] for j in range(3)],[spans[j] for j in range(3)],sum(spans.values()),flush=True)
if '--inputs' in sys.argv:sys.exit(0)
assert (root/'verified.log').read_text().splitlines()[-1]=='all partitions complete'
assert (root/'sieve.log').read_text().splitlines()[-1]==(root/'resieve.log').read_text().splitlines()[-1]=='complete 68719476736 2874398514'
assert (root/'controls.log').read_text().splitlines()[0]=='passed 62498 strips 12228 12228'
assert not list(root.rglob('*.tmp'))
for n in ('main618','check618'):
 for m in ('big','med'):
  rows=(root/(n+'.'+m)).read_text().splitlines()
  path=root/(m+n)
  ids={int(f.name) for f in path.iterdir()}
  if m=='med':assert ids==set(range(64))
  else:
   skipped={i for i,line in enumerate(rows) if list(map(int,line.split()[2:15]))==[3,19683,0,7,343,0,13,4826809,0,19,361,0,1251247]}
   assert len(skipped)==4 and ids==set(range(len(rows)))-skipped
   for i in ids:
    h=int(rows[i].split()[1])
    record=(path/str(i)).read_text().splitlines()[-1].split()
    assert len(record)==(9 if h>=2**36 else 7),(n,i,h,record)
jobs=[ast.literal_eval(r[9:-2]) for r in (root/'pool.log').read_text().splitlines() if r.startswith('finished ') and r.endswith(' 0')]
assert len(jobs)==29 and len(set(jobs))==29
print('Verified all 29 queued shard exits and all expected data files')
