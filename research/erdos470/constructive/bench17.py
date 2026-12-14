from pathlib import Path
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
def job(args):
 k,D=args
 rows=Path(f'last17/huge{k}{D}').read_text().splitlines()
 # Stagger segment samples. Use identical initial phase on both sides for fixed D.
 stride=16384;period=4096
 out=Path(f'last17/speed{k}{D}.log')
 with out.open('x') as f:
  for start in range(0,len(rows),40):
   x=rows[start:start+40]
   subprocess.run(['/tmp/r7build/speed'+k.upper()+'17',str(stride),str(period),str((11+start*101)%period)],input=('\n'.join(x)+'\n').encode(),stdout=f,check=True)
 print(k,D,out.read_text().splitlines()[-1],flush=True)
with ThreadPoolExecutor(2) as pool:list(pool.map(job,[(k,int(d)) for d in sys.argv[1:] for k in 'ap']))
