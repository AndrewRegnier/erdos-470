"""Bound the small-prime index of even weird numbers. Run as python3 even234.py 605."""
from math import isqrt
from bisect import bisect_right
from sys import argv
import resource
from time import process_time

resource.setrlimit(resource.RLIMIT_AS, (160*1024**2,)*2)
resource.setrlimit(resource.RLIMIT_CPU, (14, 15))
limit = int(argv[1])
end = 440000
flags = bytearray([1])*end
for p in range(2, isqrt(end-1)+1):
    if flags[p]:
        flags[p*p:end:p] = bytes((end-1-p*p)//p+1)
primes = [p for p in range(3, end, 2) if flags[p]]
unit = 10**18
tail = [unit]*(len(primes)+1)
for i in range(len(primes)-1, -1, -1):
    p = primes[i]
    tail[i] = -(-tail[i+1]*p//(p-1))

def window(ds):
    # proper digits only, suffix test for preserving a central interval
    mass = sum(ds)
    need = mass
    good = []
    for w in reversed(ds):
        good.append(need)
        mass -= w
        need = min(need, mass+1-w)
    bits = 1
    for w, span in zip(ds, reversed(good)):
        mass += w
        if mass > 150000:
            return None
        bits |= bits << w
        if span >= 2:
            loss = max(1, ((~bits)&((1<<(mass//2+1))-1)).bit_length())
            if 2*loss <= span and 4*loss <= mass:
                return loss
    return None

def search(i, m, s, num, den, digits, loss, path):
    global nodes, paid
    nodes += 1
    if nodes > 500000:
        raise RuntimeError('node cap')
    r = s-m
    if loss is not None and m >= loss:
        if r-m >= loss:
            paid += 1
            return
    if 100*num >= limit*den:
        raise RuntimeError(path)
    while i < len(primes) and 100*num*tail[i] >= limit*den*unit:
        p = primes[i]
        i += 1
        if loss is not None and p*loss <= r-2*loss+1 and p*r >= m:
            new, ds = loss, None
        else:
            if len(path) >= 13:
                raise RuntimeError(path)
            if digits is None:
                digits = powers.copy()
                for q in path:
                    digits += [x*q for x in digits]
            ds = sorted(digits+[x*p for x in digits])
            new = window(ds[:-1])
        search(i, m*p, s*(p+1), num*p, den*(p-1), ds, new, path+[p])

for a in range(1, 20):
    first = bisect_right(primes, 2**(a+1)-1)
    if 200*tail[first] < limit*unit:
        print('saturation closes all a >=', a, 'suffix upper', tail[first])
        break
    powers = [2**j for j in range(a+1)]
    nodes = paid = 0
    search(first, 2**a, sum(powers), sum(powers), 2**a, powers, None, [])
    print('a', a, 'nodes', nodes, 'paid', paid, flush=True)
else:
    raise RuntimeError('unclosed powers')
print('certified', limit, '/100 CPU seconds', process_time())
