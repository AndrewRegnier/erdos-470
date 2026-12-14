"""Interval certificates for exponent boxes using digits of open prime powers."""
from itertools import product
from math import gcd,prod
from smooth_odd import digit_seed,divisors_below

def variable_digit_box(n,frozen,slots,lo,hi,exclude_low=None):
    fs=sorted(tuple(frozen)+tuple((p,a) for p,a,_ in slots))
    if not fs:return False
    opened={p for p,_,_ in slots}
    sf=prod((p**(a+1)-1)//(p-1) for p,a in frozen)
    stride=gcd(2*n,sf)
    fringe_results={}
    for width in (1,2):
        for size in range(min(len(fs),7),2,-1):
            seed=tuple((p,min(a,width)) for p,a in fs[:size])
            cert=digit_seed(seed)
            if cert is None:continue
            L,G,W=cert
            missing=()
            if stride<L:
                small=divisors_below(fs,L,4096)
                if small is None:continue
                bits=1
                for d in small:bits|=bits<<d
                missing=tuple(e for e in range(stride,L,stride) if not (bits>>e)&1
                              and (sf%4 or e%4==2))
                if missing and exclude_low is None:continue
            lengths={p:a+1 for p,a in seed}
            S0=W+2*L-1
            # Once the exponent class modulo the digit length is fixed,
            # the ratio of captured divisor weight to p^a increases with a.
            alternatives=[range(a,a+lengths.get(p,1)) if p in opened else (a,) for p,a in fs]
            works=True
            for ex in product(*alternatives):
                T=S0; powers=[]; steps=[]
                for (p,_),a in zip(fs,ex):
                    b=lengths.get(p,1)
                    powers.append(p**a)
                    count=(a+1)//b
                    if count>1 or p in opened:
                        steps.append((p**b,count))
                for radix,count in sorted(steps):
                    if radix*G>T-2*L+1:break
                    T*=(radix**count-1)//(radix-1)
                else:
                    P=max(lo,*powers);m=prod(powers)
                    if hi*G<=T-2*L+1 and (T*P-2*m)*lo>=L*P:
                        continue
                works=False
                break
            if works:
                if not missing:return True
                if missing not in fringe_results:
                    fringe_results[missing]=exclude_low(frozen,slots,lo,hi,missing)
                if fringe_results[missing]:return True
    return False
