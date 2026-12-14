"""A primitive abundant near miss retaining the 42 gap after local exclusions."""
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def all_divisors(factors):
    ds = [1]
    for p,a in factors:
        ds = [d*p**j for j in range(a+1) for d in ds]
    return ds


def verify():
    qs=(31,43,47,53,71,73,101,103,107,113,127,131,137,191,2237,1058983,8638934917)
    factors=[(3,1),(5,1),(29,2)]+[(p,1) for p in qs]
    assert all(prime(p) for p,a in factors)
    n=prod(p**a for p,a in factors)
    sigma=prod((p**(a+1)-1)//(p-1) for p,a in factors)
    excess=sigma-2*n
    assert n==243297298099083267480717849902708542924313157993315
    assert excess==45326916489818903223968509823538362682
    assert gcd(35*(n//15),sigma//24)==1 and (excess-42)%13169520==0
    for p,a in factors:
        prime_sum=(p**(a+1)-1)//(p-1)
        assert (sigma//prime_sum)*(prime_sum-p**a)<2*(n//p)
    ds=sorted(all_divisors(factors))
    assert ds.pop()==n
    small=[d for d in ds if d<=200]
    assert [d for d in small if d<=42]==[1,3,5,15,29,31]
    reachable={0:()}
    for d in small:
        for v,terms in list(reachable.items()):
            reachable.setdefault(v+d,terms+(d,))
    assert all(t in reachable for t in range(116,sum(small)-115))
    fringe=1
    for d in small:
        if d<=42:fringe|=fringe<<d
    assert not (fringe>>42)&1
    width_sum=sum(small)
    for d in ds[len(small):]:
        assert d<=width_sum-231
        width_sum+=d
    remainder=excess
    terms=[]
    for d in reversed(ds[len(small):]):
        width_sum-=d
        if 116<=remainder-d<=width_sum-116:
            terms.append(d)
            remainder-=d
    assert remainder in reachable
    terms+=reachable[remainder]
    assert len(terms)==len(set(terms)) and sum(terms)==excess
    assert all(n%d==0 and d<n for d in terms)
    assert len(terms)<50
    print('n',n,'excess',excess,'terms',len(terms),terms)


if __name__=='__main__': verify()
