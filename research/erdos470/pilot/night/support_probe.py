from math import prod,isqrt
from fractions import Fraction as F
def primes(n):return [p for p in range(11,n+1,2) if all(p%d for d in range(2,isqrt(p)+1))]
def seed(f):
 ds=[1]
 for p,a in f:ds=[x*p**i for i in range(a+1) for x in ds]
 ds.sort();n=ds.pop();s=sum(ds);bits=1;gap=0;z=0
 for d in ds:
  gap=max(gap,d-z);z+=d;bits|=bits<<d
 c=((~bits)&((1<<(s//2+1))-1)).bit_length()
 return n,s,c,gap,[x for x in range(6,c,6) if not bits>>x&1][:10]
if __name__=='__main__':
 ps=primes(151)
 for i,p in enumerate(ps[:10]):
  print(p,seed([(3,2),(5,1),(p,1)]))
  for j,r in enumerate(ps[i+1:],i+1):
   if F(78,45)*F(p,p-1)*prod(F(q,q-1) for q in ps[j:j+4])<=2:break
   n,s,c,g,h=seed([(3,2),(5,1),(p,1),(r,1)])
   if g>2 or h or s-2*c<.8*n:print('hard',p,r,n,s,c,g,h)
