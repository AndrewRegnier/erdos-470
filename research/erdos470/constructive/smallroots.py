"""Emit small-prime local obstructions with explicit nonsplit factors."""
from flint import fmpz
for q in (3,5,11,17,19):
 for a in range(2,180,2):
  s=(q**(a+1)-1)//(q-1)
  if s.bit_length()>138:break
  for l,_ in fmpz(s).factor():
   assert l.is_prime()
   for E in (7,11):
    if fmpz(-2*E).jacobi(l)!=1:print(q,a,E,l)
