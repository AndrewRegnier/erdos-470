"""Check odd smooth numbers by partitioning exponent vectors into boxes."""
import argparse
from bisect import bisect_right
from math import prod, gcd, isqrt
from functools import lru_cache

from omega_eight import certificate
from collections import Counter


def divisors_below(factors, limit, max_count):
    ds = [1]
    for p, a in factors:
        old = ds.copy()
        power = 1
        for _ in range(a):
            power *= p
            if power > limit:
                break
            for d in old:
                if d*power <= limit:
                    if len(ds) >= max_count:
                        return None
                    ds.append(d*power)
    ds.sort()
    return ds


def represented(weights, excess, budget=3000):
    if not excess:
        return True
    cap = min(excess, 2048)
    bits = 1
    mask = (1 << (cap+1)) - 1
    for v in weights:
        if v > cap:
            break
        bits = (bits | (bits << v)) & mask
    cutoff = bisect_right(weights, cap)
    # Disjoint large weights get tried in descending order, leaving the
    # complete small bitset available at every terminal state.
    stack = [(len(weights), excess)]
    while stack and budget:
        end, x = stack.pop()
        budget -= 1
        if x <= cap:
            if (bits >> x) & 1:
                return True
            continue
        end = bisect_right(weights, x, cutoff, end)
        if end <= cutoff:
            # The small weights may sum above cap.
            continue
        v = weights[end-1]
        stack.extend(((end-1,x),(end-1,x-v)))
    return False


def represented_by_products(fs, target, n):
    if target == 0:
        return True
    if target >= n:
        return False
    # Two lists describe divisors as unique products. They avoid storing
    # the full divisor set when several prime exponents are large.
    sides = [[], []]
    sizes = [1, 1]
    for prime, exponent in sorted(fs, key=lambda pe: -pe[1]):
        i = int(sizes[0] > sizes[1])
        sides[i].append((prime, exponent))
        sizes[i] *= exponent + 1
    left, right = [divisors_below(side, target, 5000) for side in sides]
    if left is None or right is None:
        return False
    if len(left)>len(right):
        left,right=right,left
    cap=min(target,4096)
    small=divisors_below(fs,cap,cap)
    bits=1
    mask=(1<<(cap+1))-1
    for d in small:
        bits=(bits|(bits<<d))&mask
    stack=[(target,target)]
    for _ in range(120):
        if not stack:
            break
        remainder,limit=stack.pop()
        if remainder<=cap:
            if (bits>>remainder)&1:
                return True
            continue
        best=0
        for d in left:
            if d>limit:break
            j=bisect_right(right,limit//d)-1
            if j>=0:best=max(best,d*right[j])
        if best<=cap:continue
        stack.append((remainder,best-1))
        stack.append((remainder-best,min(remainder-best,best-1)))
    return False


@lru_cache(maxsize=1024)
def interval_start(fs):
    anchor=prod(p**a for p,a in fs)
    ds=divisors_below(fs,anchor,3000)
    if ds is None:
        return None
    cert=certificate(ds,4096)
    if cert is None:
        return None
    L,G,_=cert
    return L,G,sum(ds)-2*L+1


def interval_represents(fs, n, s, e):
    if not 0<e<n:
        return False
    ordered=sorted(fs)
    for i in range(2,min(6,len(ordered))+1):
        initial=interval_start(tuple(ordered[:i]))
        if initial is None:
            continue
        L,G,W=initial
        if (i==len(ordered) or ordered[-1][0]*G<=W) and L<=e<=s-L:
            return True
    return False


@lru_cache(maxsize=2048)
def digit_seed(fs):
    anchor=prod(p**a for p,a in fs)
    weights=divisors_below(fs,anchor,3000)
    if weights is None:return None
    S=0;G=0;bits=1;best=None
    for i,d in enumerate(weights):
        if S+d>8192:break
        G=max(G,d-S);S+=d;bits|=bits<<d
        L=((~bits)&((1<<(S//2+1))-1)).bit_length()
        if 2*L>S:continue
        total=S
        for v in weights[i+1:]:
            if v>total-2*L+1:break
            total+=v
        if best is None or (total-2*L+1)*best[1]>best[2]*G:
            best=L,G,total-2*L+1
    return best


def digit_interval_represents(fs,n,e):
    if not 0<e<n:
        return False
    ordered=sorted(fs)
    for width in (1,2):
        for k in range(min(len(fs),8),3,-1):
            anchor=tuple((p,min(a,width)) for p,a in ordered[:k])
            seed=digit_seed(anchor)
            if seed is None:
                continue
            L,G,W=seed
            if e<L:
                continue
            S=W+2*L-1
            steps=[]
            for i,(p,a) in enumerate(ordered):
                length=anchor[i][1]+1 if i<k else 1
                count=(a+1)//length
                if count>=2:
                    steps.append((p**length,count))
            for base,count in sorted(steps):
                if base*G>S-2*L+1:
                    break
                S*=(base**count-1)//(base-1)
            if e<=S-L:
                return True
    return False


def covers_primitive_box(n,F,slots,P):
    # Only frozen prime powers enter the anchor, leaving a coprime
    # multiplier even when a free exponent grows.
    if len(F)<4:
        return False
    anchor=tuple(sorted(F))
    A=prod(p**a for p,a in anchor)
    S=prod((p**(a+1)-1)//(p-1) for p,a in anchor)
    stride=gcd(2*n,S)
    if stride<3:
        return False
    # Test several small rectangles of frozen divisors.
    for k in (6,5,4):
        sample=anchor[:k]
        if len(sample)!=k:continue
        digits=tuple((p,min(a,1)) for p,a in sample)
        seed=digit_seed(digits)
        if seed is None:continue
        L,G,W=seed
        T=W+2*L-1
        if stride<L:
            low=divisors_below(anchor,L,2048)
            if low is None:continue
            bits=1
            for d in low:bits|=bits<<d
            if any(not ((bits>>e)&1) for e in range(stride,L,stride)):continue
        blocks=[]
        for i,(p,a) in enumerate(anchor):
            length=2 if i<k else 1
            count=(a+1)//length
            if count>1:blocks.append((p**length,count))
        for base,count in sorted(blocks):
            if base*G>T-2*L+1:break
            T*=(base**count-1)//(base-1)
        if P*G>T-2*L+1:continue
        # For a fresh prime p and exponent a, the total is multiplied by
        # sigma(p^a), which is at least p^a. Thus final total >= n_final*T/A.
        largest=max([p**a for p,a in F]+[w for p,a,w in slots])
        if (T*largest-2*A)*n>=L*A*largest:
            return True
    return False


def check(P):
    primes = [p for p in range(3,P+1,2) if all(p%d for d in range(2,isqrt(p)+1))]
    marks = Counter()
    largest = 0
    def visit(n,s,U,V,F,slots):
        nonlocal largest
        marks['boxes'] += 1
        if U <= 2*V:
            return
        if covers_primitive_box(n,F,slots,P):
            marks['primitive box exclusions']+=1
            return
        if s >= 2*n:
            fs = F+tuple((p,a) for p,a,w in slots if a)
            assert prod(p**a for p,a in fs)==n
            assert prod((p**(a+1)-1)//(p-1) for p,a in fs)==s
            e=s-2*n
            largest=max(n,largest)
            if interval_represents(fs,n,s,e) or digit_interval_represents(fs,n,e):
                marks['interval endpoints']+=1
                return
            # A divisor and its proper-divisor certificate scale to every multiple.
            for prime in [1]+[p for p,a in fs]:
                if prime==1:
                    m,sm,ff=n,s,fs
                else:
                    ff=tuple((p,a-int(p==prime)) for p,a in fs)
                    m=n//prime
                    sm=prod((p**(a+1)-1)//(p-1) for p,a in ff)
                if sm<2*m:
                    continue
                target=sm-2*m
                ds=divisors_below(ff,min(target,m-1),40000)
                if (ds is not None and represented(ds,target)) or represented_by_products(ff,target,m):
                    marks['certified endpoints'] += 1
                    return
            marks['open'] += 1
            if marks['open']<=12:print('unresolved endpoint',n,e,fs,flush=True)
            return
        i=min(range(len(slots)),key=lambda i:slots[i][0]*slots[i][2])
        p,a,w=slots[i];t=w*p
        # Free exponents have saturated index p/(p-1). Fixing exponent
        # a multiplies this upper bound by 1-1/p^(a+1).
        N,D=U*(t-1),V*t
        if N>2*D:
            g=gcd(N,D)
            visit(n,s,N//g,D//g,F+(((p,a),) if a else ()),slots[:i]+slots[i+1:])
        old=(t-1)//(p-1)
        visit(n*p,s//old*(p*old+1),U,V,F,slots[:i]+((p,a+1,t),)+slots[i+1:])
    visit(1,1,prod(primes),prod(p-1 for p in primes),(),tuple((p,0,1) for p in primes))
    print('finished',P,dict(marks),'largest endpoint',largest,flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bound',type=int)
    check(parser.parse_args().bound)
