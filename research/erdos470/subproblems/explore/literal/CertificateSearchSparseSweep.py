from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from pathlib import Path
import bz2,json,sys,zlib
from CertificateSearchBlock import unpack,factors,n_s,varint,coordinates,cs

@lru_cache(maxsize=4096)
def proper_divisors(f):
    return cs.divisors(f)[:-1]

def greedy(ds, low, high, seed_max, target):
    prev=0
    for _ in range(64):
        if high>=target:
            return
        i=bisect_right(ds,high+1-low)
        if not i or ds[i-1]<=max(seed_max,prev):
            return False
        prev=ds[i-1]
        high+=prev
    return False

def check(loc):
    stats=Counter()
    seen=set()
    actions=bytearray()
    for row in open(loc):
        key,wit,acts=json.loads(row)
        if not acts: continue
        first,r,layout=unpack(key)
        f=factors(layout)
        n,s=n_s(f)
        if (n,first) in seen:continue
        seen.add((n,first))
        for kind,*payload in acts:
            if kind=='i':
                end,(sm,growth,a,b,h,shift)=payload
                q=first
                target=s-shift-(2*n-s+h)*q
                first=end
                stats['intervals']+=1
                if greedy(proper_divisors(f),a,b,max(sm),target) is not False:
                    stats['greedy']+=1
                    actions.append(0)
                else:
                    stats['fallback']+=1
                    rr=sorted(coordinates(growth,layout))
                    stats['fallback_divisors']+=len(rr)
                    varint(actions,len(rr))
                    for k,j in zip(rr,[-1]+rr):
                        varint(actions,k-j)
            elif kind=='d':
                _,first=payload
            elif kind=='c':
                first,=payload
            else:
                first+=1
    print(stats)
    print(len(actions),len(zlib.compress(actions,9)),len(bz2.compress(actions)))

if __name__=='__main__':
    check(Path(sys.argv[1]))
