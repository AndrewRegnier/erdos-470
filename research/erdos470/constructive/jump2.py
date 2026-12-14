"""At the dominant four-power prefix, reduce linear pairs to finite products.
The remaining exponents are unrestricted unless explicit classes are tested."""
from math import prod,gcd
from flint import fmpz
from pathlib import Path
import sys
assert __debug__
powers=[(3,7),(7,3),(13,4),(19,3)]
M=prod(p**j for p,j in powers)
S=prod((p**(j+1)-1)//(p-1) for p,j in powers)
def data():
 for line in Path('finals/top2.log').read_text().splitlines():
  if not line[0].isdigit():continue
  w,l,h,*v=map(int,line.split())
  if v[:-3]!=[z for p,j in powers for z in (p,p**j,0)]:continue
  t,x,step=v[-3:];a=0
  while x>1:assert x%t==0;x//=t;a+=1
  assert fmpz(t).is_prime() and w==h-l+1
  yield w,t,a,step
def cap(t):
 U,V=S*t,M*(t-1)
 g=2*V-U
 assert g>0
 qmax=1+(2*U-1)//g
 for a in range(1,100):
  m=M*t**a;s=S*((t**(a+1)-1)//(t-1))
  q0=max(t+2,(s//(2*m-s)+1)|1)
  D=2*V*q0-U*(q0+1)
  if D>0:
   vmax=(U*(q0+1)-1)//D
   if t**a>S*(qmax+1)*(vmax+1)-2:return a
 raise ArithmeticError(t)
def factor(t,a):
 m=M*t**a;s=S*((t**(a+1)-1)//(t-1));d=2*m-s
 assert d>0
 if gcd(m,s)>1 or s%3!=2:return 'local'
 # q and v linear must both be 1 mod 3 since 3 does not divide sigma(N)
 C=2*m*s-2*d
 fac=[(int(p),j) for p,j in fmpz(C).factor()]
 assert all(fmpz(p).is_prime() for p,j in fac) and prod(p**j for p,j in fac)==C
 divs=[1]
 for p,j in fac:divs=[x*p**i for i in range(j+1) for x in divs]
 assert not any(x*x<C and (x+s)%d==0 and (C//x+s)%d==0 for x in divs)
 return [len(divs),fac]
def even(t,a,j):
 # N/mt^a square => -mt^a is square at every odd prime of S and 1 mod 8
 for b in ([a,a+1] if j==1 else [a]):
  x=-M*t**b
  if x%8==1 and all(pow(x,(p-1)//2,p)==1 for p in [5,41,181,30941]):return True
 return False
if __name__=='__main__':
 vals=sorted(data(),reverse=True)
 assert all(S%p==0 and fmpz(p).is_prime() for p in [5,41,181,30941])
 if len(sys.argv)==1:
  print('total',len(vals),sum(w for w,*_ in vals))
  print('both even excluded',sum(w for w,t,a,j in vals if not even(t,a,j)))
  print('both linear local',sum(w for w,t,a,j in vals if not any(gcd(M*t**b,S*((t**(b+1)-1)//(t-1)))==1 and S*((t**(b+1)-1)//(t-1))%3==2 for b in range(a,cap(t),j or 100))))
 else:
  t=int(sys.argv[1])
  for a in range(1,cap(t)):
   print(t,a,factor(t,a),flush=True)
  print('complete',t,cap(t))
