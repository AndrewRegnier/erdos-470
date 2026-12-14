from pathlib import Path
import subprocess,sys
name=sys.argv[1];i=int(sys.argv[2]);n=int(sys.argv[3])
jobs=Path('sector/'+name+'.med').read_bytes().splitlines(keepends=True)
assert len(jobs)=={'main618':666278,'check618':647220}[name]
root=Path('sector','med'+name);root.mkdir(exist_ok=True)
for j in range(i,64,n):
 batch=jobs[j::64]
 path=root/str(j)
 w=sum(int(r.split(b' ',2)[1])-int(r.split(b' ',2)[0])+1 for r in batch)
 prefix=f'done {len(batch)} {w} '
 if path.exists():
  assert path.read_text().splitlines()[-1].startswith(prefix)
  continue
 tmp=root/(str(j)+'.tmp')
 with tmp.open('x') as f:subprocess.run(['/tmp/r7build/med'+name],input=b''.join(batch),check=True,stdout=f)
 assert tmp.read_text().splitlines()[-1].startswith(prefix)
 tmp.rename(path)
 print(j,path.read_text().splitlines()[-1],flush=True)
