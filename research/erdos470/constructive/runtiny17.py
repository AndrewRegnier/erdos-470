from maprows import *
import sys
def run(pair):
 name,i=pair
 log=Path('last17',f'{name}-{i}.log')
 with log.open('x') as f:subprocess.run(['/tmp/r7build/'+name,'17','0','2',str(i),'6'],stdout=f,check=True)
 print(name,i,log.read_text().splitlines()[-1],flush=True)
with ThreadPoolExecutor(int(sys.argv[3])) as pool:list(pool.map(run,[(name,i) for i in range(int(sys.argv[1]),int(sys.argv[2])) for name in ['tinyP17','tinyA17']]))
