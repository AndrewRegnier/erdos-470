"""Exact periodic approximation to the mean relative gap of odd weird integers."""
from argparse import ArgumentParser
from bisect import bisect_left
from fractions import Fraction
from itertools import product
from math import prod
from factor_design import prime

def sums(weights):
    parts=[0]
    for a in weights:parts += [v+a for v in parts]
    return parts

def periodic(B):
    assert B>=3
    roots=[p for p in range(3,B+1,2) if prime(p)]
    levels=[]
    for p in roots:
        levels_p=[1]
        while levels_p[-1]*p<=B:levels_p.append(p*levels_p[-1])
        levels.append(levels_p)
    L=prod(a[-1] for a in levels)
    total=0
    cells=0
    positive=0
    for powers in product(*levels):
        g=prod(powers)
        ds=[L//d for d in range(3,B+1,2) if g%d==0]
        if sum(ds)<=L:continue
        cells+=1
        mid=len(ds)//2
        rhs=sorted(sums(ds[mid:]))
        gap=L
        for v in sums(ds[:mid]):
            i=bisect_left(rhs,L-v)
            if i<len(rhs):gap=min(gap,abs(v+rhs[i]-L))
            if i:gap=min(gap,abs(v+rhs[i-1]-L))
            if not gap:break
        if not gap:continue
        mass=1
        for p,w,levels_p in zip(roots,powers,levels):
            m=levels_p[-1]//w
            mass*=1 if m==1 else m-m//p
        total+=mass*gap
        positive+=1
    moment=Fraction(total,2*L*L)
    print(B,'period',2*L,'abundant cells',cells,'positive cells',positive,
          'moment',moment,float(moment),flush=True)
    return moment

if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('cutoffs',type=int,nargs='+')
    for B in cli.parse_args().cutoffs:periodic(B)
