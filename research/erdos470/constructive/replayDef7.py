"""Independent deficiency search for the 49 rank-seven support prefixes."""
from math import prod,gcd
from functools import lru_cache
from flint import fmpz
from pathlib import Path
assert __debug__
@lru_cache(100000)
def prime(p):return bool(fmpz(p).is_prime())
@lru_cache(100000)
def local(p,a):
 w=p**abs(a);s=(p*w-1)//(p-1)
 return (w,s,p,p-1,1) if a<0 else (w,s,s,w,s)
def run(rank,limit):
 # Negative a means any exponent at least |a|. No parity filtering.
 stack=[]
 for line in Path('../pilot/sevenbranch_D4.log').read_text().splitlines():
  p,r=map(int,line.split()[:2])
  stack.append(((3,-2),(7,-1),(p,-1),(r,-1)))
 nodes=0
 while stack:
  box=stack.pop();nodes+=1
  n,s,u,v,f=map(prod,zip(*(local(*z) for z in box)))
  d=2*n-s;g=2*v-u;k=rank-len(box)
  if d<=0 or gcd(2*n,f)>limit:continue
  if not k:
   if d<=limit:raise ValueError(box,d)
   if g*n>limit*v:continue
  free=[(p**(1-a),i) for i,(p,a) in enumerate(box) if a<0]
  if k and g>0:
   # 2 - limit/(n*q) <= u/v * (q-1+k)/(q-1)
   lo=max((29,47)[len(box)-4],box[-1][0]+2,s//d+1)
   hi=1+(k*u*n+limit*v)//(g*n)
   if lo>hi:continue
   if not free or hi-lo<=24 or min(free)[0]>hi*hi:
    for q in range(lo|1,hi+1,2):
     if prime(q):stack.append(box+((q,-1),))
    continue
  if not free:
   assert not k
   continue
  _,i=min(free);p,a=box[i]
  for b in (-a,a-1):stack.append(box[:i]+((p,b),)+box[i+1:])
 print('rank',rank,'excluded 1 through',limit,'nodes',nodes,flush=True)
for r,d in [(4,10),(5,6),(6,3)]:run(r,d)
