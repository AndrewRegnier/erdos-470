"""Exact two linear primes, with variable earlier exponents. Aggregate independently of any mask."""
from math import gcd,prod,isqrt
from pathlib import Path
from collections import Counter
from flint import fmpz
import sys
assert __debug__
def leaf(n,s,l,h,E):
 d=2*n-s;g=gcd(d,s)
 assert d>0 and E%g==0 and s>E
 # Both fresh primes must be 1 mod 3 when 3 does not divide E.
 if E==2 and s%3!=2:return True
 l=max(l,s//d+1);h=min(h,1+(2*s-1)//d)
 if l>h:return True
 mod=d//g
 cut=min(h+1,l+isqrt(h*h//mod)+1)
 if cut-l>300000:return False
 C['leaves']+=1
 for x in range(l,cut):
  C['near']+=1
  y,r=divmod(s*(x+1)-E,d*x-s)
  if not r and y>x and fmpz(x).is_prime() and fmpz(y).is_prime():
   raise ArithmeticError((n,x,y))
 if cut>h:return True
 vmax=(s*(cut+1)-E)//(d*cut-s)
 start=(pow(s//g,-1,mod)*(E//g)-1)%mod
 for T in range(start,vmax+h+1,mod):
  C['sums']+=1
  P=(s*(T+1)-E)//d
  A=T*T-4*P
  if A<=0 or isqrt(A)**2!=A:continue
  q=(T-isqrt(A))//2;r=T-q
  if cut<=q<=h and fmpz(q).is_prime() and fmpz(r).is_prime():raise ArithmeticError((n,q,r))
 return True
def solve(f,l,h,E):
 n=s=U=V=1;free=[]
 for p,x,j in f:
  if j:free.append((p,x,j));U*=p;V*=p-1
  else:n*=x;s*=(p*x-1)//(p-1)
 U*=s;V*=n
 assert 2*V>U
 # For a linear q all eligible r satisfy this upper bound if denominator is positive.
 if 2*V*l<=U*(l+1):
  if fmpz(l).is_prime():return False
  l+=1
  if 2*V*l<=U*(l+1):return False
 R=(U*(l+1)-1)//(2*V*l-U*(l+1))
 if R<=l:return True
 def visit(m,H,openp):
  z=m*prod(x for p,x,j in openp)
  if E%gcd(2*z,H):return True
  if not openp:return leaf(m,H,l,h,E)
  K=prod(p for p,x,j in openp)*(len(openp)*H*(h+1)*(R+1)+E)
  p,x,j=min(openp,key=lambda r:r[1])
  if x>K:return True
  rest=[item for item in openp if item[0]!=p]
  if not visit(m*x,H*((p*x-1)//(p-1)),rest):return False
  return visit(m,H,rest+[(p,x*p**j,j)])
 return visit(n,s,free)
for E in [6,18,2]:
 C=Counter()
 with Path(f'phase2/leftlinear-{E}').open('w') as out:
  for line in Path(f'phase2/tr-{E}.log').read_text().splitlines():
   if not line[0].isdigit():continue
   w,l,h,*v=map(int,line.split())
   f=list(zip(v[::3],v[1::3],v[2::3]))
   if sum(j!=0 for p,x,j in f)<=int(sys.argv[1]) and solve(f,l|1,h,E):
    C['closed']+=1;C['span']+=w
   else:
    print(line,file=out);C['open']+=1;C['left']+=w
 print(E,C,flush=True)
