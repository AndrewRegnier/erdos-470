"""Exact constants and subset sums for the v5=1 rank-seven sector."""
from support_probe import seed,primes,F,prod
import check_deficits,deficits
from pathlib import Path
import json,tempfile

def verify():
    assert __debug__
    w=F(74,100)
    ps=primes(151)
    assert ps[:9]==[11,13,17,19,23,29,31,37,41]
    assert F(9,5)*prod(F(q,q-1) for q in ps[9:14])<=2
    seeds=0
    def check(f):
        nonlocal seeds
        n,t,c,g,miss=seed(f)
        assert t-2*c+1>=w*n and g<=2 and not miss and c<=t//2
        seeds+=1
    for i,p in enumerate(ps[:9]):
        x=2 if p<=13 else (3 if p<=31 else 4)
        check([(3,x),(5,1),(p,1)])
        assert 3*max(4,p-6)<=w*5*p and 3*(6+p)>=(1-w)*5*p
        assert 2*p<=w*5*3**x
        assert F(9,5)*F(p,p-1)<=F(198,100)
        assert F(78,45)*F(p,p-1)<=F(191,100)
        if x==4:
            assert F(240,135)*prod(F(q,q-1) for q in ps[i:i+5])<=2
        if p<=13:continue
        for j in range(i+1,len(ps)-3):
            r=ps[j]
            if F(78,45)*F(p,p-1)*prod(F(q,q-1) for q in ps[j:j+4])<=2:break
            check([(3,2),(5,1),(p,1),(r,1)])
            assert seed([(3,2),(5,1),(p,1)])[3]<=2
            assert 2*r<=w*45*p and p*(2*r-33)<=w*45*r
            assert 2*r-33>=2 and r>=19
        else:raise AssertionError('sieve exhausted')
    assert w*F(9,100)*495>=16 and w*F(2,100)*1485>=16
    assert all(w*D>=4*k for D,k in [(18,3),(12,2),(6,1)])
    print(seeds,'seeds')
    check_deficits.verify()
    deficits.check()
    return seeds
if __name__=='__main__':
    seeds=verify()
    report=dict(title='Seven primes · 9 divides n and 5 occurs once',status='ordinary proof and two finite checks',
        summary='Excludes odd weird numbers divisible by 9 with exactly one factor of 5, no factor of 7 and at most seven distinct primes.',
        next='Treat higher powers of 5 and the separate second-prime-7 sector.',
        counts=dict(seed_intervals=seeds,maximum_distinct_primes=7))
    dest=Path(__file__).resolve().parent.parent/'sector.json'
    with tempfile.NamedTemporaryFile('w',dir=dest.parent,delete=False) as out:json.dump(report,out)
    Path(out.name).replace(dest)
