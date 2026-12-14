"""Finite controls for the four-factor alignment argument."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, combinations
from math import prod
from random import Random
from collections import Counter
assert __debug__
rng=Random(470)

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def algebra():
    counts=Counter()
    for exps in [(1,1,1,1),(2,1,1),(1,2,1),(1,1,2)]:
        for rest in combinations_with_replacement(range(1,13),len(exps)-1):
            ks=(1,)+rest
            w=[F(1,k) for k in ks]
            W=sum(w)
            if W<=2: continue
            K=prod(ks)
            A=int(K*W)
            P=Q=[1]
            for k,e in zip(ks,exps):
                for _ in range(e): P=mul(P,[1,k])
                Q=mul(Q,[0,k] if e==1 else [1,k,k*k])
            Q.extend([0]*(len(P)-len(Q)))
            if W.numerator%2:
                pol=[0]+[(x-y)*W.denominator for x,y in zip(P,Q)]
                for i,x in enumerate(P):pol[i]+=x
                assert any(x%2 for x in pol[1:])
                counts['integral inverse']+=1
            else:
                assert (P[0]-Q[0])%2
                counts['nonintegral inverse']+=1
            for _ in range(12):
                bs=[0]+[rng.randrange(-100,101) for k in rest]
                u=[F(b,k) for b,k in zip(bs,ks)]
                C=sum(w[i]*w[j] for i in range(len(w)) for j in range(i))-sum(x*y for x,y in zip(w,u))+sum(x*x for x,e in zip(w,exps) if e==2)
                V=S=[1]
                for k,b,e in zip(ks,bs,exps):
                    for _ in range(e):V=mul(V,[b,k])
                    S=mul(S,[b+1,k] if e==1 else [1+b+b*b,k*(1+2*b),k*k])
                H=mul([-2*C/W**2,2/W],[x-y for x,y in zip(S,V)])
                coeff=[2*x-y for x,y in zip(V,H)]
                assert coeff[3:]==[0,0]
                assert all((x*A*A).denominator==1 for x in coeff)
                counts['coefficient tests']+=1
    print(counts)

def grids():
    n=0
    for r in range(3,801,2):
        s=(r+1)//2
        for delta in range(1,s):
            j=r//(2*delta)
            step=j*delta
            shifts=list(range(0,r,step))
            assert len(shifts)<=5 and 4*step>=r and 2*step<=r
            assert r-shifts[-1]<=s
            n+=1
    print('grid spacings',n)

def layers():
    n=0
    for v in combinations_with_replacement(range(1,15,2),4):
        # Distinct formal bases, with repeated entries indicating repeated powers.
        s=F(v[0],2) if len(set(v))>=3 else F(v[0])
        div=[sorted({prod(p) for p in combinations(v,i)}) for i in (1,2,3)]
        for i in (1,2):
            assert div[i][0]<=s*sum(div[i-1]) or len(set(v))==1
        n+=1
    print('first products',n)

algebra()
grids()
layers()
