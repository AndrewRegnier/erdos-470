"""Progress by complete unit only. --final requires both traversals and sealed inputs."""
from pathlib import Path
import sys,hashlib,math,subprocess
assert __debug__
root=Path('last17')
final=sys.argv[1:]==['--final']
assert final or len(sys.argv)==1
if final:
 subprocess.run(['shasum','-a','256','-c','last17/inputs.sha256'],check=True,stdout=subprocess.DEVNULL)
 assert (root/'inclusion.log').read_text().endswith('complete\n')
 for log in ('pool','full'):
  assert (root/(log+'.log')).read_text().endswith('complete\n')
assert not (root/'full.err').read_bytes() and 'ERROR' not in (root/'pool.log').read_text()
for mode,tickets in [('P',114543939),('A',98161500)]:
 small=0;cpu=0.
 for i in range(6):
  f=root/f'tiny{mode}17-{i}.log'
  lines=f.read_text().splitlines() if f.exists() else []
  if not lines or not lines[-1].startswith('complete '):continue
  assert lines[-2]==f'partition {i} 6 {tickets}'
  cpu+=float(lines[-1].split()[-1]);small+=1
 print(mode,'small',small,'/ 6',round(cpu,2),'CPU seconds')
 if final:assert small==6
 src=root/(mode.lower()+'17')
 for kind in ('mesh','full'):
  dst=root/(kind+mode)
  if kind=='mesh':
   ref=[tuple(map(int,r.split())) for r in (src/'summary').read_bytes().splitlines()]
   assert len(ref)==(5792 if mode=='P' else 5774)
  else:
   rows=(root/('united'+mode.lower()+'100000000')).read_bytes().splitlines()
   ref=[(i,1,int(r.split()[1])-int(r.split()[0])+1) for i,r in enumerate(rows)]
   assert len(ref)==311
  count=width=0;cpu=0.;totals=[]
  for i,(j,n,w) in enumerate(ref):
   assert i==j
   f=dst/str(i)
   if not f.exists():continue
   lines=f.read_bytes().splitlines()
   if kind=='full':assert lines[0].decode()==hashlib.sha256(rows[i]).hexdigest()
   a=lines[-1].decode().split()
   assert a[:3]==['done',str(n),str(w)] and len(a)==(7 if kind=='mesh' else 12)
   values=list(map(int,a[3:-1 if kind=='mesh' else -2]))
   assert min(values)>=0 and 0<float(a[-1])<math.inf
   if kind=='full':assert 0<=float(a[-2])<=float(a[-1]) and values[3]>=values[4]>=values[5]
   if not totals:totals=[0]*len(values)
   totals=[x+y for x,y in zip(totals,values)]
   count+=1;width+=w;cpu+=float(a[-1])
  print(mode,kind,count,'/',len(ref),'span',width,'/',sum(x[2] for x in ref),'CPU',round(cpu,2),'counters',totals,'partials',len(list(dst.glob('*.partial'))))
  if final:assert count==len(ref) and not list(dst.glob('*.partial'))
if final:print('all records verified')
