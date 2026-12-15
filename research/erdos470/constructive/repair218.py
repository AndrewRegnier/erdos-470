"""Replay test217.py with an added certificate for each all-pass case."""
import sys
from math import gcd, prod, isqrt
from pathlib import Path
from hashlib import sha256
from collections import Counter
assert __debug__
seeds={1155:(3,2),1365:(3,2),1785:(15,2),1995:(18,2),2415:(18,2),85215:(50,4)}
for m,(L,G) in seeds.items():
    digits=[x for x in range(1,m) if m%x==0]
    R=0; gap=0; bits=1
    for x in digits:
        gap=max(gap,x-R)
        R+=x; bits |= bits<<x
    W=R-2*L+1
    assert gap==G and W*(G+1)>=G*m
    assert (bits>>L)&((1<<W)-1)==(1<<W)-1
    h=gcd(2*m,R+m)
    print('seed',m,'D',m-R,'W',W,'h',h,'G',G,'L',L)
    if G==2:
        assert h%6==0 and (m==1155 or m-R>=12)
        assert all(bits>>e & 1 for e in range(6,L,12))
    else:
        assert h%30==0 and 2*3*G*m < h*(W+m) and 2*3*m < h*W
        assert all(bits>>e & 1 for e in range(1,L) if e!=30 and e%30==0)
assert all(any(t%d==0 for d in range(2,isqrt(t)+1)) for t in range(1145,1163,2) if t not in (1151,1153))
assert 2310*1150*1152*1162-2304*1151*1153*1163==13158144
# Verify the exceptional short excess for the sixth seed and squarefree tails.
def exceptional(c,s,r,p0):
    D=2*c-s
    assert D>0
    if r==1:
        q,e=divmod(s-30,D)
        if e==0 and q>p0 and all(q%j for j in range(2,isqrt(q)+1)):
            raise AssertionError((c,q))
        return 1
    leaves=0
    for p in range(p0+1,(2*c*r-1)//D+1):
        if any(p%j==0 for j in range(2,isqrt(p)+1)):continue
        if 2*c*p>s*(p+1):
            leaves+=exceptional(c*p,s*(p+1),r-1,p)
    return leaves
print('E=30, primes >29, final tests by rank',[exceptional(85215,161280,r,29) for r in (1,2,3)])
seen=Counter()
def certify(f,e):
    m=next(m for m in seeds if prod(f)%m==0)
    seen[m]+=1
    assert len(f)<=8 and e%12==6
    ds=[1]
    for p in f[:5]:
        ds+=[p*d for d in ds if p*d<=e]
    ways={0:()}
    for d in sorted(ds):
        for x,sol in list(ways.items()):
            if x+d<=e:ways.setdefault(x+d,sol+(d,))
        if e in ways:break
    ans=ways[e]
    assert len(set(ans))==len(ans) and sum(ans)==e and max(ans)<=1785
    assert all(prod(f[:5])%x==0 for x in ans)
    print('N',prod(f),'E',e,'seed',m,'witness',ans)
source=Path('test217.py').read_bytes()
assert sha256(source).hexdigest()=='16424d61ff7c4e8e7aef3d0e84102bdaa00c9b324416f08b632f15b21bedc886'
marker='if e<D: tag='
assert source.decode().count(marker)==1
sys.argv=['test217.py','3:13']
exec(compile(source.decode().replace(marker,'if e<D: certify(f,e); tag='),'test217.py','exec'),{'certify':certify})
assert sum(seen.values())==24
print('counts',sorted(seen.items()))
