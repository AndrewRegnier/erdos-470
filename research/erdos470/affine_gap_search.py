"""All positive shifts and all powers of the far prime for a fixed deficiency-six core."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import gcd, prod
from flint import fmpz

OFFSETS=(-2,2,4,8)

def scan(m):
    assert m>=9 and m%2 and sum_divisors(m)==2*m-6
    counts=Counter()
    # If s >= m, then every prime is >=2m-2 and the reciprocal sum
    # is at most 4/(2m-2) <=3/m.  Finite powers cannot reach abundance.
    step=12 if m%3==0 else 4
    for s in range(2*step if step==4 else step,m,step):
        # The sharper saturated bound is monotone decreasing with s.
        if 3*m*(2*m+s)+m*(m+s-2) <= 3*(m+s-2)*(2*m+s):
            break
        counts['shifts']+=1
        ps=[m+s+c for c in OFFSETS if fmpz(m+s+c).is_prime() and gcd(m,m+s+c)==1]
        for near in combinations(ps,3):
            counts['prime triples']+=1
            h=prod(near)
            A=(m-3)*prod(p+1 for p in near)
            D=m*h-A
            target=m+s//2
            if D<=0:
                continue
            q,rem=divmod(A-target,D)
            if not rem and q>2*m+s and fmpz(q).is_prime():
                yield m,s,near,int(q),1
            q=A//D+1
            if q<=2*m+s or not fmpz(q).is_prime():
                continue
            counts['far primes at higher powers']+=1
            C=A+D-D*q
            if C<=0:continue
            v,rem=divmod(A+target*(q-1),C)
            if rem:continue
            a=0
            while v and v%q==0:
                v//=q;a+=1
            if v==1 and a>=2:
                yield m,s,near,int(q),a
    print(m,dict(counts),'finished',flush=True)

def sum_divisors(n):
    return prod((int(p)**(a+1)-1)//(int(p)-1) for p,a in fmpz(n).factor())

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('cores',nargs='*',type=int,default=[315,1155,815634435])
    for core in parser.parse_args().cores:
        for hit in scan(core):
            print('candidate',hit,flush=True)
