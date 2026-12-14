"""Complete stratum runs only. Each atomic record covers the full prime interval."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,wait,FIRST_COMPLETED
import fcntl,hashlib,subprocess,time
assert __debug__
root=Path('last17')
lock=(root/'full.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
assert (root/'finalcontrols.log').read_text().splitlines()==['passed 34841 inside 28632']*2
jobs=[]
for mode in ('P','A'):
 rows=(root/('united'+mode.lower()+'100000000')).read_bytes().splitlines()
 assert len(rows)==311 and sum(int(r.split()[17]) for r in rows)==428
 dst=root/('full'+mode);dst.mkdir(exist_ok=True)
 for i,r in enumerate(rows):
  l,h=map(int,r.split()[:2])
  jobs.append((h-l+1,i,mode,r))
jobs.sort()
def run(w,i,mode,r):
 path=root/('full'+mode)/str(i)
 sig=hashlib.sha256(r).hexdigest()
 if not path.exists():
  tmp=path.with_suffix('.partial')
  with tmp.open('x') as log:
   print(sig,file=log,flush=True)
   subprocess.run(['/tmp/r7build/farfinal'+mode+'17'],input=r+b'\n',stdout=log,check=True)
  assert tmp.read_text().splitlines()[-1].startswith(f'done 1 {w} ')
  tmp.rename(path)
 lines=path.read_text().splitlines()
 assert lines[0]==sig and lines[-1].startswith(f'done 1 {w} ')
 print(mode,i,lines[-1],flush=True)
def submit(job):return run(*job)
with ThreadPoolExecutor(12) as pool:
 running=set();tick=0
 while running or jobs:
  if time.monotonic()>tick:
   cmds=subprocess.check_output(['ps','-axo','command='],text=True).splitlines()
   tiny=sum(x.startswith('/tmp/r7build/tiny') for x in cmds)
   # pool17.py observes this pool's active /tmp/r7build/far* jobs and yields slots.
   slots=max(1,min(12-tiny-1,4)) if not (root/'pool.log').read_text().endswith('complete\n') else 12-tiny
   tick=time.monotonic()+15
  while jobs and len(running)<slots:running.add(pool.submit(submit,jobs.pop()))
  ready,running=wait(running,timeout=15,return_when=FIRST_COMPLETED)
  for future in ready:future.result()
print('complete',flush=True)
