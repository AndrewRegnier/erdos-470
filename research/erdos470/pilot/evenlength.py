"""Finite checks of the local and exceptional-character steps in evenlength.md."""
from math import gcd,lcm,isqrt,prod
from collections import Counter
assert __debug__
def prime(n):return n>=2 and all(n%p for p in range(2,isqrt(n)+1))
def leg(a,p):
    v=pow(a,(p-1)//2,p)
    return -1 if v==p-1 else v
def sf(x):
    for p in range(2,isqrt(x)+1):
        while x%(p*p)==0:x//=p*p
    return x
def disc(x):return x if x%4==1 else 4*x
def character(d,a):
    # Kronecker (d/a) at positive odd units
    assert a%2 and gcd(a,d)==1
    ans=1
    for p in range(3,isqrt(a)+1,2):
        while a%p==0:
            ans*=leg(d,p)
            a//=p
    return ans*leg(d,a) if a>1 else ans

def check():
    c=Counter()
    for d in sorted({disc(-sf(k)) for k in range(1,41)}):
        for ell in [3,5,7,11,13]:
            Q=lcm(abs(d),ell,8)
            U=[a for a in range(1,Q,2) if gcd(a,Q)==1 and a%ell==1]
            T=[a for a in U if character(d,a)<0]
            if abs(d)==ell:
                assert not T
                c['conductor exceptions']+=1
                continue
            assert len(T)*2==len(U)
            c['cosets']+=1
            harmful=0
            for f in range(-Q,Q+1):
                if not f or abs(f)==1 or Q%f or disc((-1 if f<0 else 1)*sf(abs(f)))!=f:continue
                values=[character(f,a) for a in T]
                assert sum(values) in [-len(T),0,len(T)]
                if sum(values)>0:
                    assert abs(f)==ell
                    harmful+=1
                    c['harmful projections']+=1
            assert harmful==1
            for r in range(ell+1,400,ell):
                if r%2==0 or not prime(r) or leg(d,r)!=-1:continue
                roots=[x for x in range(2,r) if pow(x,ell,r)==1]
                assert len(roots)==ell-1
                for x in roots:
                    assert sum(pow(x,i,r) for i in range(ell))%r==0
                c['tester primes with multiplicity']+=1
                c['forbidden roots']+=len(roots)
    print(dict(c))
if __name__=='__main__':check()
