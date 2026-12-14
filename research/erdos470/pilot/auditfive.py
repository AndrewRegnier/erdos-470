"""Integer-only support and geometric ratio proof of small-deficiency exclusions.
Flags are exponent strides 0 (fixed), 1 (arbitrary), 2 or 4 (congruence class).
"""
from math import gcd, isqrt, prod
from flint import fmpz
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path

@lru_cache(maxsize=200000)
def prime(p):
    if p>100000:return bool(fmpz(p).is_prime())
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

def solve(D,rank,initial,lower):
    """Find N with 2N-sigma(N)=D. For D<0 require all fresh powers even."""
    counts=Counter()
    hits=set()

    def visit(box,start):
        counts['boxes']+=1
        n=s=u=v=fixed=1
        openpowers=[]
        for j,(p,pw,stride) in enumerate(box):
            ss=(p*pw-1)//(p-1)
            n*=pw;s*=ss
            if stride:
                u*=p;v*=p-1
                openpowers.append((p*pw,j))
            else:
                u*=ss;v*=pw
                fixed*=ss
        r=rank-len(box)
        if r==0 and 2*n-s==D:
            hits.add(n)
        if fixed>1 and D%gcd(fixed,2*n):
            counts['gcd']+=1
            return
        if s>=2*n:
            counts['index']+=1
            return
        if not r and not openpowers:return
        # U/V upper bounds index before r further prime powers,
        # max(D,0)/(n*start^r) bounds the correction D/N.
        if u*n*start**(2*r)+max(D,0)*v*(start-1)**r < 2*v*n*(start*(start-1))**r:
            counts['upper']+=1
            return
        if u<2*v and r:
            # Multiply 2 <= U/V (1-1/q)^(-r) + max(D,0)/(n*q^r)
            # by (1-1/q)^r; lhs >= 2-2r/q.
            hi=(2*r*v*n+max(D,0)*v)//((2*v-u)*n)
            lo=max(start,s//(2*n-s)+1)
            if r>=2 or hi-lo<=48 or not openpowers:
                for q in range(lo|1,hi+1,2):
                    if prime(q):
                        counts['fresh']+=1
                        step=2 if (D<0 or D%2 or D%gcd(15,q+1)) else 1
                        visit(box+((q,q**step,step),),q+2)
                return
        if not openpowers:raise AssertionError(('unsplit',box,D,rank))
        _,j=min(openpowers)
        p,pw,stride=box[j]
        for state in ((p,pw,0),(p,pw*p**stride,stride)):
            visit(box[:j]+(state,)+box[j+1:],start)
    visit(initial,lower)
    return dict(rank=rank,deficiency=D,counts=dict(counts),hits=sorted(hits))

def deficits():
    ans=[]
    # A three-prime prefix with P>=71 is excluded by the preliminary
    # seven-prime abundance screen, but include all P>=11 in the check.
    for rank in range(3,6):
        for D in (6,12,18):
            row=solve(D,rank,((3,9,1),(5,125,2)),11)
            print(row,flush=True)
            ans.append(row)
    return ans
def excess():
    ans=[]
    for rank in range(3,8):
        row=solve(-36,rank,((3,9,0),(5,3125,4)),29)
        print(row,flush=True)
        ans.append(row)
    return ans
def evendeficits():
    ans=[]
    for rank,top in [(3,20),(4,15),(5,10),(6,5)]:
        for D in range(1,top+1):
            row=solve(D,rank,((3,9,2 if D%2 else 1),(5,25,2)),11)
            print(row,flush=True)
            ans.append(row)
    return ans
if __name__=='__main__':
    data={'odd_deficits':deficits(),'odd_excess':excess(),'even_deficits':evendeficits()}
    if any(row['hits'] for group in data.values() for row in group):raise ValueError('Unexpected solutions')
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2))
