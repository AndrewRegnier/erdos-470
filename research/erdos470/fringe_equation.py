"""Decide small excesses in a smooth exponent box with one fresh prime."""
from collections import Counter
from math import prod
from factor_design import prime


class FringeBudgetExceeded(Exception):
    """This sufficient test left an exponent box unresolved."""


def check(frozen, slots, lo, hi, targets, max_nodes=None):
    """Return an arithmetic hit or None, with counts; final prime exponent is free."""
    assert 3<=lo<=hi and targets and min(targets)>0
    assert all(p<lo for p,_ in frozen) and all(p<lo for p,_,_ in slots)
    assert len({p for p,_ in frozen}|{p for p,_,_ in slots})==len(frozen)+len(slots)
    H=max(targets)
    stats=Counter()
    def sigma(p,power):
        return (p*power-1)//(p-1)
    m=prod(p**a for p,a in frozen)*prod(w for _,_,w in slots)
    S=prod(sigma(p,p**a) for p,a in frozen)*prod(sigma(p,w) for p,_,w in slots)
    upper=prod(sigma(p,p**a) for p,a in frozen)*prod(p for p,_,_ in slots)
    den=prod(p**a for p,a in frozen)*prod(p-1 for p,_,_ in slots)
    def visit(n,s,u,v,free,lower,higher,final_known):
        stats['fixed' if final_known else 'interval']+=1
        if max_nodes is not None and stats['fixed']+stats['interval']>max_nodes:
            raise FringeBudgetExceeded
        deficiency=2*n-s
        if deficiency<=0:
            if final_known and -deficiency in targets:
                return n,-deficiency
            # Adding or raising any remaining prime multiplies the old excess
            # and adds the divisor sum of its coprime part.
            assert all(s//sigma(p,w)>H for p,w in free)
            if not final_known:assert s>H
            return None
        if final_known:
            if u<=2*v:return None
        else:
            delta=2*v-u
            if delta>0:
                higher=min(higher,(2*v-1)//delta)
                lower=max(lower, s//deficiency-(H*v+n*delta-1)//(n*delta))
            if higher<lower:return None
            if higher-lower<8 or not free:
                for q in range(lower|1,higher+1,2):
                    if prime(q):
                        hit=visit(n*q,s*(q+1),u*q,v*(q-1),free+((q,q),),q,q,True)
                        if hit:return hit
                return None
        j=min(range(len(free)),key=lambda i:free[i][0]*free[i][1])
        p,w=free[j]
        rest=free[:j]+free[j+1:]
        # Fix the exponent by correcting its saturated factor; otherwise raise it.
        hit=visit(n,s,u*(p*w-1),v*(p*w),rest,lower,higher,final_known)
        if hit:return hit
        return visit(n*p,p*s+s//sigma(p,w),u,v,rest+((p,p*w),),lower,higher,final_known)
    hit=visit(m,S,upper,den,tuple((p,w) for p,_,w in slots),lo,hi,False)
    return hit,stats


def excludes_small_excesses(frozen, slots, lo, hi, targets):
    """Budget exhaustion and arithmetic hits leave the original box open."""
    def sigma(p, power):
        return (p*power-1)//(p-1)
    base_sum = prod(sigma(p,p**a) for p,a in frozen)*prod(sigma(p,w) for p,_,w in slots)
    if base_sum <= max(targets) or any(base_sum//sigma(p,w)<=max(targets) for p,_,w in slots):
        return False
    try:
        hit,_ = check(frozen,slots,lo,hi,targets,max_nodes=6000)
    except FringeBudgetExceeded:
        return False
    return hit is None


def verify_large_box():
    from itertools import product
    from smooth_odd import digit_seed, divisors_below
    frozen=((3,5),(29,2),(19,3),(11,4))
    slots=((23,3,23**3),(31,3,31**3),(37,3,37**3))
    fs=sorted(frozen+tuple((p,a) for p,a,_ in slots))
    lo,hi=578,2767400
    seed=tuple((p,1) for p in (3,11,19,23,29,31))
    L,G,width=digit_seed(seed)
    assert (L,G,width)==(40,7,9153842)
    seed_total=width+2*L-1
    opens={p for p,_,_ in slots}
    radix_lengths={p:2 for p,_ in seed}
    choices=[range(a,a+radix_lengths.get(p,1)) if p in opens else (a,) for p,a in fs]
    corners=0
    for ex in product(*choices):
        total=seed_total
        powers=[]
        steps=[]
        for (p,_),a in zip(fs,ex):
            b=radix_lengths.get(p,1)
            powers.append(p**a)
            copies=(a+1)//b
            if copies>1 or p in opens:
                steps.append((p**b,copies))
        for radix,copies in sorted(steps):
            assert radix*G<=total-2*L+1
            total*=(radix**copies-1)//(radix-1)
        assert hi*G<=total-2*L+1
        P=max(lo,*powers)
        assert (total*P-2*prod(powers))*lo>=L*P
        corners+=1
    bits=1
    for d in divisors_below(fs,L,4096):
        bits|=bits<<d
    assert ((3**6-1)//2)%4==0  # the frozen 3^5 forces 4 | sigma(n)
    targets={e for e in range(2,L,4) if not (bits>>e)&1}
    assert targets=={2,6,18}
    hit,stats=check(frozen,slots,lo,hi,targets)
    assert hit is None
    print('digit corners',corners,'small excesses',sorted(targets),'zero hits',dict(stats))


if __name__=='__main__':verify_large_box()
