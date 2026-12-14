"""Polynomial factor design with x=m+s, three affine near primes, one far prime."""
from argparse import ArgumentParser
from itertools import combinations,product
from math import prod
from flint import fmpq_poly as Q, fmpz_poly as Z
from affine_gap_search import OFFSETS

def positive(f):
    return bool(f) and f.leading_coefficient()>0

def run(bound):
    x=Z([0,1]);cases=irreducible=0;hits=[]
    for offsets in combinations(OFFSETS,3):
        for exps in product(range(1,bound+1),repeat=3):
            cases+=1
            B=prod((x+c)**a for c,a in zip(offsets,exps))
            A=prod(sum(((x+c)**j for j in range(a+1)),Z()) for c,a in zip(offsets,exps))
            d0,d1=2*A-1,2*(A-B)
            R=6*B*d0-(x+3)*d1
            factors=R.factor()[1]
            irreducible+=len(factors)==1 and factors[0][1]==1
            target=Q(d0)%Q(d1)
            assert target
            for es in product(*(range(a+1) for p,a in factors)):
                div=Q(prod((p**j for (p,_),j in zip(factors,es)),start=Z([1])))
                if div.degree()<d0.degree():continue
                rem=div%Q(d1)
                if not rem or rem.degree()!=target.degree():continue
                d=div*(target.leading_coefficient()/rem.leading_coefficient())
                q,r1=divmod(d-Q(d0),Q(d1))
                if r1:continue
                other,r2=divmod(Q(R),d)
                assert not r2
                m,r3=divmod(6*Q(A)-other,Q(d1))
                if r3 or not positive(m) or not positive(Q(x)-m-4) or not positive(q-Q(x)-m):continue
                assert m*d==6*Q(A)*(q+1)+Q(x)
                hits.append((offsets,exps,str(m),str(q)))
    print('exponents at most',bound,'cases',cases,'irreducible',irreducible,'admissible families',hits)

if __name__=='__main__':
    cli=ArgumentParser(description=__doc__);cli.add_argument('bound',type=int,nargs='?',default=4)
    run(cli.parse_args().bound)
