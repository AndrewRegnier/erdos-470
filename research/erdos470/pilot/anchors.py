"""Search deficient cores with high gcd that force many additional primes."""
from bisect import bisect_right
from math import gcd
from sweep import cores, interval, primes_through

primes = primes_through(2_000_000)


def finish(m, s, f):
    r = s//(2*m-s)+1
    if r <= f[-1][0] or r % 2 == 0 or r > 10**12:
        return None
    for v in primes:
        if v*v > r:
            break
        if r%v == 0:
            return None
    m, s = m*r, s*(r+1)
    g = gcd(2*m,s)
    factors = f + [(r,1)]
    d = 2*m-s
    excesses = [s//((p**(e+1)-1)//(p-1)) - p*d for p,e in factors]
    if min(excesses) <= 0:
        return None
    seed = interval(factors)
    if seed is None:
        return None
    low, width, gap, _ = seed
    if low > min(g, min(excesses)) or max(excesses) > s-m-low or 2*(s-m) < m+low:
        return None
    return (g*width//(2*m*gap),m,s,factors,low,width,gap,g)


def search():
    frontier = sorted(((gcd(2*m,s),m,s,f) for m,s,f,_ in cores()),reverse=True)[:300]
    best = (0,)
    for stage in range(5):
        candidates = []
        for _,m,s,f in frontier:
            threshold = s//(2*m-s)
            first = bisect_right(primes,max(f[-1][0],threshold))
            last = bisect_right(primes,2*threshold)
            for p in primes[first:min(last, first+1500)]:
                n, sn = m*p, s*(p+1)
                score = gcd(2*n,sn)
                if sn//(2*n-sn) < primes[-1]:
                    candidates.append((score,n,sn,f+[(p,1)]))
                if score < best[0]//100:
                    continue
                hit = finish(n,sn,f+[(p,1)])
                if hit and hit>best:
                    best = hit
        frontier = sorted(candidates,reverse=True)[:100]
        print(stage,best,flush=True)


if __name__ == '__main__':
    search()
