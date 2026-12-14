"""Check reported extremal prefixes and the exact reciprocal slack. No DFS replay."""
from pathlib import Path
from fractions import Fraction as F
from math import prod,gcd,lcm,isqrt,log
import hashlib
assert __debug__
base=Path(__file__).parent
digest=hashlib.sha256((base/'cutoff199.cpp').read_bytes()).hexdigest()
L=10**18
seen=[]
for fn in ['cutoff199.log','cutoff8000.log']:
    lines=(base/fn).read_text().splitlines()
    assert digest==lines[0].split()[0] and not any('CHECK' in l for l in lines)
    for l in lines:
        if not l.startswith('K '):continue
        z=l.split();K,n,slack,k=map(int,z[1:8:2]);powers=list(map(int,z[9:]))
        m=prod(powers)
        ds=sorted(set(v for i in range(1,isqrt(m)+1) if m%i==0 for v in [i,m//i]))
        assert sum(ds)<2*m and k in ds and 1<k<=K and n>0
        earlier=[t for t in ds if t<=k]
        R=lcm(*earlier)
        gap=2-sum(F(1,t) for t in earlier)-F(1,k)
        assert 0<slack==2*L-sum((L+t-1)//t for t in earlier)-(L+k-1)//k<=gap*L
        print(K,n,'R',R,'k',k,'exact slack',gap,'log ratio',round(log(R,k),6))
        seen.append(K)
assert seen==[1000,3000,5000,8000]
