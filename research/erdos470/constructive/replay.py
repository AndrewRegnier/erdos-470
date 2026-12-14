"""Independent check of the strongest five-prime job, using python-flint."""
from flint import fmpz
from math import gcd,prod,log,isclose
from itertools import combinations
from feasibility import ps
m=9*7*11**3
s=13*8*1464
assert (m,s)==(83853,152256)
E=6
assert sum(d for d in range(1,E+1) if m%d==0)<E
rows=below=passed=eligible=0
model=0.
dominant=0.
for X in combinations([p for p in ps if 11<p<=650],3):
 M=m*prod(X);S=s*prod(x+1 for x in X);D=2*M-S
 if D<=0 or E%gcd(M,S) or (X[-1]-1)*D>2*S:continue
 assert 2*S//D+1<=2000000
 for p in ps:
  if p<=X[-1] or p*D<=S:continue
  A=S*(p+1)-E;B=p*D-S
  if A<B*(p+1):break
  rows+=1
  if A//B*M*p<=10**21:below+=1;continue
  g=gcd(2*M*p,B)
  if E%g:continue
  eligible+=1
  assert A%B or not fmpz(A//B).is_prime()
  A//=g;B//=g
  R=[r for r in ps[:11] if B%r]
  if gcd(A,prod(R))>1 or any(A%r for r in ps[:11] if not B%r):continue
  passed+=1
  u=prod(r/(r-1) for r in R)/(B*log(A/B))
  model+=u
  if M==3605427441:dominant+=u
print(rows,below,eligible,passed,model,dominant)
assert (rows,below,eligible,passed)==(48996,278,16395,7867)
assert isclose(model,2.34971e-5,rel_tol=3e-6)
a=1787;b=1201807360
assert 6*(a+b)==2*3605427441 and 6*b==7210844160
C=b*(b+a)-a
u,v=2502719,577109566907
assert u*v==C and u<v and fmpz(u).is_prime() and fmpz(v).is_prime()
assert all((x+b)%a for x in (1,u))
print(C,u,v,(-b)%a,u%a)
