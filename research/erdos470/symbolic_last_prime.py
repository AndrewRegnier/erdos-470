"""Exclude minimal odd weird numbers with one unrestricted prime above a smooth core."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd,isqrt,prod
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from proper_box import proper_box
from cofactor_box import cofactor_box

from density_upper import primes_to
from smooth_odd import covers_primitive_box, digit_interval_represents, interval_represents
from smooth_odd import divisors_below, represented, represented_by_products


def run(P,sectors=None,checkpoint=None,extended=False,variable_digits=False,required_prime=None,fringe=False):
    small=primes_to(P)[1:]
    stats=Counter()
    cache={}
    finished=set()
    src=Path(__file__).parent
    inputs = ["symbolic_last_prime.py", "proper_box.py", "smooth_odd.py", "omega_eight.py", "density_upper.py"]
    if extended:
        inputs.append("cofactor_box.py")
    exclude_low = None
    if fringe:
        if not variable_digits:
            raise ValueError("the fringe equation test requires variable digits")
        from fringe_equation import excludes_small_excesses
        exclude_low = excludes_small_excesses
        inputs.extend(["fringe_equation.py", "factor_design.py"])
    if variable_digits:
        inputs.append("variable_digit_box.py")
        from variable_digit_box import variable_digit_box
    digest = hashlib.sha256(b"".join((src/f).read_bytes() for f in inputs)).hexdigest()
    if checkpoint is not None and checkpoint.exists():
        state=json.loads(checkpoint.read_text())
        if (state["P"],state["sector"],state["digest"],state["required_prime"])!=(P,sectors,digest,required_prime):
            raise ValueError("checkpoint belongs to a different run")
        finished.update(state["finished"])
        stats.update(state["stats"])
    def save(mask):
        finished.add(mask)
        if checkpoint is not None:
            checkpoint.parent.mkdir(parents=True,exist_ok=True)
            tmp=checkpoint.with_suffix(".tmp")
            tmp.write_text(json.dumps(dict(P=P,sector=sectors,digest=digest,required_prime=required_prime,finished=sorted(finished),stats=stats))+"\n")
            tmp.replace(checkpoint)
    @lru_cache(4096)
    def covered(F, primes):
        return proper_box(F,tuple((p,1,p) for p in primes))
    @lru_cache(8192)
    def cofactor_covered(frozen, slots):
        return cofactor_box(frozen, slots)
    def prange(lo,hi):
        if hi<lo:
            return
        # Segments are allocated only for ranges still needing explicit primes.
        root=isqrt(hi)
        if root not in cache:
            sieve=bytearray(b'\1')*(root+1)
            for p in range(2,isqrt(root)+1):
                if sieve[p]:
                    sieve[p*p::p]=bytes((root-p*p)//p+1)
            cache[root]=[p for p in range(2,root+1) if sieve[p]]
        for a in range(lo,hi+1,65536):
            b=min(hi,a+65535)
            segment=bytearray(b'\1')*(b-a+1)
            for p in cache[root]:
                start=max(p*p,-(-a//p)*p)
                if start>b:continue
                segment[start-a::p]=bytes((b-start)//p+1)
            yield from (a+i for i,v in enumerate(segment) if v)
    def fixed(n,s,U,V,F,slots):
        if U<=2*V:return
        stats['fixed boxes']+=1
        if s>=2*n:
            if n<=10**21:return
            fs=F+tuple((p,a) for p,a,w in slots if a)
            if any(s//((p**(a+1)-1)//(p-1))*((p**a-1)//(p-1))>=2*(n//p) for p,a in fs):
                return
            e=s-2*n
            if e==0 or interval_represents(fs,n,s,e) or digit_interval_represents(fs,n,e):return
            ds=divisors_below(fs,min(e,n-1),40000)
            if (ds is not None and represented(ds,e)) or represented_by_products(fs,e,n):return
            stats['unresolved']+=1
            if stats['unresolved']<=5:print('open',fs,n,e,flush=True)
            return
        if not slots:return
        i=min(range(len(slots)),key=lambda i: slots[i][0]*slots[i][2])
        p,a,w=slots[i]
        rest=slots[:i]+slots[i+1:]
        t=p*w
        fixed(n,s,U*(t-1),V*t,F+((p,a),),rest)
        fixed(n*p,p*s+s//((t-1)//(p-1)),U,V,F,rest+((p,a+1,t),))
    def unknown(n,s,U,V,F,slots,lo):
        if s>=2*n or U*lo<=2*V*(lo-1):return
        if extended:
            # For q in this interval n*q is already nondeficient.
            # Every strict multiple is excluded by primitivity. Equality
            # is covered by Fang's bound on odd weird numbers.
            cut = min(s//(2*n-s), 10**21//n)
            if cut >= lo:
                stats['prime interval cuts'] += 1
                lo = cut+1
                if U*lo <= 2*V*(lo-1):
                    return
        stats['symbolic boxes']+=1
        if len(F)>=2 and covered(F,tuple(p for p,a,w in slots)):
            stats['unbounded prime exclusions']+=1
            return
        if extended and len(F)>=2 and cofactor_covered(F,slots):
            stats['cofactor coverage exclusions']+=1
            return
        if U<2*V:
            hi=(2*V-1)//(2*V-U)
            if covers_primitive_box(n,F,slots+((lo,1,lo),),hi):
                stats['symbolic interval exclusions']+=1
                return
            if variable_digits and hi-lo>=500 and variable_digit_box(n,F,slots,lo,hi,exclude_low):
                stats["variable digit exclusions"]+=1
                return
            # One can always enumerate a finite interval, even when all exponents are free.
            if hi-lo<500 or not slots or (len(F)>=3 and (not extended or hi-lo<25000)):
                for q in prange(lo,hi):
                    stats['explicit primes']+=1
                    fixed(n*q,s*(q+1),U*q,V*(q-1),F,slots+((q,1,q),))
                return
            # Eventually commit to an explicit interval even on a never-frozen ray.
            if min(w*p for p,a,w in slots)>10**5:
                for q in prange(lo,hi):
                    stats['explicit primes']+=1
                    fixed(n*q,s*(q+1),U*q,V*(q-1),F,slots+((q,1,q),))
                return
        if not slots:
            raise AssertionError('deficient fixed core must have index <2')
        i=min(range(len(slots)),key=lambda i: slots[i][0]*slots[i][2])
        p,a,w=slots[i]
        rest=slots[:i]+slots[i+1:]
        t=p*w
        unknown(n,s,U*(t-1),V*t,F+((p,a),),rest,lo)
        unknown(n*p,s*p+s//((t-1)//(p-1)),U,V,F,rest+((p,a+1,t),),lo)
    for mask in range(1,1<<len(small)):
        if mask in finished or (sectors is not None and mask!=sectors):continue
        primes=[p for i,p in enumerate(small) if (mask>>i)&1]
        # Previously verified six-distinct-prime exclusion, including Fang and Liddy.
        if len(primes)+1<=6 or (required_prime is not None and required_prime not in primes):continue
        n=prod(primes);s=prod(p+1 for p in primes)
        unknown(n,s,n,prod(p-1 for p in primes),(),tuple((p,1,p) for p in primes),max(62,P+1))
        save(mask)
    print('finished',P,'sector',sectors,dict(stats),'open',stats['unresolved'],flush=True)


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('core_prime_bound',type=int)
    p.add_argument('--mask',type=int)
    p.add_argument('--checkpoint',type=Path)
    p.add_argument('--cofactor', action='store_true', help='use the additional coprime-cofactor certificates')
    p.add_argument("--variable-digits",action="store_true")
    p.add_argument("--fringe",action="store_true",help="test remaining small excesses by exact prefix equations")
    p.add_argument("--require-prime",type=int,help="restrict to smooth supports containing this prime")
    args=p.parse_args()
    run(args.core_prime_bound,args.mask,args.checkpoint,args.cofactor,args.variable_digits,args.require_prime,args.fringe)
