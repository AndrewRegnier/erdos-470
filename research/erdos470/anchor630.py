"""Unrestricted prime-power tails at the first permanent gap above sigma(315)."""
from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from collections import Counter
import hashlib
import json
from pathlib import Path
from math import prod

from density_upper import primes_to


def search(first=None,checkpoint=None):
    low = [p for p in primes_to(800) if p>624][:6]
    u,v = prod(low),prod(p-1 for p in low)
    assert 104*u<105*v
    high = 105*v//(105*v-104*u)
    ps = [p for p in primes_to(high) if p>624]
    cnt=Counter()
    finished=set()
    source = Path(__file__)
    digest = hashlib.sha256(source.read_bytes()+source.with_name("density_upper.py").read_bytes()).hexdigest()
    if checkpoint is not None and checkpoint.exists():
        state=json.loads(checkpoint.read_text())
        if state["digest"]!=digest or state["first"]!=first:
            raise ValueError("checkpoint belongs to another source version or sector")
        cnt.update(state["counts"])
        finished.update(state["finished"])
    def save():
        if checkpoint is not None:
            data=dict(digest=digest,first=first,counts=cnt,finished=sorted(finished))
            checkpoint.parent.mkdir(parents=True,exist_ok=True)
            tmp=checkpoint.with_suffix(".tmp")
            tmp.write_text(json.dumps(data)+"\n")
            tmp.replace(checkpoint)
    def exponents(n,S,U,V,slots,cap):
        # S=104*sigma(n), U/V is the index upper bound normalized by 105/104.
        cnt['exponent boxes'] += 1
        if U<=V:
            return
        e = S-105*n
        if e>=0:
            if 105<=e<=cap:
                print('witness',315*n,6*e,flush=True)
                cnt['witnesses']+=1
            # Every further exponent increment has scaled excess p*e+104*sigma(n/p^a)>cap.
            assert cap<104*low[0]
            return
        if not slots:
            return
        i=min(range(len(slots)),key=lambda j:slots[j][1])
        p,t=slots[i]   # t=p^(a+1)
        rest=slots[:i]+slots[i+1:]
        exponents(n,S,U*(t-1),V*t,rest,cap)
        exponents(n*p,S*p+S//((t-1)//(p-1)),U,V,rest+((p,p*t),),cap)
    windows = {k:[(prod(ps[j:j+k]),prod(x-1 for x in ps[j:j+k]))
                  for j in range(len(ps)-k+1)] for k in range(2,8)}
    def visit(i,M,S,V,chosen,cap):
        k=7-len(chosen)
        if k==1:
            cnt['six-prime prefixes']+=1
            deficit=105*M-104*S
            assert deficit>0 and 105*V>104*M
            lo=max(i,bisect_left(ps,(104*S-cap+deficit-1)//deficit))
            hi=bisect_right(ps,105*V//(105*V-104*M))
            for q in ps[lo:hi]:
                slots=tuple((p,p*p) for p in chosen+(q,))
                cnt['seven-prime tuples']+=1
                exponents(M*q,104*S*(q+1),104*M*q,105*V*(q-1),slots,cap)
            return
        for j in range(i,len(ps)-k+1):
            p=ps[j]
            a,b=windows[k][j]
            if 104*M*a<=105*V*b:
                break
            if not chosen and (p in finished or (first is not None and p!=first)):
                continue
            visit(j+1,M*p,S*(p+1),V*(p-1),chosen+(p,),cap if chosen else (p-1)//6)
            if not chosen:
                finished.add(p)
                save()
    visit(0,1,1,1,(),0)
    print('complete', 'all first primes' if first is None else first,'largest prime <=',high,dict(cnt),'open branches 0')


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--first',type=int,help='restrict to this first fresh prime')
    parser.add_argument('--checkpoint',type=Path,help='persist completed first-prime sectors')
    args=parser.parse_args()
    search(args.first,args.checkpoint)
