from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys
ts=sorted({int(l.split()[0]) for l in Path('phase2/bounds').read_text().splitlines() if l[0].isdigit()})
assert len(ts)==152
def run(t):
 f=Path('phase2')/f'{name}-{t}.log'
 with f.open('x') as out:
  subprocess.run(['/tmp/r7build/'+name],input=f'{t}\n'.encode(),stdout=out,check=True)
 assert f.read_text().startswith(f'done {t} ')
name=sys.argv[1]
if name=="curve":ts=[t for t in ts if t not in {1193833,1193839,1193869,1193887,1193911} and not Path(f"phase2/curve-{t}.log").exists()]
with ThreadPoolExecutor(int(sys.argv[2])) as pool:list(pool.map(run,ts))
print('verified',name,len(ts))
