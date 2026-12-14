"""Cover an exponent box while its two largest prime values are both unknown."""
from itertools import product
from math import gcd, prod
from smooth_odd import digit_seed,divisors_below


def covers_pair(lo,factors):
    # First prime >= lo, last prime >= first. The smooth index is at most u/v.
    u=prod(q if op else s for q,s,w,op in factors)
    v=prod(q-1 if op else w for q,s,w,op in factors)
    delta=2*v-u
    if lo*delta<=2*v:
        return False
    # 1-(1-1/p)(1-1/q) <= 2/p; the first prime fits below 4v/delta.
    hi1=(4*v-1)//delta
    if hi1<lo:return True
    # Even after saturating the first prime at lo the prefix is deficient.
    den=2*v*(lo-1)
    hi2=(den-1)//(den-u*lo)
    n=prod(w for _,_,w,_ in factors)
    frozen=prod(s for _,s,_,op in factors if not op)
    stride=gcd(2*n,frozen)
    fs=[]
    for q,s,w,op in sorted(factors):
        a=0
        while w>1:
            w//=q
            a+=1
        fs.append((q,a,op))
    for width in (1,2):
        for size in range(min(len(fs),7),2,-1):
            seed=tuple((p,min(a,width)) for p,a,_ in fs[:size])
            cert=digit_seed(seed)
            if cert is None:continue
            L,G,W=cert
            if stride<L:
                ds=divisors_below([(p,a) for p,a,_ in fs],L,4096)
                if ds is None:continue
                bits=1
                for d in ds:bits|=bits<<d
                if any(not (bits>>e)&1 and (frozen%4 or e%4==2)
                       for e in range(stride,L,stride)):continue
            lengths={p:a+1 for p,a in seed}
            options=[range(a,a+lengths.get(p,1)) if op else (a,) for p,a,op in fs]
            for ex in product(*options):
                total=W+2*L-1
                powers=[]
                steps=[]
                for (p,_,op),a in zip(fs,ex):
                    b=lengths.get(p,1)
                    powers.append(p**a)
                    count=(a+1)//b
                    if count>1 or op:steps.append((p**b,count))
                for radix,count in sorted(steps):
                    if radix*G>total-2*L+1:break
                    total*=(radix**count-1)//(radix-1)
                else:
                    if hi1*G<=total-2*L+1 and hi2*G<=total*(1+lo)-2*L+1:
                        P=max(lo,*powers)
                        if (total*P-2*prod(powers))*lo**2>=L*P:
                            continue
                break
            else:
                return True
    return False
