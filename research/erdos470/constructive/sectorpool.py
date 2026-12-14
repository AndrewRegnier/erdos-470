"""Drain disjoint remaining shards within available local worker slots."""
from pathlib import Path
from subprocess import Popen,check_output
from time import sleep
import sys,fcntl
lock=open('sector/pool.lock','a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
names=['main618','check618']
jobs=[]
for i in range(8):
 for mode in ['big','med']:
  for name in names:
   if not i and (mode=='big' or name=='main618'):continue
   jobs.append((mode,name,i))
active={};failed=[]
while active or jobs:
 for p,key in list(active.items()):
  if p.poll() is None:continue
  print('finished',key,p.returncode,flush=True)
  if p.returncode:failed.append(key)
  del active[p]
 busy=sum(1 for line in check_output(['ps','-axo','command='],text=True).splitlines() if line.startswith('/tmp/r7build/small') and '618 19 0 18 ' in line)
 # Initial large shards 0 and medium primary 0 have their own drivers.
 for script,name in [('bigjobs.py','main618'),('bigjobs.py','check618'),('medjobs.py','main618')]:
  if any(line.endswith(f' {script} {name} '+('8 0' if script=='bigjobs.py' else '0 8')) for line in check_output(['ps','-axo','command='],text=True).splitlines()):busy+=1
 while jobs and busy+len(active)<12:
  mode,name,i=key=jobs.pop(0)
  log=Path('sector',f'{mode}-{name}-{i}.log')
  args=['8',str(i)] if mode=='big' else [str(i),'8']
  print('starting',key,flush=True)
  with log.open('a') as f:
   p=Popen([sys.executable,mode+'jobs.py',name,*args],stdout=f,stderr=f)
  active[p]=key
 if active or jobs:sleep(30)
assert not failed,failed
