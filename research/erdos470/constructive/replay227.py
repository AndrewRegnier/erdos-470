"""Independent inverse search via branching intervals of prime exponents."""
from bisect import insort
from functools import lru_cache
from math import gcd, prod
from time import process_time
assert __debug__

primes = [2]
for j in range(3,100000,2):
    for d in primes:
        if d*d > j:
            primes.append(j)
            break
        if j % d == 0:
            break

@lru_cache(maxsize=250000)
def prime(q):
    for d in primes:
        if d*d > q:
            return True
        if q % d == 0:
            return False
    raise ArithmeticError(q)

def run(P, rank):
    start = process_time()
    index = primes.index(P)
    group = primes[index:index+rank]
    if prod(group) <= 2*prod(p-1 for p in group):
        print(P, 'saturation excludes through', rank, flush=True)
        return

    boxes = full = tests = largest = supports = 0
    def split(A,N,S,U,V,K,fixed):
        x,p = A[0]
        g = (x-1)//(p-1)
        if gcd(g,K) == 1:
            yield A[1:],N,S,U//p*g,V//(p-1)*(x//p),K,fixed*g
        C = A[1:]
        insort(C,(x*p,p))
        yield C,N*p,S//g*(g*p+1),U,V,K,fixed

    def solve(A,N,S,U,V,K,fixed):
        nonlocal full
        full += 1
        if U <= 2*V:
            return
        if S >= 2*N:
            if 2 <= S-2*N < P:
                raise ArithmeticError(('hit',P,N,S-2*N))
            return
        assert A
        for child in split(A,N,S,U,V,K,fixed):
            solve(*child)

    def last(A,N,S,U,V,K,fixed):
        nonlocal boxes,tests,largest
        boxes += 1
        if S >= 2*N:
            return
        if U < 2*V:
            lo = max(prev+1,(S-P)//(2*N-S)+1)
            hi = (2*V-1)//(2*V-U)
            if hi < lo:
                return
            if hi-lo <= 16 or not A:
                largest = max(largest,hi)
                for q in range(lo|1,hi+1,2):
                    if fixed%q and prime(q):
                        tests += 1
                        C = A.copy()
                        insort(C,(q*q,q))
                        solve(C,N*q,S*(q+1),U*q,V*(q-1),K*q,fixed)
                return
        assert A and U != 2*V
        for child in split(A,N,S,U,V,K,fixed):
            last(*child)

    def cap(A,N,S,U,V,K,fixed):
        if S >= 2*N:
            return 0,1
        if U < 2*V:
            return U,V
        assert A and U != 2*V
        parts = [cap(*child) for child in split(A,N,S,U,V,K,fixed)]
        (a,b),(c,d) = parts[0],parts[-1]
        return (a,b) if a*d >= b*c else (c,d)

    def grow(A,N,S,U,V,K,fixed,i,r):
        nonlocal supports, prev
        if r == 1:
            supports += 1
            prev = primes[i-1]
            last(A,N,S,U,V,K,fixed)
            return
        if S >= 2*N:
            return
        a,b = cap(A,N,S,U,V,K,fixed)
        while True:
            window = primes[i:i+r]
            assert len(window) == r
            if a*prod(window) <= 2*b*prod(p-1 for p in window):
                return
            p = window[0]
            grow(A+[(p*p,p)],N*p,S*(p+1),U*p,V*(p-1),K*p,fixed,i+1,r-1)
            i += 1

    prev = P
    grow([(P*P,P)],P,P+1,P,P-1,P,1,index+1,rank-1)
    print('P',P,'rank',rank,'supports',supports,'prefix boxes',boxes,'q tests',tests,
          'largest q bound tested',largest,'full boxes',full,'hits 0, cpu',round(process_time()-start,3),flush=True)

for job in [(5,6),(5,7),(5,8),(5,9),(7,14),(7,15)]:
    run(*job)
