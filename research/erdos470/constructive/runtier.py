from maprows import *
import sys
name=sys.argv[1];n=int(sys.argv[2])
def run(i):
 log=Path(f'sector/{name}-{i}-{n}.log')
 with log.open('x') as f:subprocess.run(['/tmp/r7build/'+name,'19','0','18',str(i),str(n)],check=True,stdout=f)
 print(log,log.read_text().splitlines()[-1],flush=True)
with ThreadPoolExecutor(n) as pool:list(pool.map(run,range(n)))
