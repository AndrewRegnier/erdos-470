"""Map unbounded exponent boxes hitting a billion pair positions."""
from pathlib import Path
from math import prod
from collections import Counter
from flint import fmpz
assert __debug__
def cap(p,K):
 a=0;y=p
 while y*p<=K:a+=1;y*=p
 return a
def survey(E):
 c=Counter();mx=Counter();ex=[]
 lines=Path(f'phase2/tr-{E}.log').read_text().splitlines()
 assert lines[-1].startswith('census')
 total=int(lines[-1].split()[3])
 for line in lines:
  if not line[0].isdigit():continue
  w,l,h,*v=map(int,line.split());c['boxes']+=1;c['span']+=w
  f=list(zip(v[::3],v[1::3],v[2::3]))
  n=s=U=V=F=1;free=[]
  for p,x,j in f:
   y=(p*x-1)//(p-1)
   n*=x;s*=y
   if j:U*=p;V*=p-1;free.append(p)
   else:U*=y;V*=x;F*=y
  g=2*V-U
  assert g>0 and l==max(f[-1][0]+1,s//(2*n-s)+1) and h==1+(2*U-1)//g
  beta=2*V//g
  vtop=0;good=True
  if beta-l>100000:good=False
  else:
   for q in range(l|1,beta+1,2):
    if not fmpz(q).is_prime():continue
    if 2*n*q*q>s*(q*q+q+1) or 2*V*q<=U*(q+1):
     good=False;break
    vtop=max(vtop,(2*V*q-1)//(2*V*q-U*(q+1)))
  if not good:ex.append(line);continue
  q=max(l,beta+1)
  R=max(vtop,(2*V*(q-1)-1)//(g*q-2*V))
  J=free+[h,R];j=len(J)
  K=(j*2**j*F+E*max(J))*prod(J)
  for _ in range(j-1):K=K*K//min(free+[l])
  c['capped']+=1;c['bounded_span']+=w
  for k,x in [('width',w),('maximum_r',R),('free',j),('q_exponent',cap(l,K)),('all_exponents',cap(min(free+[l]),K))]:mx[k]=max(mx[k],x)
 print(E,total,dict(c),dict(mx),'exceptions',len(ex),flush=True)
 Path(f'phase2/exceptions-{E}').write_text(''.join(x+'\n' for x in ex))
for E in (6,18,2):survey(E)
