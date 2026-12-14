from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,sys
def run(job):
 name,p,e=job
 log=Path('finals')/f'{name}-{p}-{e}.log'
 with log.open('x') as f:subprocess.run(['/tmp/r7build/'+name,str(p),'0',str(e)],stdout=f,check=True)
 assert log.read_text().splitlines()[-1].startswith('complete')
 print(job,log.read_text().splitlines()[-1],flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(int(sys.argv[2])) as pool:list(pool.map(run,[(sys.argv[1],*map(int,x.split(','))) for x in sys.argv[3:]]))
