"""Exact pilot geometry, small-prime conditioning and PNT heuristic."""
from math import isqrt,prod,gcd,log
from bisect import bisect_right
def primes(cap):
 a=bytearray([1])*(cap+1)
 for i in range(2,isqrt(cap)+1):
  if a[i]:a[i*i::i]=bytes((cap-i*i)//i+1)
 return [p for p in range(2,cap+1) if a[p]]
ps=primes(2000000)
wheel=ps[:11]
def core(F):
 m=s=1;ds=[1]
 for p,e in F:
  assert p in ps and m%p
  m*=p**e;s*=(p**(e+1)-1)//(p-1)
  ds=[d*p**i for d in ds for i in range(e+1) if d*p**i<=512]
 b=1
 for d in ds:b|=b<<d
 return m,s,[e for e in range(2,513,4) if not b>>e&1 and e%gcd(m,s)==0]
def greedy(B,a):
 m=s=1; factors=[]
 for p in ps[bisect_right(ps,B-1):]:
  for e in range(1,a+1):
   u=m*p**e;v=s*(p**(e+1)-1)//(p-1)
   if gcd(u,v)==1 and v<2*u:
    factors.append((p,e));m,s=u,v
    break
  if s>2*p*(2*m-s):return factors
def rate(m,s,last,e):
 d=2*m-s
 if d<=0 or s-e<=last*d:return None
 g=gcd(s,d)
 if e%g:return (0,0,0)
 A,B=(s-e)//g,d//g
 raw=1/(B*log(A/B))
 adjust=1
 for r in wheel:
  if (A%r==0)!=(B%r==0):return raw,0,0
  if B%r:adjust*=r/(r-1)
 return raw,raw*adjust,1
def trial(F):
 m,s,H=core(F);D=2*m-s
 last=max(512,F[-1][0])
 for arity in (1,2):
  attempts=eligible=0;raw=adj=0.
  P=[1] if arity==1 else ps[bisect_right(ps,max(last,s//D)):bisect_right(ps,(2*s)//D+1)]
  assert arity==1 or 2*s//D+1<=ps[-1]
  for p in P:
   u,v=(m,s) if p==1 else (m*p,s*(p+1))
   for e in H:
    z=rate(u,v,max(last,p),e)
    if z is None:continue
    attempts+=1;eligible+=z[2];raw+=z[0];adj+=z[1]
  print(F[0][0],len(F),len(str(m)),H,arity,attempts,eligible,'%.6g %.6g'%(raw,adj))
if __name__=='__main__':
 for F in [greedy(5,2),greedy(5,1),greedy(7,2),greedy(7,1),greedy(11,2),[(3,4),(5,2),(13,1),(397,1)],[(3,2),(5,2),(11,2),(67,1)]]:
  print('factors',F);trial(F)
