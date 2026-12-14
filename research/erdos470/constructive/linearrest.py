from pathlib import Path
exec(Path('linearwide.py').read_text().split('for E in [6,18,2]:')[0])
for E in [6,18,2]:
 C=Counter()
 for line in Path(f'phase2/leftlinear-{E}').read_text().splitlines():
  w,l,h,*v=map(int,line.split());f=list(zip(v[::3],v[1::3],v[2::3]))
  if any(j for _,_,j in f):
   if E==2:continue
   assert solve(f,l|1,h,E)
  else:
   n=prod(x for p,x,j in f);s=prod((p*x-1)//(p-1) for p,x,j in f)
   d=2*n-s
   assert d>0 and s>E
   K=2*n*s-d*E
   fac=[(int(p),a) for p,a in fmpz(K).factor()]
   assert all(fmpz(p).is_prime() for p,a in fac) and prod(p**a for p,a in fac)==K
   divs=[1]
   for p,a in fac:divs=[z*p**j for j in range(a+1) for z in divs]
   for z in divs:
    if z*z>=K or (z+s)%d or (K//z+s)%d:continue
    q=(z+s)//d;r=(K//z+s)//d
    assert q<l or q>h or not fmpz(q).is_prime() or not fmpz(r).is_prime()
   print(E,n,len(divs),fac,flush=True)
  C['covered']+=1;C['positions']+=w
 print('result',E,C,flush=True)
