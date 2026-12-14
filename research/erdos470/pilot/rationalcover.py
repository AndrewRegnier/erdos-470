"""Arithmetic controls for rationalcover.md. Python 3.10+."""
from math import gcd, lcm, prod
from itertools import combinations, combinations_with_replacement
from random import Random
from fractions import Fraction as F
assert __debug__
rng=Random(470)

def gaps(v,r):
    v=sorted(set(x%r for x in v))
    return max(y-x for x,y in zip(v,v[1:]+[v[0]+r]))

def mesh():
    count=0
    for r in range(103,604,2):
        for s in range(8,r,9):
            d=rng.randint(1,s//4)
            j=s//(2*d)
            step=j*d
            assert s<4*step and 2*step<=s
            assert gaps(range(0,r,step),r)<=s
            count+=1
    print('single meshes',count)

def residues():
    count=0
    for _ in range(5000):
        den=[rng.randint(2,10) for _ in range(rng.randint(1,4))]
        num=[rng.choice([n for n in range(b,4*b+1) if gcd(b,n)==1]) for b in den]
        B=lcm(*den)
        slopes=[B]+[a*B//b for a,b in zip(num,den)]
        assert gcd(*slopes)==1
        r=rng.randrange(5000,100000)
        c=[(a*r)//b+rng.randrange(-4,5) for a,b in zip(num,den)]
        W={0:0}
        error=0
        for a,b,q in zip(num,den,c):
            W={(z+i*a*(B//b))%B:v+i*q for z,v in W.items() for i in range(b)}
            error+=(b-1)*abs(b*q-a*r)*B//b
        assert len(W)==B
        assert B*gaps(W.values(),r)<=r+2*error
        count+=1
    print('combined rational meshes',count)

def layers():
    checks=0
    for h in range(2,11):
        for f in combinations_with_replacement((3,5,7,11,13),h):
            total=sum(F(1,x) for x in set(f))
            prev=set(f)
            for j in range(2,h+1):
                first=prod(f[:j])
                assigned={first//x for x in set(f[:j])}
                for x in set(f)-set(f[:j]):
                    v=x*prod(f[:j-2])
                    assert v*x>=first
                    assigned.add(v)
                assert len(assigned)==len(set(f)) and assigned<=prev
                assert sum(prev)>=first*total
                prev={prod(z) for z in combinations(f,j)}
                checks+=1
    print('degree insertions',checks)

def endpoint():
    for _ in range(5000):
        T=rng.randrange(1,300)
        increments=[rng.randint(1,T) for _ in range(rng.randrange(1,60))]
        starts=[0]
        offset=0
        for inc in increments:
            if offset+inc-starts[-1]>T:
                starts.append(offset)
            offset+=inc
        starts.append(offset)
        assert all(0<y-x<=T for x,y in zip(starts,starts[1:]))
        assert all(z-x>T for x,z in zip(starts,starts[2:]))
        assert len(starts)*T<=2*(T+offset)
    print('endpoint batches',5000)
mesh()
residues()
layers()
endpoint()
