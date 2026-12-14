"""Infer the core and the last prime from a moving window of three nearby primes."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import gcd, prod
from flint import fmpz, fmpz_poly
from affine_gap_search import OFFSETS, sum_divisors

def divisors(value):
    ds=[1]
    for p,a in fmpz(value).factor():
        ds=[d*int(p)**j for d in ds for j in range(a+1)]
    return ds

def irreducible_sextics():
    X=fmpz_poly([0,1])
    for cs in combinations(OFFSETS,3):
        A=prod(X+c+1 for c in cs);B=prod(X+c for c in cs)
        R=6*B*(2*A-1)-(X+3)*2*(A-B)
        fac=R.factor()[1]
        assert len(fac)==1 and fac[0][1]==1 and fac[0][0].degree()==6

def scan(limit):
    counts=Counter()
    for x in range(15,limit+1,2):
        near=[x+c for c in OFFSETS if fmpz(x+c).is_prime()]
        for ps in combinations(near,3):
            A=prod(p+1 for p in ps)
            B=prod(ps)
            d0,d1=2*A-1,2*(A-B)
            R=6*B*d0-(x+3)*d1
            counts['prime triples']+=1
            for d in divisors(R):
                if d<=d0+d1*x or (d-d0)%d1:continue
                q=(d-d0)//d1
                m,rem=divmod(6*A-R//d,d1)
                if rem or m<9 or m%2==0 or x-m<=4 or q<=x+m:continue
                assert m*d==6*A*(q+1)+x
                counts['integer pairs']+=1
                if not fmpz(q).is_prime() or gcd(m,B*q)!=1:continue
                counts['prime completions']+=1
                if sum_divisors(m)==2*m-6:
                    raise RuntimeError(('candidate',m,x,ps,q))
    print('finished x<=',limit,dict(counts),'open 0',flush=True)

if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('limit',type=int,nargs='?',default=100000)
    args=cli.parse_args()
    irreducible_sextics()
    scan(args.limit)
