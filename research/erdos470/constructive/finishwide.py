from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
assert __debug__
root=Path('phase2')
rows=[r for r in (root/'leftlinear-2').read_text().splitlines() if sum(int(x)>0 for x in r.split()[5::3])>=4]
assert len(rows)==72
def run(i):
 w=rows[i].split()[0]
 r=subprocess.run(['/tmp/r7build/rest45'],input=rows[i]+'\n',text=True,capture_output=True,check=True)
 assert r.stdout.startswith(w+' '+w+' ') and r.stdout.splitlines()[1].startswith('complete '+w+' ')
 (root/f'wide-{i}.log').write_text(r.stdout)
 return r.stdout.splitlines()[0]
lines=[s for s in (root/'rest45.log').read_text().splitlines() if s[0].isdigit()][:71]
assert all(r.split()[0]==rows[i].split()[0] for i,r in enumerate(lines))
with ThreadPoolExecutor(5) as pool:
 for result in pool.map(run,range(len(lines),71)):
  w,_,a,b=result.split()
  lines.append(f'{w} {int(w)+int(lines[-1].split()[1])} {a} {b}')
assert len(lines)==71
(root/'wide71.log').write_text('\n'.join(lines)+'\n')
