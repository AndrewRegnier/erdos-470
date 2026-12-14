"""Resume completed batches by validation. Only one producer holds the local driver lock."""
from meshjobs17 import *
from concurrent.futures import ThreadPoolExecutor,wait,FIRST_COMPLETED
from time import monotonic
lock=(root/'mesh.lock').open('a');fcntl.flock(lock,fcntl.LOCK_NB|fcntl.LOCK_EX)
jobs=[]
for k,n in [('P',5792),('A',5774)]:
 rows=(root/(k.lower()+'17')/'summary').read_text().splitlines()
 assert len(rows)==n and [int(x.split()[0]) for x in rows]==list(range(n))
 for j in range(n):
  jobs.append((j,k))
def order(pair):
 j,k=pair
 return (j*883%5801,k)
jobs.sort(key=order,reverse=True)
running=set();tick=0;slots=0;failed=[]
def run(j,k):
 try:return k,j,process(k,j)
 except Exception as ex:return k,j,'ERROR '+repr(ex)
with ThreadPoolExecutor(10) as pool:
 while jobs or running:
  if monotonic()>tick:
   other=sum(line.startswith('/tmp/r7build/tiny') or line.startswith('/tmp/r7build/far') for line in subprocess.check_output(['ps','-axo','command='],text=True).splitlines())
   slots=max(1,min(10,12-other));tick=monotonic()+15
  while jobs and len(running)<slots:running.add(pool.submit(run,*jobs.pop()))
  ready,running=wait(running,timeout=15,return_when=FIRST_COMPLETED)
  for f in ready:
   k,j,result=f.result()
   print(k,j,result,flush=True)
   if result.startswith('ERROR'):failed.append((k,j));assert len(failed)<3
assert not failed,failed
print('complete',flush=True)
