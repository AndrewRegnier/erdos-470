"""Necessary half-exponent tests, no bound on the prime base."""
from collections import Counter
from functools import lru_cache

@lru_cache(None)
def factors(n):
    out = []
    i = 2
    while i*i <= n:
        e = 0
        while n%i == 0:
            e += 1
            n //= i
        if e:
            out.append((i,e))
        i += 1
    if n > 1:
        out.append((n,1))
    return out

@lru_cache(None)
def roots(r,k):
    return {p for p in range(2,r) if (pow(p,k,r)-3*p+3)%r == 0
            and pow(2*(1-p),(r-1)//2,r) == 1}

def screen(a):
    if any(l%24 not in (1,5,7,11) for l,_ in factors(2*a+1)):
        return 'length'
    forced = [(l,e) for l,e in factors(a-1) if l%8 in (3,5)]
    if any(e%2 for _,e in forced):
        return 'shift'
    for l,e in forced:
        u = (a-1)//l**e
        if pow(-2*u,(l-1)//2,l) == 1:
            continue
        for r,_ in factors((l**(e+1)-1)//(l-1)):
            if r%24 not in (1,5,7,11) or any(r == j for j,_ in forced):
                return 'sigma'
            if r <= 5000 and not roots(r,2*a%(r-1)):
                return 'sigma'
    return 'open'

def controls():
    for l in (5,11,13,19,29):
        for u in range(1,l):
            for t in range(l):
                p = 1+l*t
                mod = l**3
                k = 2*l*l*u
                # Evaluate the geometric sum directly by binary block doubling.
                def geom(n):
                    if not n: return 0
                    if n%2: return (geom(n-1)+pow(p,n-1,mod))%mod
                    return geom(n//2)*(1+pow(p,n//2,mod))%mod
                assert (geom(k+3)-3*p-l*l*(t*t+2*u))%mod == 0
    # Directly evaluate the two polynomials instead of using the unit identity.
    assert roots(31,22) == {27} == {p for p in range(1,31)
        if (p**52-3*p+3)%31 == 0 and any(
        (sum(p**i for i in range(53))-3*p-2*x*x)%31 == 0 for x in range(31))}

if __name__ == '__main__':
    controls()
    counts = Counter()
    first = {}
    for a in range(26,1000001,24):
        status = screen(a)
        counts[status] += 1
        first.setdefault(status,a)
    print(counts,first)
    print('a=26 mod 31 roots',roots(31,22))
    print('p mod 37200', [p for p in range(37200) if p%48==1 and p%31==27 and p%25 in (1,6,21)])
