"""Compare the uniform certificate against direct ordered divisor insertion."""
import uniform as u
from itertools import product
from math import prod
import json,sqlite3
db=sqlite3.connect((u.H/'variable.sqlite').as_uri()+'?mode=ro',uri=True)
assert __debug__
checked=0
for i,raw in db.execute("select id,factors from results where id in (51056,51058,51064)"):
    f=tuple(map(tuple,json.loads(raw)))
    seed=u.seed_box(f)
    for powers in product(*[[(p,e),(p,e+4)] if op else [(p,e)] for p,e,op in f]):
        L,W,G,bits=seed(powers)
        ds=[1]
        for p,e in powers:ds=[x*p**j for x in ds for j in range(e+1)]
        ds.sort()
        n=ds.pop()
        total=0
        actual=1
        for d in ds:
            assert d-total<=G
            if total<4096:actual|=actual<<d
            else:assert d<=total-2*L+1
            total+=d
        start=sum(ds[:next(k for k in range(len(ds)) if sum(ds[:k])>=4096)])
        length=start-2*L+1
        assert (actual>>L)&((1<<length)-1)==(1<<length)-1
        assert not bits & ((1<<L)-1) & ~actual
        assert total-2*L+1>=W
        checked+=1
print('Passed',checked,'direct divisor comparisons')
assert checked==48
