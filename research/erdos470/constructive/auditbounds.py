"""Independent integer checks of the hard-core range, cap and native arithmetic hypotheses."""
from math import prod,gcd,isqrt
from pathlib import Path
assert __debug__
def prime(n):return n>1 and all(n%p for p in range(2,isqrt(n)+1))
def geometric(p,a):return sum(p**i for i in range(a+1))
lines=[tuple(map(int,l.split())) for l in Path('phase2/bounds').read_text().splitlines()[:-1]]
for E,exps,cap,bcap,bits in [(2,[7,3,4,3],32,23,38),(18,[9,3,6,2],37,20,39)]:
 M=prod(p**e for p,e in zip([3,7,13,19],exps))
 S=prod(geometric(p,e) for p,e in zip([3,7,13,19],exps))
 ts=[t for t in range(S//(2*M-S)+1,1196000) if prime(t)] if E==2 else [1251247]
 assert prime(ts[0])
 seen=[];count=0
 for t in ts:
  for j in range(1,6):
   n=M*t**j;s=S*geometric(t,j)
   if j<5 and E%gcd(n,s):continue
   seen.append((t,j))
   U,V=(s,n) if j<5 else (S*t,M*(t-1))
   d=2*n-s;g=2*V-U
   assert g>0 and d>0
   l=(s//d+1)|1;h=4*V//g
   assert t<l<h<2**bits
   R=0
   for q in range(l,2*V//g+1,2):
    if prime(q):
     assert s*(q*q+q+1)>=2*n*q*q and g*q>U
     R=max(R,2*V*q//(g*q-U))
   q=max(l,2*V//g+1)
   R=max(R,2*V*(q-1)//(g*q-2*V))
   assert R<=(t*l)**2
   K=(6*S+E)*t*h*R
   assert t**(cap+2)*t**3>K**4 and l**(bcap+2)*t**3>K**4
   for a in range(j,cap+1 if j==5 else j+1):
    m=M*t**a;H=S*geometric(t,a)
    if E%gcd(m,H):continue
    assert 2*m>H and H*n>=s*m and U*m>=H*V
    assert 4*m//(2*m-H)<=h and H//(2*m-H)>=l-2
    count+=1
 if E==2:assert seen==[row[:2] for row in lines]
 print(M,S,len(ts),len(seen),count,'caps verified',cap,bcap)
