from pathlib import Path
import sys,subprocess,hashlib,os
name=sys.argv[1];n=int(sys.argv[2]);i=int(sys.argv[3])
rows=Path('sector/'+name+'.big').read_text().splitlines()
assert len(rows)=={'main618':4937,'check618':4840}[name]
jobs=[]
for j,r in enumerate(rows):
 l,h,*v=map(int,r.split())
 if v[:12]==[3,19683,0,7,343,0,13,4826809,0,19,361,0] and v[12]==1251247:continue
 jobs.append((h-l+1,j,r))
jobs.sort(reverse=True)
root=Path('sector','big'+name);root.mkdir(exist_ok=True)
for step in range(0,len(jobs),n):
 work=jobs[step:step+n]
 if i>=len(work):continue
 w,j,r=work[i]
 path=root/str(j)
 if path.exists():
  assert path.read_text().splitlines()[-1].startswith(f'done 1 {w} ')
  continue
 wide=int(r.split()[1])<(1<<36)
 if wide:
  sig=Path("sector/sieve.log").read_text().splitlines()[-1]
  assert sig.startswith("complete 68719476736 ") and sig==Path("sector/resieve.log").read_text().splitlines()[-1]
 tmp=root/(str(j)+'.tmp')
 with tmp.open('x') as log:
  subprocess.run(['/tmp/r7build/'+('wide' if wide else 'big')+name],input=(r+'\n').encode(),stdout=log,check=True)
 assert tmp.read_text().splitlines()[-1].startswith(f'done 1 {w} ')
 tmp.rename(path)
 print(name,j,path.read_text().splitlines()[-1],flush=True)
