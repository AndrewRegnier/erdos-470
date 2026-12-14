"""Select high-index prefixes with up to five new primes."""
from feasibility import core,ps
from math import prod,gcd
for a in range(1,9):
 for r in (5,7):
  for b in range(1,6):
   for p in [11,13,17,19,23,29,31,37,41]:
    for c in range(1,4):
     F=[(3,a),(r,b),(p,c)]
     m,s,H=core(F)
     if s>=2*m or s>500*(2*m-s) or m>10**10: continue
     H=[e for e in H if e<=p and (e%3==0 or e%3==(-s)%3) and (e%gcd(s,3**a)==0)]
     if not H:continue
     P=[x for x in ps[:120] if x>max(p,s//(2*m-s))][:5]
     if s*prod(x+1 for x in P)<=2*m*prod(P):continue
     print(f'z{a}_{r}_{b}_{p}_{c}',m,s,p,3,650,*H,0)
