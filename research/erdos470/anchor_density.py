"""Improve the smooth tail bound with certified fresh-prime exclusions at exact cores."""
from fractions import Fraction as F
from functools import lru_cache
from math import prod

from density_upper import primes_to
from smooth_density import enclose

P = 61
SMALL = primes_to(P)
PRIMES = primes_to(2000)
UNIT_WEIGHT = prod(F(p-1,p) for p in SMALL)
SCALE = 10**9


@lru_cache(None)
def moment_data(Q):
    end = max(2000,Q)
    mu = sum((F(1,p*p) for p in PRIMES if Q<p<=end),F(1,end))
    # Above 2000, the integral-test term alone also suffices at Q.
    return F(-((-mu.numerator*SCALE)//mu.denominator),SCALE)


def tail_score(m,s,Q):
    delta = F(2*m-s,2*m)
    mu = moment_data(Q)
    z = F(1)
    while delta>mu:
        z *= mu/delta
        delta -= F(1,Q+1)
    return z


def correction(bound):
    delta_units = 0
    rows = []
    def visit(i,m,ds):
        nonlocal delta_units
        s = sum(ds)
        d = 2*m-s
        if d<=0:
            return
        # A nondeficient mp can exclude p when the anchor represents its excess.
        if s//d>P:
            # Limit only the primes tested. The remaining tail is still admitted.
            stop = min(s//d,2000)
            bits = 1
            for v in ds:
                bits |= bits << v
            Q = stop
            weight = UNIT_WEIGHT/m
            survive = F(1)
            for p in PRIMES:
                if p<=P:
                    continue
                if p>stop:
                    break
                if not ((bits>>(s-d*p))&1):
                    Q=p-1
                    break
                survive *= F(p-1,p)
            before = tail_score(m,s,P)
            after = survive*tail_score(m,s,Q)
            gain = weight*max(F(0),before-after)
            saved = gain.numerator*SCALE//gain.denominator
            delta_units += saved
            if saved:
                rows.append((saved,m,Q))
        for j in range(i,len(SMALL)):
            p=SMALL[j]
            v=p
            full=list(ds)
            while m*v<=bound:
                full += [v*z for z in ds]
                visit(j+1,m*v,full)
                v*=p
    visit(1,1,[1])
    return delta_units,sorted(rows,reverse=True)


def next_cutoff(m,s,primes,least,weights):
    """Certify impossible next primes using one unscaled divisor layer."""
    bits = 1
    for v in weights:
        bits |= bits << v
    d = 2*m-s
    Q = min(s//d,2000)
    survive = F(1)
    for p in primes:
        if p<=least:
            continue
        if p>Q:
            break
        if not ((bits>>(s-d*p))&1):
            Q=p-1
            break
        survive *= F(p-1,p)
    return max(Q,least),survive


def second_layer(m):
    ds = [d for d in range(1,m+1) if m%d==0]
    s = sum(ds)
    start,survive = next_cutoff(m,s,PRIMES,P,ds)
    original = survive*tail_score(m,s,start)
    best,best_p = original,start
    head_units = 0
    for p in PRIMES:
        if p<=start:
            continue
        # No smaller tail prime, followed by exact valuation one at p.
        y = m*p
        sy = s*(p+1)
        dy = 2*y-sy
        if dy<=0:
            # Conservatively admit any nondeficient one-prime core here.
            bound = F(1)
        else:
            Q,avoid = next_cutoff(y,sy,PRIMES,p,ds+[d*p for d in ds])
            bound = avoid*tail_score(y,sy,Q)
        # Charge every exponent >=2. The disjoint head terms are rounded up.
        charge = survive*(F(1,p*p)+F(p-1,p*p)*bound)
        head_units += -((-charge.numerator*SCALE)//charge.denominator)
        survive *= F(p-1,p)
        after = F(head_units,SCALE)+survive*tail_score(m,s,p)
        if after<best:
            best,best_p = after,p
    gain = UNIT_WEIGHT/m*(original-best)
    return gain.numerator*SCALE//gain.denominator,best_p


if __name__=='__main__':
    from argparse import ArgumentParser
    p=ArgumentParser(description=__doc__)
    p.add_argument("core_bound",type=int)
    p.add_argument("splits",type=int)
    p.add_argument("--second-layer",action="store_true",help="refine the first allowed prime for 315 and 1155")
    args=p.parse_args()
    lower,upper=enclose(P,args.splits)
    saved,rows=correction(args.core_bound)
    if args.second_layer:
        for m in (315,1155):
            if m>args.core_bound:
                continue
            gain,cutoff=second_layer(m)
            print("second-layer improvement in billionths",m,gain,"first prime split through",cutoff)
            saved += gain
    assert 0<=saved<=upper
    print("positive core corrections",len(rows),"top (saved billionths, core, cutoff)",rows[:5])
    print("total saved billionths",saved,"odd weird upper density <=",F(upper-saved,SCALE))
