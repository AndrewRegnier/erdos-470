from math import prod
from bisect import bisect_right
import importlib.util
from pathlib import Path
path=Path(__file__).resolve().parents[2] / 'CertificateSearch.py'
spec=importlib.util.spec_from_file_location('cs',path)
cs=importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)

def compress(ds, target):
    if target < 0:
        return None
    a,b,bits,_=cs.interval_data(tuple(ds))
    if target <= 1024 and (bits[-1] >> target) & 1:
        return cs.interval_subset(tuple(ds[:len(bits)-1]),target)
    if b < a or target < a:
        return None
    hi=sum(ds[:len(bits)-1])-a
    pool=ds[len(bits)-1:]
    growth=[]
    while hi < target:
        i=bisect_right(pool, hi-a+1)-1
        if i < 0:
            return None
        d=pool.pop(i)
        growth.append(d)
        hi+=d
    selected=[]
    for d in reversed(growth):
        hi-=d
        if target>hi:
            selected.append(d)
            target-=d
    return (*selected,*cs.interval_subset(tuple(ds[:len(bits)-1]),target))

def candidates(coords):
    base = tuple((p,p**e,(p**(e+1)-1)//(p-1),False) for p,e in coords)
    n,s = prod(z[1] for z in base),prod(z[2] for z in base)
    excess = s-2*n
    for j,(p,_,_,_) in enumerate(base):
        rest = base[:j]+base[j+1:]
        ds=cs.divisors(rest)
        total=sum(ds)
        for h in (0,1,*(q for q,*_ in rest)):
            extra=(h*p,) if h else ()
            target=excess-h*p
            d=compress(ds,target)
            if d is not None:
                yield (*d,*extra),False,j,h
            d=compress(ds,total-target)
            if d is not None:
                yield (*d,*extra),True,j,h

if __name__=='__main__':
    for coords in [[(3,9),(5,5),(17,4),(499,2),(503,2)],[(3,15),(5,9),(17,6),(269,3),(5273,2)]]:
        print(coords)
        options=sorted((len(ds),comp,j,h) for ds,comp,j,h in candidates(coords))
        print(options[:10])
