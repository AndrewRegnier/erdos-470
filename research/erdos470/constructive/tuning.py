"""Exact first crossings satisfying a prescribed number of 2-adic bits."""
from flint import fmpz
from math import gcd,prod
from feasibility import ps
def solve(b,r,A):
 M=3 if b==2 else 15
 v=s=1;F=[]
 def add(p,e):
  nonlocal v,s
  assert fmpz(p).is_prime() and p>2*M and (not F or p>F[-1][0])
  F.append((p,e));v*=p**e;s*=(p**(e+1)-1)//(p-1)
 for p in ps:
  if p<=2*M or p%3!=2:continue
  if len(F)<r-1:
   if p%8==1 and gcd(v,p+1)==1:add(p,1)
   continue
  if (b+1)*v*p*p<=b*s*(p*p+p+1):break
  add(p,2)
 def threshold():return b*s//((b+1)*v-b*s)
 def nxt(n,res,step):
  n+=(res-n)%step
  while not fmpz(n).is_prime():n+=step
  return n
 while threshold().bit_length()<A+18:
  add(nxt(max(F[-1][0]+1,threshold()+3),2,3),2)
 for _ in range(5):
  P=threshold()
  p=nxt(P+3,next(i for i in range(2,48,3) if i%2 and v*i*i%16==9),48)
  add(p,2)
  d=(b+1)*v-b*s;Q=b*s//d
  modulus=2**A
  residue=(b*s-(b+1))*pow(d,-1,modulus)%modulus
  while residue%15!=14:residue+=modulus
  step=15*modulus
  x=Q-(Q-residue)%step
  while x>p and (gcd(x+1,v)>1 or not fmpz(x).is_prime()):x-=step
  if x<=p or b*s-d*x<=b+1:continue
  if b*s*(x+1)*p*(p+1)>=(b+1)*v*x*(p*p+p+1):continue
  add(x,1)
  N=M*v;S=(2*M*b//(b+1))*s
  assert gcd(v,S)==1 and S>2*N and (S-2*N-2*M)%(2**A)==0
  assert sum(e%2 for q,e in F)==r
  assert b*s%(2**A)==(b+1)*(v+1)%(2**A)
  assert (b*s&(-b*s))==((v+1)&(-v-1))
  for q,e in F+([(3,1)] if M==3 else [(3,1),(5,1)]):
   assert S*q*(q**e-1)<2*N*(q**(e+1)-1)
  print(b,r,A,len(F),N.bit_length(),(b*s&(-b*s)).bit_length()-1,p,x,flush=True)
  return
 raise RuntimeError((b,r))
if __name__=='__main__':
 for b in [2,4]:
  for r in [1,2,4]:solve(b,r,32)
