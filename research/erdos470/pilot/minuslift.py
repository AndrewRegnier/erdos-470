"""Finish the 10^10 check at a longer common period. Use assertions."""
from pathlib import Path
from math import isqrt
assert __debug__
rows=[tuple(map(int,line.split())) for line in Path('minuscheck.rows').read_text().splitlines()]
assert rows==[(1171801849,1),(1849624921,1),(4182184129,1)]
T=45045
for p,_ in rows:
    H=list(range(T))
    for r in range(3,314,2):
        if 16*T%(r-1) or any(r%i==0 for i in range(2,isqrt(r)+1)) or p%r in (0,1):
            continue
        # Build a full 16-step recurrence without geometric division or Euler tests.
        squares={2*i*i%r for i in range(r)}
        block=sum(p**i for i in range(16))%r
        step=p**16%r
        z=0
        ok=[]
        for h in range(T):
            ok.append((z+2*p)%r in squares)
            z=(z*step+block)%r
        assert z==0 and pow(step,T,r)==1
        H=[h for h in H if ok[h]]
        if not H:break
    assert not H
    print(p,'last modulus',r,'surviving classes',len(H))
