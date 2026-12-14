"""Post-check oneprime.cpp output and the squarefree-kernel cutoff."""
from math import isqrt
import sys

def kernels(k):
    for d in range(2,k):
        if ((k-1)%d == 0 and d%8 == (k+1)%8 and d%3 == 1
                and all(d%(r*r) for r in range(2,isqrt(d)+1))):
            yield d

assert next((k,d) for k in range(12,301,12) for d in kernels(k)) == (300,13)
rows = [tuple(map(int,s.split())) for s in sys.stdin]
assert len(rows) == 1501 and len({row[0] for row in rows}) == len(rows)
assert all(q%24 == 1 and isqrt((q+1)//2)**2 == (q+1)//2 and low == 0
           for q,count,low,positive in rows)
assert sum(count for q,count,low,positive in rows) == 1741
assert min(row[3] for row in rows) == 221760
print('1501 bases, 1741 classes, first positive k = 221760; first possible d>1 at k=300')
