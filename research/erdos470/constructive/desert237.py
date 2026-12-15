"""Exact squarefree first crossings with a consecutive tail."""
from math import isqrt
from fractions import Fraction
import resource
resource.setrlimit(resource.RLIMIT_AS, (128*1024**2,)*2)
resource.setrlimit(resource.RLIMIT_CPU, (8,9))
limit = 60000
flags = bytearray([1])*(limit+1)
for d in range(2,isqrt(limit)+1):
    if flags[d]:
        flags[d*d::d] = bytes((limit-d*d)//d+1)
primes = [d for d in range(3,limit+1,2) if flags[d]]
counts = [0]*4
best = [None,None]
for i,s in enumerate(primes):
    if s>211: break
    # Tail products are shared by first crossings for different P.
    pending = primes[:i]
    a = b = 1
    for t in primes[i:]:
        if not pending: break
        a *= t
        b *= t+1
        while pending and (pending[0]+1)*b>2*pending[0]*a:
            p = pending.pop(0)
            e = (p+1)*b-2*p*a
            counts[0] += 1
            counts[1] += e<s
            counts[2] += e<t
            counts[3] += e<s and e not in (1,p,p+1)
            for k,div in enumerate((s,t)):
                if best[k] is None or e*best[k][1]<best[k][0]*div:
                    best[k]=(e,div,p,s,t)
    if pending: raise RuntimeError((s,pending))
print('last s=211, total / E<s / E<Q / E<s missing:',*counts)
for name,(e,d,p,s,t) in zip(('s','Q'),best):
    print('minimum E/'+name, Fraction(e,d),'at P,s,Q,E',p,s,t,e)
