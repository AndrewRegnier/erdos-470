"""Finitary controls for the near-dominant multiplier argument."""
from math import prod,isqrt
from flint import fmpz
assert __debug__
def norm(k,c):
    # Reduce (2c² x²-1)^(2k)+2c² x²-2 at x²+x+1=0.
    A,B=-2*c*c-1,-2*c*c
    a,b=1,0
    for _ in range(2*k):a,b=A*a-B*b,B*a+(A-B)*b
    a+=A-1;b+=B
    return a*a-a*b+b*b,a,b
def check(k):
    n,a,b=norm(k,1)
    fs=[(int(p),i) for p,i in fmpz(n).factor_smooth(45)]
    assert all(fmpz(p).is_prime() for p,i in fs)
    assert prod(p**i for p,i in fs)==n
    divs=[1]
    for p,i in fs:divs=[d*p**j for j in range(i+1) for d in divs]
    roots=[]
    for w in divs:
        r=(isqrt(4*w-3)-1)//2
        if r*r+r+1==w:roots.append(r)
    print('k',k,'norm',n,'factorization',fs,'divisors',len(divs),'integer roots',roots)
    assert not any(2*r*r-1>10**9 for r in roots)
if __name__=='__main__':
    for k in (24,48):check(k)
    for k in (1,2,3,24,48,120):
        for c in range(1,30):
            n,a,b=norm(k,c)
            for r in range(3,150,2):
                w=r*r+r+1;q=2*(r*c)**2-1
                assert (pow(q,2*k,w)+q-1-a-b*r)%w==0
                assert (n-(a+b*r)*(a+b*r*r))%w==0
    print('reduction controls',6*29*74)
