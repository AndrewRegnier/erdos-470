"""Even exponent boxes, all sizes. Use PAIRLIB built from pilot/squarefast.cpp."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'pilot'))
from sevenfresh import local
from squarepair import candidates
from math import gcd,prod
from collections import Counter
from functools import lru_cache
from flint import fmpz
assert __debug__
@lru_cache(200000)
def prime(p):return fmpz(p).is_prime()
@lru_cache(200000)
def good(q,w,e,p):
 if not local(q,w,e,p):return False
 s=(q*w-1)//(q-1)
 # Any geometric sum with length dividing the current length divides s.
 z=w;a=1
 while z>1:z//=q;a+=1
 if any(a%i==0 and not good(q,q**(i-1),e,p) for i in range(3,a,2)):return False
 if s.bit_length()<=110:
  return all(pow(-2*e,(int(l)-1)//2,int(l))==1 for l,_ in fmpz(s).factor())
 return True

def solve(p,e,limit):
 x,y,z={(11,7):(2,10,10),(17,7):(12,10,2),(19,7):(12,10,4),(17,11):(16,2,2),(19,11):(16,2,6)}[p,e]
 c=Counter()
 def visit(f):
  c['nodes']+=1
  if c['nodes']>limit:raise OverflowError(f)
  base=prod(q for q,w,o in f)
  n=s=u=v=fixed=1
  choices=[];new=[]
  for i,(q,w,o) in enumerate(f):
   if o:
    for _ in range(6):
     if good(q,w,e,p) and gcd(base,(q*w-1)//(q-1))==1:break
     w*=q*q
    choices.append((q*w,i))
   new.append((q,w,o));h=(q*w-1)//(q-1)
   n*=w;s*=h
   if o:u*=q;v*=q-1
   else:
    if gcd(base,h)>1 or not good(q,w,e,p):return
    u*=h;v*=w;fixed*=h
  f=tuple(new);k=7-len(f);d=2*n-s
  c[k]+=1
  if d<=0:
   assert k or -d!=e,(n,e,f)
   return
  if not k and u<=2*v:return
  if k and u<2*v:
   hi=(2*k*v-1)//(2*v-u)
   lo=max(f[-1][0]+2,s//d+1)|1
   if hi<lo:return
   if k==1 and hi*(s-d*hi)+s>e:return
   if hi-lo<(10 if k==1 else 100 if k==2 else 20000) or not choices or min(choices)[0]>hi**(3 if k==2 else 2):
    if k==2 and hi-lo>100:
     c['span']+=hi-lo+1
     if c['span']>10**10:raise OverflowError((lo,hi,f))
     if hi>=2**36:raise OverflowError((lo,hi,f))
     rng=[]
     for start in range(lo,hi+1,50000000):
      rng.extend(candidates(start,min(start+49999999,hi),n,s,u,v,e))
    else:
     if hi-lo>500000:raise OverflowError((lo,hi,f))
     rng=range(lo,hi+1,2)
    for r in rng:
     if u*r**k<=2*v*(r-1)**k:break
     if fixed%r==0:continue
     if k==1 and r*(s-d*r)+s>e:continue
     if k==2:
      S=s*(r*r+r+1);D=2*n*r*r-S
      if D<=0:continue
      B=2*v*(r-1)-u*r
      if B>0:
       t=(2*v*(r-1)-1)//B
       if t<=r or D*t<=S or S+t*(S-D*t)>e:continue
       if t-S//D<=10 and not any(prime(z) for z in range(max(r+1,S//D+1),t+1)):continue
     if prime(r):visit(f+((r,r*r,True),))
    return
  assert choices
  _,j=min(choices)
  q,w,o=f[j]
  for row in ((q,w,False),(q,w*q*q,True)):
   visit(f[:j]+(row,)+f[j+1:])
 try:
  visit(((3,3**x,p!=11),(5,5**y,True),(p,p**z,True)))
  print('complete',p,e,c,flush=True)
 except OverflowError as exc:print('open',p,e,c,exc,flush=True)
if __name__=='__main__':
 for arg in sys.argv[2:]:solve(*map(int,arg.split(',')),int(sys.argv[1]))
