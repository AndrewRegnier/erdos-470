"""Bound both odd numerator factors using affine prime families."""
from collections import Counter
from bisect import bisect_left
from functools import cache, lru_cache
from math import gcd, prod

@lru_cache(maxsize=300_000)
def possible_prime(n):
    # Reject with a genuine Miller–Rabin compositeness witness only.
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    last = n - 1
    power = (last & -last).bit_length() - 1
    odd = last >> power
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        target = pow(a, odd, n)
        if target == 1 or target == last:
            continue
        for _ in range(power - 1):
            target = target * target % n
            if target == last:
                break
        else:
            return False
    return True


def subsets(xs, cap=None):
    result = [(1, 0)]
    for j, x in enumerate(xs):
        result += [(d*x, used | (1 << j)) for d, used in result
                   if cap is None or 2*d*x-1 <= cap]
    return result


def remainder(xs, used):
    return tuple(x for j, x in enumerate(xs) if not used >> j & 1)


def first_true(lo, hi, test):
    # The predicate is monotone and may never become true.
    hi += 1
    while lo < hi:
        mid = (lo + hi) // 2
        if test(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def eval_p(p, t):
    return p[0] * t + p[1]


def compare_greater(lo, hi, p, q):
    a = p[0] - q[0]
    b = p[1] - q[1]
    if a > 0:
        lo = max(lo, (-b) // a + 1)
    elif a < 0:
        hi = min(hi, (b - 1) // (-a))
    elif b <= 0:
        hi = lo - 1
    return lo, hi


@lru_cache(maxsize=15_000)
def wheel(vs):
    period=1
    residues=[0]
    for p in (3,5,7,11):
        blocked={(-b*pow(a,-1,p))%p for a,b in ((2,1),)+vs if a%p}
        if len(blocked)==p:
            return 1,()
        residues=[start+r for start in range(0,period*p,period) for r in residues if (start+r)%p not in blocked]
        period*=p
    return period,tuple(residues)


def fits(vs,t):
    return possible_prime(2*t+1) and all(possible_prime(eval_p(z,t)) for z in vs)


stats = Counter()
explored_max = (0, None)
large_visits = Counter()


def symbolic(lo, hi, M, S, vs, roots, vr, previous, tip, starting):
    # The constant part has product M and divisor sum S. The affine primes
    # in vs account for the rest, and vr is their sole remaining root.
    global explored_max
    if lo > hi:
        return
    stats['symbolic entries'] += 1
    if len(vs) > 40:
        raise RuntimeError(('variable depth', lo, hi, M, S, vs, roots, vr, previous, tip, starting))
    @cache
    def ms(t):
        v = [eval_p(p, t) for p in vs]
        return M * prod(v), S * prod(p+1 for p in v)
    def D(t):
        m,s = ms(t)
        return 2*m-s
    # All variable primes rise with t, so the abundancy ratio decreases.
    if D(lo) <= 0:
        lo = first_true(lo, hi, lambda t: D(t) > 0)
    if lo > hi:
        return
    forms = ((2,1),)+vs
    for a,b in forms:
        divisor=gcd(a,b)
        if divisor>1 and eval_p((a,b),lo)>divisor:
            return
    attempts=0
    while lo<=hi and lo<6 and not fits(vs,lo):
        lo+=1
        attempts+=1
    if lo>hi:
        return
    if lo>=6:
        period, allowed = wheel(vs)
        if not allowed:
            return
        while lo<=hi:
            multiple,residue=divmod(lo,period)
            i=bisect_left(allowed,residue)
            lo=(multiple*period+allowed[i] if i<len(allowed) else (multiple+1)*period+allowed[0])
            if lo>hi or fits(vs,lo):
                break
            lo+=1
            attempts+=1
            if attempts==16:
                break
    stats['rejected left endpoints']+=attempts
    if lo > hi:
        return
    stats['symbolic deficient'] += 1
    m,s = ms(lo)
    D0 = 2*m-s
    raw = 12*(len(roots)+1)+28
    cap = raw*m//(3*D0)-1
    if cap <= eval_p(previous, lo):
        return
    if cap > stats['max second prime cap']:
        stats['max second prime cap'] = cap
        explored_max = (cap, (lo, hi, M, S, vs, roots, vr, previous, tip, starting))
    stats['max numerator bits'] = max(stats['max numerator bits'], ((2*hi+1)*(cap+1)).bit_length())
    if cap.bit_length() > 500:
        raise RuntimeError(('symbolic cap', explored_max, stats))
    if lo == hi:
        iterate_fixed(2*lo+1, m,s, roots+(eval_p(vr,lo),), eval_p(previous,lo), starting,tip, counted=True)
        return
    for d, used in subsets(roots, cap):
        surviving_roots = remainder(roots, used)
        even = 2*d
        while even-1 <= cap:
            p = even-1
            if p > eval_p(previous,lo) and possible_prime(p):
                q = (0,p)
                child_lo, child_hi = compare_greater(lo,hi,q,previous)
                if child_lo <= child_hi and (lambda ms: 3*(p+1)*(2*ms[0]-ms[1]) <= raw*ms[0])(ms(child_lo)):
                    # The raw bound decreases in t. Keep every t where this p could be next.
                    child_hi = first_true(child_lo, child_hi, lambda t: (lambda pair: 3*(p+1)*(2*pair[0]-pair[1]) > raw*pair[0])(ms(t))) - 1
                    symbolic(child_lo, child_hi, M*p, S*(p+1), vs, surviving_roots+(p,), vr, q, tip+1, starting)
            if even*eval_p(vr,lo)-1 <= cap:
                # The new prime consumes the affine root and replaces it.
                q = even*vr[0], even*vr[1]-1
                child_lo, child_hi = compare_greater(lo,hi,q,previous)
                if child_lo <= child_hi and (lambda ms: 3*(eval_p(q,child_lo)+1)*(2*ms[0]-ms[1]) <= raw*ms[0])(ms(child_lo)):
                    child_hi = first_true(child_lo, child_hi, lambda t: (lambda pair: 3*(eval_p(q,t)+1)*(2*pair[0]-pair[1]) > raw*pair[0])(ms(t))) - 1
                    symbolic(child_lo, child_hi, M, S, vs+(q,), surviving_roots, q, q, tip+1, starting)
            even *= 2


def iterate_fixed(h, m, s, roots, previous, starting, tip, counted=False):
    global explored_max
    if not counted:
        stats['fixed entries'] += 1
    D=2*m-s
    if D<=0:
        return
    R = 12*len(roots)+28
    cap=R*m//(3*D)-1
    if cap<=previous:
        return
    if cap > stats['max second prime cap']:
        stats['max second prime cap']=cap
        explored_max=(cap,(h,m,s,roots,previous,tip,starting))
    stats['max numerator bits']=max(stats['max numerator bits'],(h*(cap+1)).bit_length())
    if cap.bit_length() > 500:
        raise RuntimeError(('fixed cap',explored_max,stats))
    for d,used in subsets(roots,cap):
        # Skip irrelevant powers directly.
        even=2*d
        k=max(0, (previous+1).bit_length()-even.bit_length())
        even <<= k
        tail=remainder(roots,used)
        while even-1<=cap:
            p=even-1
            if p>previous and possible_prime(p):
                iterate_fixed(h,m*p,s*(p+1),tail+(p,),p,starting,tip+1)
            even*=2


def pure_seeds():
    result=[]
    pure=Counter()
    def go(fs,m,s):
        pure['prefixes']+=1
        D=2*m-s
        if D<=0:
            pure['nondeficient']+=1
            return
        k=m//gcd(m,s)
        roots=tuple(q for q in fs if k%q==0)
        previous=fs[-1] if fs else 2
        cap=m*(12*len(roots)+40)//(3*D)-1
        pure['largest cap']=max(pure['largest cap'],cap)
        if cap>previous:
            result.append((fs,m,s,roots,previous,cap))
        for d, used in subsets(roots,cap):
            even=2*d
            while even-1<=cap:
                p=even-1
                if p>previous and possible_prime(p):
                    go(fs+(p,),m*p,s*(p+1))
                even*=2
    go((),1,1)
    print('Pure seeds', pure, len(result), flush=True)
    return sorted(result,key=lambda seed: -seed[-1])


def seed_search(args):
    global stats,explored_max
    from time import monotonic
    start_time=monotonic()
    index,seed = args
    fs,m,s,roots,previous,cap=seed
    stats=Counter()
    explored_max=(0,None)
    for d,used in subsets(roots,cap):
        survival=remainder(roots,used)
        even=2*d
        while even-1<=cap:
            # The first carrier is even * (2u + 1) - 1.
            start=max(1,(previous+1-even)//(2*even)+1)
            stop=(cap+1-even)//(2*even)
            if start<=stop:
                q=(2*even,even-1)
                symbolic(start,stop,m,s,(q,),survival,q,q,0,fs)
            even*=2
    return index,fs,cap,dict(stats),explored_max,round(monotonic()-start_time,3)


if __name__ == '__main__':
    import argparse
    from multiprocessing import Pool
    args=argparse.ArgumentParser()
    args.add_argument('--jobs',type=int,default=1)
    args.add_argument('--offset',type=int,default=0)
    args.add_argument('--limit',type=int,default=None)
    opts=args.parse_args()
    seeds=pure_seeds()
    selected=list(enumerate(seeds))[opts.offset:opts.limit]
    completed = set()
    totals = Counter()
    bit_bound = 0
    largest_cap = 0
    with Pool(opts.jobs) as pool:
        for row in pool.imap_unordered(seed_search,selected):
            index, _, _, counts, _, _ = row
            if index in completed:
                raise RuntimeError(('duplicate seed', index))
            completed.add(index)
            totals.update({name: counts.get(name, 0)
                           for name in ('symbolic entries', 'fixed entries')})
            bit_bound = max(bit_bound, counts.get('max numerator bits', 0))
            largest_cap = max(largest_cap, counts.get('max second prime cap', 0))
            print(row,flush=True)
    if completed != {index for index, _ in selected}:
        raise RuntimeError('Incomplete seed search')
    print('Summary', dict(totals), 'seeds', len(completed),
          'second-carrier cap', largest_cap, 'numerator bits', bit_bound)
    if len(completed) == len(seeds):
        # A simultaneous two-factor transition is also below 2**40.
        if len(seeds) != 555 or max(40, bit_bound) != 113:
            raise RuntimeError('Unexpected full-search bound or seed count')
