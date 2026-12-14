"""Exact linear-linear tail exclusion for the widest E=18 census box."""
from math import gcd,prod
from flint import fmpz
assert __debug__
F=[(3,9),(7,3),(13,6),(19,2)]
M=prod(p**a for p,a in F)
S=prod((p**(a+1)-1)//(p-1) for p,a in F)
t=1251247
assert fmpz(t).is_prime()
U=S*t
V=M*(t-1)
G=2*V-U
base=(2*V)//G
m=M*t**3
s=S*((t**4-1)//(t-1))
assert G>0 and base==2*m//(2*m-s) and base%2==0
q0=base+1
qmax=1+(2*U-1)//G
vmax=(U*(q0+1)-1)//(2*V*q0-U*(q0+1))
assert vmax>qmax>q0
print('bounds',q0,qmax,vmax,flush=True)
for a in range(1,100):
 if a>=3 and t**a>S*(qmax+1)*(vmax+1)-18:
  print('all higher excluded from',a,flush=True);break
 m=M*t**a;s=S*((t**(a+1)-1)//(t-1));d=2*m-s
 assert d>0
 if 18%gcd(2*m,s):
  print('gcd',a,gcd(2*m,s),flush=True);continue
 C=2*m*s-18*d
 print('factoring',a,C,flush=True)
 factors=[(int(p),j) for p,j in fmpz(C).factor()]
 print(factors,flush=True)
 assert all(fmpz(p).is_prime() for p,j in factors) and prod(p**j for p,j in factors)==C
 divisors=[1]
 for p,j in factors:divisors=[x*p**i for i in range(j+1) for x in divisors]
 residues=[x for x in divisors if x*x<C and (x+s)%d==0 and (C//x+s)%d==0]
 print('divisors',len(divisors),'matches',residues,flush=True)
 assert not residues
else:raise AssertionError
print('complete linear pair')
