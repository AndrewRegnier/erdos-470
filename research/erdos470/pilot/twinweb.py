"""Search for implications. The certificate verifier is separate."""
import sys
sys.path.insert(0,'..')
from twin_few_index import beta_power,primes_through
from flint import fmpz
from functools import cache



ps=primes_through(2000)
def test(r):
 s=r*r+r+1
 if s%7==0:return 7
 if fmpz(7).jacobi(s)==-1:return s
 for t in ps:
  if s%t==0 and t!=3:
   if pow(7,(t-1)//2,t)==t-1:return t
   z=int(fmpz(7).sqrtmod(t))
   if all(pow(6*(5+2*w),(t-1)//2,t)==t-1 for w in [z,-z]):return t
 if r<10**10:
  for t,_ in fmpz(s).factor():
   t=int(t)
   if t==3:continue
   if pow(7,(t-1)//2,t)==t-1:return t
   z=int(fmpz(7).sqrtmod(t))
   if all(pow(6*(5+2*w),(t-1)//2,t)==t-1 for w in [z,-z]):return t
 return 0

@cache
def edges(d):
 out=[]
 if d<=109:
  a,b=beta_power((d-1)//2,10**70)
  for r,e in fmpz(a+3*b).factor():
   r=int(r)
   if e==1 and r>d and test(r):out.append((r,test(r)))
 for j in range(1,1+(500000 if d<10**7 else 50000 if d<10**12 else 3000 if d<10**30 else 150)):
  for r in (2*d*j-1,2*d*j+1):
   if r%12 not in (1,11) or (r%8 in (1,7))!=(r% d==1):continue
   if not fmpz(r).is_probable_prime():continue
   if beta_power(d,r)!=(1,0) or beta_power(d,r*r)==(1,0):continue
   t=test(r)
   if t:out.append((r,t))
 return sorted(set(out))

if __name__=='__main__':
 # Explore individual ranks. The complete proof uses the saved certificate.
 for arg in sys.argv[1:]:
  d=int(arg)
  assert d>1 and d%2
  print(d,edges(d))
