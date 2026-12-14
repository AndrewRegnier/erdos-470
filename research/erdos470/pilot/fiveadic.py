"""Independent integer checks for fiveadic.md. No FLINT or LLL needed."""
from pathlib import Path
from math import gcd,isqrt
import json
from padecheck import mul
assert __debug__
def certificate():
    k=384
    g=[1]+[i%2 for i in range(1,2*k)]
    pairs=json.loads((Path(__file__).parent/'fiveadic/pade384.json').read_text())
    assert len(pairs)==3
    c=0
    for a,b in pairs:
        L=len(a)
        assert k<L<2*k and L==k+len(b) and any(b)
        assert all(type(t)==int for t in a+b)
        size=sum(abs(t)<<(88*i) for i,t in enumerate(a))+sum(abs(t)<<(88*(i+k)-43) for i,t in enumerate(b))
        assert size<1<<(88*L)
        f=[1]
        for i in range(1,L):
            y=g[i]*4**i-sum(f[j]*f[i-j] for j in range(1,i))
            assert y%2==0
            f.append(y//2)
        assert mul([t*4**i for i,t in enumerate(b)],f)[:L]==[t*4**i for i,t in enumerate(a)]
        h=mul(a,a)
        for i,t in enumerate(mul(mul(b,b),g)):h[i]-=t
        assert not any(h[:L]) and any(h)
        c=gcd(c,next(t for t in h if t))
        print('certificate',L,'bit margin',88*L-size.bit_length())
    while c%2==0:c//=2
    print('odd gcd',c)
    assert c<=10**9

def lift():
    q=1
    for i in range(1,40):
        mod=5**(i+1)
        roots=[]
        for j in range(5):
            x=q+j*5**i
            z=1
            for _ in range(768):z=(z*x+1)%mod
            if (z+x)%mod==0:roots.append(x)
        q,=roots
    assert 2**88<q<5**40
    print('unique residue',q)

def local():
    for k in (0,3,4):
        allowed=[]
        for q in range(1,5):
            m=(k+1 if q==1 else (q+1)*3)%5
            g=(k+1 if q==1 else 1-k if q==4 else 1)%5
            if m in (0,1,4) and (2*m-3)%5 and g in (0,1,4):
                allowed.append(q)
        assert allowed=={0:[1,4],3:[],4:[1]}[k]
        print('k mod 5',k,'q classes',allowed)
    assert [x for x in range(1,31) if (pow(x,48,31)+x-1)%31==0]==[28]
    assert all((pow(x,30,31)+x-1)%31 for x in range(1,31))
    for l,r in [(3,31),(11,12207031),(17,409),(19,6271)]:
        assert all(l%t for t in range(2,isqrt(l)+1))
        assert all(r%t for t in range(2,isqrt(r)+1))
        assert ((5**l-1)//4)%r==0
        roots=[x for x in range(1,r) if (pow(x,768,r)+x-1)%r==0]
        assert all(pow(2*(x+1),(r-1)//2,r)==r-1 for x in roots)
        print('length',l,'modulus',r,'roots before square test',roots)
    assert [l for l in range(3,41,2) if l%8 in (1,3) and all(l%t for t in range(2,isqrt(l)+1))]==[3,11,17,19]
certificate()
lift()
local()
