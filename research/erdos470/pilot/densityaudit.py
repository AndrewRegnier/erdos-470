"""Verify the subset-sum exclusions by independent interval merging."""
import densityrefine as lib
from squarerelay import sums
from math import prod
from fractions import Fraction as F
skip=lib.skip
layers=hits=0
def check(m,s,q,ds):
    global layers,hits
    Q,w=skip(m,s,q,ds)
    if Q==q:
        assert w==1
        return Q,w
    layers+=1
    assert sum(ds)==s and len(ds)==len(set(ds)) and all(m%d==0 for d in ds)
    I=sums(sorted(ds))
    z=F(1)
    for p in primes:
        if q<p<=Q:
            e=s-(2*m-s)*p
            assert any(l<=e<=r for l,r in I)
            z*=F(p-1,p)
            hits+=1
    assert z==w
    return Q,w
primes=lib.primes_to(5000)
assert primes==lib.ps[:len(primes)] and lib.ps[len(primes)]>5000
lib.skip=check
out=[]
lib.visit(0,1,[1],1000000,out)
assert sum(v for v,m in out)==3724956920484
print('layers',layers,'prime exclusions',hits,'cores',len(out))
