"""Disjoint partitions at the ordered visits to the pair-enumeration step."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys
def run(job):
 name,rank,n=job
 log=Path('phase2')/f'{name}-{rank}-{n}.log'
 with log.open('x') as f:
  subprocess.run(['/tmp/r7build/'+name,'19','0','2',str(rank),str(n)],check=True,stdout=f)
 lines=log.read_text().splitlines()
 assert lines[-1].startswith('complete') and lines[-2].split()[:3]==['partition',str(rank),str(n)]
 print(name,rank,lines[-1],flush=True)
if __name__=='__main__':
 names=sys.argv[3:]
 n=int(sys.argv[2])
 jobs=[(name,i,n) for i in range(n) for name in names]
 with ThreadPoolExecutor(int(sys.argv[1])) as pool:list(pool.map(run,jobs))
 for name in names:
  totals={int((Path('phase2')/f'{name}-{rank}-{n}.log').read_text().splitlines()[-2].split()[3]) for rank in range(n)}
  assert len(totals)==1 and min(totals)>n
  print('verified partitions',name,n,totals)
