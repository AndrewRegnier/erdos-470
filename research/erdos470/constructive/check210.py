"""Independent arithmetic checks for the saved certificates, no external dependencies."""
from pathlib import Path
from hashlib import sha256
from math import gcd,isqrt,prod
from fractions import Fraction as F
import ast
assert __debug__
def prime(t):
    return t>1 and all(t%i for i in range(2,isqrt(t)+1))
def divisors(fs):
    d=[1]
    for p,a in fs:
        assert prime(p)
        d=[x*p**i for x in d for i in range(a+1)]
    return sorted(d)
for fs,M in [([(5,2),(7,2),(11,1),(13,1),(17,1),(19,1),(23,1)],1301375075),
             ([(p,1) for p in [5,7,11,13,17,19,23,29,37]],39896441585)]:
    D=divisors(fs)
    m=D[-1]; s=sum(D);h=gcd(2*m,s)
    assert m==M and h==1330 and 50*(2*m-s+32)<=s<2*m
    r=0;bits=1
    for d in D[:-1]:
        assert d<=r+4
        if d<=100:
            bits|=bits<<d
            assert bits>>15&1==0
        else:
            if bits:
                assert all(bits>>i&1 for i in range(16,r-15))
                bits=0
            assert d+32<=r+1
        r+=d
    print('seed verified',M)
lines=Path('sparse210.log').read_text().splitlines()
assert lines[0].split()[0]==sha256(Path('sparse210.py').read_bytes()).hexdigest()
for line in lines:
    if not line.startswith('m '):continue
    m=int(line.split()[1])
    tail=ast.literal_eval(line.split('tail ')[1].split(' N')[0])
    fs=[(3,2),(5,1),(7,1)] if m==315 else [(3,1),(5,1),(7,1),(11,1)]
    N=m*prod(tail)
    d=divisors(fs+[(p,1) for p in tail])
    assert len(d)==len(set(d)) and d[-1]==N
    E=sum(d)-2*N
    assert E>0
    for p,_ in fs+[(p,1) for p in tail]:
        assert sum(t for t in d if (N//p)%t==0)<2*(N//p)
    S=sum(divisors(fs));R=S-m
    a,b=tail[0],tail[3]
    j=6+(a-R+5+b-a-1)//(b-a)
    B=3+a*j+3*(b-a)
    W=(1+a+b)*R-2*B+1
    assert b-a<=R-5 and 6<=j<=R and W>=m and W+m>=m*a and W+m+m*a>=m*b
    assert tail[5]<a*a and 6*R>=2*tail[5] and m*(1+a+b)+1>=2*B
    assert W+m*(1+a+b)>=2*tail[5] and a*R>=m
    if len(tail)==7:
        H=gcd(E,2*N)
        assert S<(S//H+1)*H<min(a,B)<E and 7*R>=2*tail[6] and tail[6]<a*a
    else:
        assert tail[-1]>=a*a and len(tail)*R<2*tail[-1]
        n=m*prod(tail[:6]); Rn=S*prod(p+1 for p in tail[:6])-n
        assert 2*B<=min(n+1,Rn) and n<=tail[6]*Rn and E>=B
        sigma=1
        for p in tail[6:]:
            assert p*B+2*B-1<=sigma*Rn
            sigma*=p+1
    print('primitive verified',N,'B',B,'E',E)
def geo(x,k):return sum(x**i for i in range(k+1))
assert geo(-F(3,2),6)>4 and geo(-F(3,2),2)**2/2>1
assert geo(-F(162,100),2)>2 and geo(-F(162,100),4)>4
assert geo(-F(231,100),2)>4 and F(88,100)**4*F(3,2)**2>1
assert F(19,100)*F(49,9)>1
log=Path('lean210.log').read_text()
assert not any(s in log for s in ('sorry','warning','error'))
for key in ('Assembly210.bridge','Assembly210.bridgeWindow','Sparse210.restart','Boundary210.bottleneck','Floor209.delete210'):
    assert f"'{key}' depends on axioms: [propext, Classical.choice, Quot.sound]" in log
print('checks passed')
