"""Small independent checks for the odd recovery criterion and desktop minima."""
from math import gcd,prod,comb
from pathlib import Path
import json
assert __debug__
root=Path(__file__).parent
def factors(n):
    d=2
    while d*d<=n:
        if n%d==0:
            a=0
            while n%d==0:
                a+=1;n//=d
            yield d,a
        d+=1
    if n>1:yield n,1
def sigma(n):return prod(sum(p**i for i in range(a+1)) for p,a in factors(n))
total=0
for line in (root/'meet193.log').read_text().splitlines():
    if not line.startswith('core '):continue
    x=line.split();C,S,F,l,r,t,pos,h,e,A,B=map(int,x[1:6:2]+x[7:9]+x[10:17:2]+x[-2:])
    if t<10**12:continue
    assert S==sigma(C) and gcd(C,A*B)==gcd(A,B)==1
    assert sigma(A)*sigma(B)*S-2*C*A*B==e>F and h==0
    assert all(p>F for p,a in factors(A*B))
    s={0}
    for d in range(1,F+1):
        if C%d==0:s|={v+d for v in s}
    assert F not in s
    total+=t
print('pairs',total)
count=tests=0
for n in range(3,30000,2):
    f=list(factors(n));s=sigma(n)
    if s<=2*n or any(sigma(n//p)>=2*(n//p) for p,a in f):continue
    Q=max(p**a for p,a in f);V=n//Q;T=s&-s
    count+=1
    for A in range(1,min(T,V)+1):
        if V%A:continue
        B=V//A
        # Decode directly from the two residues, without using E.
        u=(T-2*n)%(2*T)
        z=u+2*T*((s-u)*pow(2*T,-1,B)%B)
        assert z==s-2*n
        tests+=1
print('primitive',count,'decodings',tests)
n=836;Q=19;A=11;B=4;F=40
assert n==Q*A*B and sigma(n)==1680 and sigma(n)-2*n==8
assert all(sigma(n//p)<2*(n//p) for p,a in factors(n))
assert F<2*n//Q and (2*n+F)%32==16 and (sigma(n)-F)%B==0
P=json.loads((root/'moving470.json').read_text())[0]['primes']
n=prod(P);s=prod(p+1 for p in P);T=s&-s;Q=P[-1];A=1
assert all(s//(p+1)<2*(n//p) for p in P) and s>2*n
for i,p in enumerate(P[:-1]):
    if A*p>T:break
    A*=p
B=n//Q//A
assert (2*n+2)%(2*T)==T and (s-2)%B!=0
print('74-prime control',i,'omitted prefix primes',A.bit_length(),'prefix bits',B.bit_length(),'retained bits',sum((s-2)%p!=0 for p in P),'mismatches')
