"""Independent x=2 exclusion. No pilot imports. No exponent or search cap."""
from math import prod,gcd
from functools import lru_cache
from flint import fmpz
assert __debug__
@lru_cache(None)
def geom(p,a):return (p**(a+1)-1)//(p-1)
@lru_cache(None)
def ok(p,a,e,P):
 s=geom(p,a)
 if gcd(s,15*P*e)>1 or fmpz(-2*e).jacobi(s)!=1:return False
 for l in (13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163):
  if s%l==0 and pow(-2*e,(l-1)//2,l)!=1:return False
 return True
def solve(P,e,floors):
 for p,low in zip((3,5,P),floors):
  for a in range(4 if p==3 else 2,low,2):
   s=geom(p,a)
   assert gcd(s,15*P*e)>1 or any(s%int(l)==0 and l.is_prime() and pow(-2*e,(int(l)-1)//2,int(l))!=1 for l,_ in fmpz(s).factor())
 stack=[((3,2),(5,-2),(P,-2))]
 nodes=trials=0
 while stack:
  box=stack.pop();nodes+=1
  rad=prod(p for p,a in box)
  if any(a>0 and (not ok(p,a,e,P) or gcd(rad,geom(p,a))>1) for p,a in box):continue
  n=s=u=v=1;free=[]
  for j,(p,a) in enumerate(box):
   w=p**abs(a);z=geom(p,abs(a))
   n*=w;s*=z
   if a<0:
    u*=p;v*=p-1;free.append((w*p,j))
   else:u*=z;v*=w
  k=7-len(box);d=2*n-s;g=2*v-u
  if d<=0:
   if k==0 and -d==e:raise ValueError(box)
   continue
  if k==0 and g>=0:continue
  if k and g>0:
   lo=max(box[-1][0]+2,s//d+1);hi=1+(k*u-1)//g
   if hi<lo:continue
   if k==1 and s*(1+hi+hi*hi)>2*n*hi*hi+e:continue
   if not free or hi-lo<({1:6,2:260}.get(k,4000)) or min(free)[0]>hi**2:
    for q in range(lo|1,hi+1,2):
     trials+=1
     if k==2:
      S=s*(q*q+q+1);D=2*n*q*q-S;B=g*q-2*v
      if D<=0:continue
      if B>0:
       r=1+(u*q-1)//B
       if r<=q or S*(1+r+r*r)>2*n*q*q*r*r+e:continue
     if k==1 and s*(1+q+q*q)>2*n*q*q+e:continue
     if fmpz(q).is_prime():stack.append(box+((q,-2),))
    continue
  _,j=min(free);p,a=box[j]
  for b in (-a,a-2):stack.append(box[:j]+((p,b),)+box[j+1:])
 print(P,e,floors,'stack empty',nodes,'nodes',trials,'odd trials',flush=True)
for args in [(17,7,(12,10,2)),(19,7,(12,10,4)),(17,11,(16,2,2)),(19,11,(16,2,6))]:solve(*args)
