from pathlib import Path
import subprocess
for name in ('main618','check618'):
 rows=Path('sector/'+name+'.big').read_text().splitlines()
 for j,r in enumerate(rows):
  l,h,*v=map(int,r.split())
  if not 2**34<=h<2**35:continue
  if v[:12]==[3,19683,0,7,343,0,13,4826809,0,19,361,0] and v[12]==1251247:continue
  path=Path('sector','big'+name,str(j))
  assert not path.exists()
  tmp=path.with_suffix('.tmp')
  with tmp.open('x') as f:subprocess.run(['/tmp/r7build/wide'+name],input=(r+'\n').encode(),stdout=f,check=True)
  assert tmp.read_text().splitlines()[-1].startswith(f'done 1 {h-l+1} ')
  tmp.rename(path)
  print(name,j,path.read_text().splitlines()[-1],flush=True)
  break
