"""Integer checks for denomgrowth.md, Python 3 with assertions enabled."""
from math import gcd,prod
assert __debug__
# Ratio in the r bound increases for ell >= 32.
assert 2*33**18>34**18
assert (65536*4096)**6*2**32>(16**2*96*33**3)**6
assert 65536**2>=180*96*2**16
assert 6*15<65536**2
assert 65536**2>8*7**2
assert 8*33<2**32
assert 2**32>6**3
for L in range(1,20):
    for D in range(1,20):
        lhs=2*L*(4*D+(5+L)*L)+4*(L*(D+L+1)+D+2)
        rhs=2*(L**3+7*L**2)+4*(L+3*L*D+D+2)
        assert lhs==rhs
# Geometric sum of sqrt(2^j) is <4 times the largest term.
assert 2*3**2>4**2

def factors(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            a=0
            while n%p==0:
                n//=p
                a+=1
            out.append((p,a))
        p+=1
    if n>1: out.append((n,1))
    return out

def check(fs):
    n=prod(p**a for p,a in fs)
    s=prod((p**(a+1)-1)//(p-1) for p,a in fs)
    k=n//gcd(s,n)
    b=s//gcd(s,n)
    M=prod(p**a for p,a in fs if a!=2)
    good=prod(p*p for p,a in fs if a==2 and p%3==2)
    assert (k*(s//prod(p*p+p+1 for p,a in fs if a==2)))%good==0
    assert sum(a==2 and p%3==1 for p,a in fs)<=sum(e for p,e in factors(s) if p==3)
    assert 2**sum(a%2 for p,a in fs)<=b
    u=v=w=su=sv=sw=1
    for p,a in fs:
        z=(p**(a+1)-1)//(p-1)
        if a==2 and p%3==2 and p%5==1:
            u*=p**a
            su*=z
        elif a==4 and p not in (3,5) and p%3==1 and p%5!=1:
            v*=p**a
            sv*=z
        else:
            w*=p**a
            sw*=z
    assert u*v*w==n and k*sv*sw%u==0 and k*su*sw%v==0
    if s>2*n and all((s//((p**(a+1)-1)//(p-1)))*((p**a-1)//(p-1))<2*(n//p) for p,a in fs):
        assert all((s-2*n)*p**a<2*n for p,a in fs)
        return 1
    return 0

if __name__=='__main__':
    from itertools import product
    count=pa=0
    for n in range(3,100001,2):
        pa+=check(factors(n))
        count+=1
    for a in product(range(1,6),repeat=5):
        pa+=check(list(zip((3,5,7,11,13),a)))
        count+=1
    print('controls',count,'primitive abundant',pa)
