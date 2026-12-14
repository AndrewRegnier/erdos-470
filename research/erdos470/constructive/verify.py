"""Independent factor and subset-sum checks. Run with python-flint."""
import re,math
from flint import fmpz
def arithmetic(n):
 f=[(int(p),e) for p,e in fmpz(n).factor()]
 assert all(fmpz(p).is_prime() for p,e in f)
 ds=[1]
 for p,e in f:ds=[x*p**i for x in ds for i in range(e+1)]
 assert math.prod(p**e for p,e in f)==n
 return sorted(ds),sum(ds)
def subset(ds,t):
 # merge exact disjoint integer intervals, discard sums above target
 I=[(0,0)]
 for d in ds:
  if d>t:break
  J=[]
  for a,b in sorted(I+[(a+d,min(b+d,t)) for a,b in I if a+d<=t]):
   if J and J[-1][1]+1>=a:J[-1]=(J[-1][0],max(J[-1][1],b))
   else:J.append((a,b))
  if J[-1][1]==t:return True
  I=J
 return False
for line in open('jobs.txt'):
 tag,m,s,last,*rest=line.split()
 ds,S=arithmetic(int(m))
 assert S==int(s) and all(not subset(ds,int(e)) for e in rest[2:-1])
for line in open('run.log'):
 if not line.startswith(('abs ','frac ')):continue
 m,s,q,e,y=map(int,re.findall(r'(?:m|S|q|E|actual)=(\d+)',line))
 ds,S=arithmetic(m)
 assert S==s and fmpz(q).is_prime() and m%q and S*(q+1)-2*m*q==y
 assert not subset(ds,e) and e<q
 ok=subset(ds,y)
 print(m,q,y,'represented in prefix',ok,flush=True)
