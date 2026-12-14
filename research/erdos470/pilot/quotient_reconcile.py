"""Independent floor calculation and exact row reconciliation."""
from quotient_run import pairs
from pathlib import Path
from math import gcd
from collections import Counter
from functools import cache
@cache
def valid(q,e,j,a):
    M=16 if q==2 else q*q
    for x in range(1,M):
        if x%q:
            s=1
            for i in range(a):s=(s*x+1)%M
            if (j*s-e*x)%M==(2 if q==2 else 0):return True
    return False
def keys():
    for e,j in pairs():
        for a in range(2,41,2):
            for c in ([11,17,19] if e==7 else [17,19]):
                if j%c!=0 and all(valid(q,e,j,a) for q in (2,3,5,c)):yield e,j,a,c
if __name__=='__main__':
    assert __debug__
    todo=set(keys())
    counts=Counter()
    for stage in ['large','crt']:
        rows=Path('quotient_'+stage+'.log').read_text().splitlines()
        assert len(rows)==len(todo)
        new=set()
        for l in rows:
            parts=l.split()
            key=tuple(map(int,parts[:4]))
            todo.remove(key)
            if parts[5]=='pass':counts['pass']+=1;counts['nodes']+=int(parts[4])
            else:
                assert parts[5]=='open'
                new.add(key)
        assert not todo
        todo=new
    assert not todo
    print(counts)
