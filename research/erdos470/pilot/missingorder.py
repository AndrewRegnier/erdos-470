"""Finite checks of missingorder.md. No claim of numerical asymptotic constants."""
from math import gcd, isqrt, prod
from collections import Counter
from uniformorder import primes


def check_cosets():
    c=Counter()
    for r in primes(350):
        if r<5: continue
        squares={x*x%r for x in range(r)}
        for M in range(2,r,2):
            g=gcd(M,r-1)
            n=(r-1)//g
            if n==1: continue
            groups={}
            for z in range(1,r):
                groups.setdefault(pow(z,M,r),[]).append(z)
            assert len(groups)==n and all(len(v)==g for v in groups.values())
            for J,F in [(1,1),(1,2),(3,2),(5,7)]:
                if J%r==0: continue
                s=1 if F%2==0 else 2
                for y,coset in groups.items():
                    if y==1: continue
                    total=bad=0
                    for z in coset:
                        A=(J*(pow(z,M+s,r)-1)*pow(z-1,-1,r)-F*z)%r
                        B=((z-1)*(J*y*z**s-J-F*z*(z-1)))%r
                        assert B==A*(z-1)**2%r
                        total+=0 if B==0 else 1 if B in squares else -1
                        bad+=A not in squares
                    assert total**2<=9*r
                    assert (g-2-2*bad<=0 or (g-2-2*bad)**2<=9*r)
                    c['cosets']+=1
                    c['inputs']+=g
    print(c)


def experiment():
    # A small artificial M. This is a direct check, not an estimate of BV errors.
    small=primes(20000)
    M=prod(max(q**i for i in range(1,10) if q**i<=50) for q in small if q<=50)
    c=Counter()
    for ell in (53,59,61,67,71):
        for r in small:
            if (r-1)%ell or (r-1)//ell<2: continue
            d=(r-1)//ell
            if M%d: continue
            assert gcd(r-1,M)==d
            c['testers']+=1
            for J,F in [(1,1),(1,4),(3,1)]:
                s=1 if F%2==0 else 2
                squares={x*x%r for x in range(r)}
                k=(M+s)%(r-1)
                assert k!=s
                bad=0
                for z in range(2,r):
                    a=J*(pow(z,k,r)-1)*pow(z-1,-1,r)-F*z
                    bad+=a%r not in squares
                c['rows']+=1
                c['below quarter']+=4*bad<r
                c['excluded']+=bad
                c['classes']+=r
    print(c)


if __name__=='__main__':
    check_cosets()
    experiment()
