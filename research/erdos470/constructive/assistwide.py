"""Consume the unstarted far ends of long shards as CPU slots become idle."""
from pathlib import Path
from subprocess import check_output,run
from time import sleep,monotonic
from concurrent.futures import ThreadPoolExecutor
from collections import deque
import re
root=Path('sector')
assert (root/'resieve.log').read_text().splitlines()[-1]=='complete 68719476736 2874398514'
queues=[]
for part in (7,6,5):
 for name in ['main618','check618']:
  jobs=[]
  for j,r in enumerate((root/(name+'.big')).read_text().splitlines()):
   l,h,*v=map(int,r.split())
   if v[:12]==[3,19683,0,7,343,0,13,4826809,0,19,361,0] and v[12]==1251247:continue
   jobs.append((h-l+1,j,r))
  jobs.sort(reverse=True)
  queues.append(deque((name,part,w,root/('big'+name)/str(j),r) for w,j,r in jobs[part::8]))
def task(job):
 name,part,w,path,row=job
 assert int(row.split()[1])<2**36
 tmp=path.with_suffix('.tmp')
 with tmp.open('x') as f:
  run(['/tmp/r7build/wide'+name],input=(row+'\n').encode(),stdout=f,check=True)
 result=tmp.read_text().splitlines()[-1]
 assert result.startswith(f'done 1 {w} ')
 tmp.rename(path)
 print(name,part,path.name,result,flush=True)
def take():
 for q in queues:
  while q and q[0][3].exists():q.popleft()
  while q and q[-1][3].exists():q.pop()
  if len(q)>96 and int(q[-1][-1].split()[1])<(1<<36):return q.pop()
 return None
workers=set();nexttime=0;slots=0
with ThreadPoolExecutor(8) as pool:
 while True:
  if monotonic()>=nexttime:
   active=sum(bool(re.search(r'/Python (big|med)jobs\.py (main|check)618 [0-9] [0-9]$',p)) for p in check_output(['ps','-axo','command='],text=True).splitlines())
   reserve=2-sum(f"starting ('med', '{name}', 7)" in (root/'pool.log').read_text() for name in ['main618','check618'])
   slots=max(0,min(8,12-active-reserve));nexttime=monotonic()+10
  for item in list(workers):
   if item.done():item.result();workers.remove(item)
  while len(workers)<slots:
   job=take()
   if job is None:break
   workers.add(pool.submit(task,job))
  if slots and not workers:break
  sleep(.15 if workers else 10)
