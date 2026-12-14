from pathlib import Path
exec(Path('linearwide.py').read_text().split('for E in [6,18,2]:')[0])
C=Counter();E=2
for i,line in enumerate(Path('phase2/leftlinear-2').read_text().splitlines()):
 w,l,h,*v=map(int,line.split());f=list(zip(v[::3],v[1::3],v[2::3]))
 if sum(bool(j) for p,x,j in f)!=3:continue
 assert solve(f,l|1,h,E)
 C['covered']+=1;C['positions']+=w
 if C['covered']%20==0:print(i,C,flush=True)
print('complete',C,flush=True)
