"""Complete last-two-prime test at an exact five-power prefix. No exponent cap."""
from math import gcd,prod
from flint import fmpz
from collections import Counter
import sys
assert __debug__

def exact_power(x,p):
 if x<p:return False
 while x%p==0:x//=p
 return x==1

def terminal(m,s,e,u,c):
 # An exact solution at the last linear or repeated power.
 d=2*m-s
 A=d*u-2*m
 assert A!=0
 if A>0:
  V=(s*u+A-1)//A
  # Use the global bound on the determinant, independently of v.
  cap=s*V+(u-1)*(V-1)*(2*m*s+s*u*V*e)
 else:cap=(s-1)//(-A)
 x=u
 while x<=cap:
  S=s*((u*x-1)//(u-1));D=2*m*x-S
  if D<=0:break
  c['powers']+=1
  if e%gcd(D,S)==0:
   q,r=divmod(S-e,D)
   if not r and q>u and fmpz(q).is_prime():return (x,q,q)
   v=S//D+1
   if v>u and (S-e)%v==0 and fmpz(v).is_prime():
    den=S-D*(v-1)
    if den>0:
     y,rem=divmod(S+e*(v-1),den)
     if not rem and y>v and exact_power(y,v):return (x,v,y)
  x*=u
 return None

def solve(f,e):
 m=prod(p**a for p,a in f)
 s=prod((p**(a+1)-1)//(p-1) for p,a in f)
 assert all(fmpz(p).is_prime() and a>0 for p,a in f)
 assert len(set(p for p,_ in f))==5 and f==sorted(f)
 d=2*m-s
 assert d>0 and s>e
 c=Counter()
 lo=max(f[-1][0]+1,s//d+1)
 hi=(2*s-1)//d+1
 if e%gcd(s,2*m)==0:
  for u in range(lo|1,hi+1,2):
   if s%u==0 or not fmpz(u).is_prime():continue
   c['u']+=1
   hit=terminal(m,s,e,u,c)
   if hit:raise RuntimeError((m,u,hit))
 print('cleared',f,e,lo,hi,c,flush=True)
if __name__=='__main__':
 solve([(3,6),(7,7),(13,2),(19,6),(3851,4)],18)
 solve([(3,6),(7,13),(13,2),(19,9),(2999,3)],18)
