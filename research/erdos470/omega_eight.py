"""Exhaust finite prefixes of all odd n with at most eight prime factors, counted with multiplicity."""
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from itertools import groupby
from math import gcd, isqrt

counts = Counter()

@lru_cache(maxsize=200000)
def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n)+1, 2))

def divisors(factors):
    result = [1]
    for p, copies in groupby(factors):
        previous = result[:]
        power = 1
        for _ in copies:
            power *= p
            result.extend(power * x for x in previous)
    return sorted(result)

def extend_sigma(sigma, factors, p):
    if not factors or p != factors[-1]:
        return sigma * (p + 1)
    a = factors.count(p)
    return sigma // ((p**(a+1)-1)//(p-1)) * ((p**(a+2)-1)//(p-1))

def certificate(ds, limit):
    # Return L, B, known low sums, and a proof that [L,total-L] is covered.
    total = sum(ds)
    prefix = 0
    gap = 0
    for d in ds:
        gap = max(gap, d-prefix)
        prefix += d
    prefix = 0
    bits = 1
    answer = None
    for i, d in enumerate(ds):
        if prefix + d > limit:
            break
        prefix += d
        bits |= bits << d
        missing = (~bits) & ((1 << (prefix//2+1))-1)
        L = missing.bit_length()
        if L > prefix//2 or answer and L >= answer[0]: continue
        h = prefix
        for y in ds[i+1:]:
            if y > h-2*L+1: break
            h += y
        if h == total:
            answer = L, gap, bits & ((1<<L)-1)
            # A set of odd divisors always misses 2. L=3 is optimal.
            if L == 3: break
    return answer

def grow(m, sigma, a, b, cert):
    if cert is None: return False
    L, gap, _ = cert
    S = sigma-m
    width = S-2*L+1
    return ((gap*b <= width and m <= width+a*S) or
            (b <= width and m <= width+a and gap*b <= width+m))

def covers_low(m, sigma, cert):
    L, _, bits = cert
    stride = gcd(2*m,sigma)
    return all((bits >> x) & 1 for x in range(stride,L,stride))

def direct(n, sigma, fs):
    if sigma < 2*n: return
    ds = divisors(fs)[:-1]
    assert sum(ds) == sigma-n
    goal = sigma-2*n
    def represent(i, x):
        if not x: return True
        i = bisect_right(ds,x,0,i)-1
        return i >= 0 and (represent(i,x-ds[i]) or represent(i,x))
    assert represent(len(ds),goal), (n,fs,goal)
    counts['direct'] += 1

def finish(M, Z, fs, cert):
    # Last prime q is fresh. Test every q with Mq abundant.
    D = 2*M-Z
    lo, hi = fs[-1]+2, (Z-1)//D
    if lo > hi: return
    if cert is None:
        cert = certificate(divisors(fs)[:-1], 100000)
    if cert is not None:
        L, B, bits = cert
        # For q up to h the q-scaled proper divisors extend the interval.
        h = min(hi,(Z-M-2*L+1)//B)
        if h >= lo:
            if not covers_low(M,Z,cert):
                start = max(lo,(Z-L)//D+1)
                for q in range(start|1,h+1,2):
                    e = Z-D*q
                    if not (bits>>e)&1 and prime(q):
                        direct(M*q,Z*(q+1),fs+(q,))
            counts['final intervals'] += 1
            lo = h+1
    for q in range(lo|1,hi+1,2):
        if prime(q):
            direct(M*q,Z*(q+1),fs+(q,))

def last_two(m,s,fs):
    counts['prefixes'] += 1
    p=fs[-1]
    M=m*p
    Z=extend_sigma(s,fs,p)
    if Z<2*M:
        direct(M*p,extend_sigma(Z,fs+(p,),p),fs+(p,p))
        finish(M,Z,fs+(p,),None)
    d=2*m-s
    p=s//d+1
    if p>fs[-1] and prime(p):
        direct(m*p*p,s*(p*p+p+1),fs+(p,p))
    a=max(fs[-1]+2,s//d+1)
    b=2*s//d+2
    if a>b:return
    cert=certificate(divisors(fs)[:-1],10000)
    S=s-m
    D=d*a-s
    Z=s*(a+1)
    if (grow(m,s,a,b,cert) and covers_low(m,s,cert)
            and cert[1]*Z<=D*(S*a+s-2*cert[0]+1)):
        counts['span certificates']+=1
        return
    for p in range(a|1,b+1,2):
        if prime(p):
            child = cert if grow(m,s,p,p,cert) else None
            finish(m*p,s*(p+1),fs+(p,),child)

def walk(m,s,fs,r):
    if r==2:
        last_two(m,s,fs)
        return
    p=fs[-1] if fs else 3
    while s*(p+1)**r>2*m*p**r:
        if prime(p):
            sigma=extend_sigma(s,fs,p)
            if sigma<2*m*p:
                walk(m*p,sigma,fs+(p,),r-1)
        p+=2

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    for k in range(3,9):
        walk(1,1,(),k)
        print(k,dict(counts),flush=True)
