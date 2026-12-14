"""Integer roots of the first inverse-power coefficient at a fixed excess shift."""
from flint import fmpz_poly as Poly
from math import comb
from itertools import combinations, product
from collections import Counter

S=Poly([0,1])
def series(c,a):
    return [Poly([1])]+[sum(((-1)**(r-j)*comb(r-1,j-1)*(S+c)**(r-j)
                              for j in range(1,min(a,r)+1)),Poly()) for r in range(1,6)]

def convolution(p,q):
    return [sum((p[i]*q[r-i] for i in range(r+1)),Poly()) for r in range(6)]

def roots(poly):
    if not poly:
        return None
    out=set()
    for factor,_ in poly.factor()[1]:
        if factor.degree()==1 and (-int(factor[0]))%int(factor[1])==0:
            out.add((-int(factor[0]))//int(factor[1]))
    return out

def run():
    stats=Counter();exceptions=[]
    for offsets in combinations((-14,-2,2,4,8,20),3):
        for exps in product(range(1,6),repeat=3):
            y=[Poly([1]),Poly([-3])]+[Poly() for _ in range(4)]
            for c,a in zip(offsets,exps):
                y=convolution(y,series(c,a))
            assert y[0]==1 and not y[1]
            d,e,f,g=[-v for v in y[2:]]
            assert d.degree()==1 and d[1]==3
            num=-e**3+2*d*e*f-d*d*g
            tests=[num]
            if exps==(1,1,1):tests.append(num-d**3)
            for poly in tests:
                rr=roots(poly);stats['polynomials']+=1
                if rr is None:exceptions.append((offsets,exps,'identically zero'));continue
                for r in sorted(rr):
                    if r>=48 and r%12==0:
                        exceptions.append((offsets,exps,r))
    print(stats,'exceptions',len(exceptions),exceptions[:10],flush=True)
    return exceptions

def cutoff(shift):
    """Power-of-two threshold proving absence of this shift for larger prefixes."""
    from flint import fmpq_poly as Q
    from math import gcd
    if shift<48 or shift%12:
        raise ValueError('expected a multiple of twelve at least 48')
    x=Q([0,1])
    t=x+Q([shift//2])
    bound=max(1<<17,1<<(shift+121).bit_length())
    def require_positive(f):
        nonlocal bound
        assert f.leading_coefficient()>0
        while True:
            g=f(x+bound)
            if g[0]>0 and all(v>=0 for v in g):break
            bound*=2
    # Four near primes of offsets <= shift+20 already give excess > target.
    maxp=x+shift+20
    excess_index=(2*x-6)*(maxp+1)**4-2*x*maxp**4
    require_positive((x-40)**4*excess_index-2*t*maxp**4)
    buckets=0
    for offsets in combinations([shift+c for c in (-14,-2,2,4,8,20) if gcd(shift+c,105)==1],3):
        for ex in product(range(1,6),repeat=3):
            na,ba,nu,bu=x-3,x,x-3,x
            for k,a in zip(offsets,ex):
                p=x+k
                g=sum((p**j for j in range(a+1)),Q())
                na*=g;ba*=p**a
                if a==5:nu*=p;bu*=p-1
                else:nu*=g;bu*=p**a
            da,du=ba-na,bu-nu
            require_positive(da);require_positive(du);require_positive(na-t)
            P,_=divmod(na,da)
            h=P.denom()
            # Each pair of rational endpoints bounds a candidate integer.
            # Four-tuples are numerator, denominator for lower and upper.
            ranges=[]
            if ex==(1,1,1):
                ranges.append((na-t,da,na-t,da))
            else:
                ranges.append((na*ba*du-t*bu*da,da*ba*du,nu,du))
            den=da*du*na**2*ba
            num=na**3*du*ba - nu*da**3*ba - t*bu*da**2*na
            ranges.append((num,den,nu,du))
            for l,v,u,w in ranges:
                lo=h*(l-P*v)
                hi=h*(u-P*w)
                if lo.leading_coefficient()>0:
                    require_positive(lo);require_positive(w-hi)
                else:
                    require_positive(-hi);require_positive(v+lo)
            buckets+=1
    print('shift',shift,'all prefixes at least',bound,'excluded','boxes',buckets)
    return bound

if __name__=="__main__":
    from argparse import ArgumentParser
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("shifts", nargs="*", type=int)
    args=parser.parse_args()
    assert not run()
    for shift in args.shifts:
        cutoff(shift)
