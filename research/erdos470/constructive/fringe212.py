"""Exact search for actual small excesses. Run serially with assertions."""
from bisect import bisect_left, bisect_right
from math import prod, isqrt
assert __debug__


def primes(limit):
    ok = bytearray([1])*(limit+1)
    for d in range(2, isqrt(limit)+1):
        if ok[d]:
            ok[d*d::d] = bytes((limit-d*d)//d+1)
    return [p for p in range(2, limit+1) if ok[p]]


def test(m):
    S = sum(d for d in range(1,m+1) if m%d == 0)
    assert 2*m-S == 6
    # Every Run 209 radius satisfies B=3+aj+3(b-a) <= 3+Q*R.
    R = S-m
    ps = [p for p in primes(50000) if p>S]
    u = S*prod(ps[:6])
    v = 2*m*prod(p-1 for p in ps[:6])
    assert 0 < u < v and v < 50000*(v-u)
    print('m',m,'S',S,'k=7 Q at most',(v-1)//(v-u))

    def check(label, prefixes):
        count = candidates = nodes = 0
        best = None
        def visit(tail, floor, free, a, d, lo, hi):
            # a/d is the exact index divided by two of fixed prime powers.
            # lo = sigma(product of free powers at floor), hi = their product.
            nonlocal nodes, best
            nodes += 1
            E = a*lo-d*hi
            if E > 0:
                rec = (E//tail[-1],E,tail,floor)
                if best is None or rec < best:
                    best = rec
                # If this fails, print the concrete candidate before analysis.
                assert E > 3+R*tail[-1], rec
                return
            # Supremum uses geometric saturation of free powers.
            if not free or a*prod(tail[i] for i in free) <= d*prod(tail[i]-1 for i in free):
                return
            # Split on the largest remaining saturation error.
            i = min(free,key=lambda j:tail[j]**(floor[j]+1))
            p = tail[i]
            t = p**floor[i]
            s = (p*t-1)//(p-1)
            visit(tail,floor,free-{i},a*s,d*t,lo//s,hi//t)
            new = floor[:i]+(floor[i]+1,)+floor[i+1:]
            visit(tail,new,free,a,d,lo//s*(p*s+1),hi*p)

        for tail in prefixes:
            count += 1
            # Require saturation at q to exceed two, and the squarefree
            # excess s + q*(s-d) to be at most 3+Rq.
            s = S*prod(p+1 for p in tail)
            d = 2*m*prod(tail)
            a = S*prod(tail)
            b = 2*m*prod(p-1 for p in tail)
            if d+R <= s:
                continue
            low = max(tail[-1]+1,(s-4)//(d+R-s)+1)
            high = min(tail[0]**2-1,(b-1)//(b-a) if b>a else tail[0]**2-1)
            if low > high:
                continue
            assert high<=50000
            for q in ps[bisect_left(ps,low):bisect_right(ps,high)]:
                candidates += 1
                t = tail+(q,)
                visit(t,(1,)*len(t),set(range(len(t))),S,2*m,s//S*(q+1),d//(2*m)*q)
        print(label,'prefixes',count,'candidate supports',candidates,'nodes',nodes,'smallest floor(E/Q) visited',best)

    def generate(i,a,b,left,t):
        # If even repeating p fails saturation, all later choices fail.
        for j in range(i,len(ps)):
            p = ps[j]
            if a*p**left <= b*(p-1)**left:
                break
            if left == 2:
                yield t+(p,)
            else:
                yield from generate(j+1,a*p,b*(p-1),left-1,t+(p,))

    f = 0 if m==315 else 4
    check('k=7 first '+str(f)+' fixed',generate(f,S*prod(ps[:f]),2*m*prod(p-1 for p in ps[:f]),7-f,tuple(ps[:f])))


for seed in (315,1155):
    test(seed)
