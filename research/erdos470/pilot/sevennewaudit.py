"""Reconcile targeted searches against the explicit 15-pair input, check carrier test."""
from pathlib import Path
from sevennew14 import can7
from math import gcd
assert __debug__
for r in (3,7,*[a for a in range(1,21) if gcd(a,21)==1]):
    z=1;ok=False
    for _ in range(42):
        z=(r*z+1)%21
        ok |= z%7==0 and z%3!=0
    assert ok==can7(r)
from random import Random
from sevennewpair2 import segmented,prime
rng=Random(470)
for _ in range(50):
    a=rng.randrange(29,200000000)
    b=a+rng.randrange(100,5000)
    assert list(segmented(a,b))==[x for x in range(a,b+1) if prime(x)]
D={}
for p,rs in [(11,(19,23,29,31,37,41,43,47)),(13,(19,23,29,31)),(17,(19,23)),(19,(23,))]:
    for r in rs:
        s={2,6}
        if p==11 and r>=29:s.add(26)
        if p in (13,19):s.add(18)
        if p in (17,19):s.add(14)
        D[p,r]=s
assert len(D)==15
for log in sorted(Path('.').glob('sevennew*.log')):
    for line in log.read_text().splitlines():
        if not line.endswith(' complete'):continue
        p,r,e=map(int,line.split()[:3])
        assert (p,r) in D and e in D[p,r],(log,p,r,e)
        D[p,r].remove(e)
for pair,es in D.items():
    if es:print(*pair,sorted(es))
print('pairs remaining',sum(map(bool,D.values())),'targets remaining',sum(map(len,D.values())))
