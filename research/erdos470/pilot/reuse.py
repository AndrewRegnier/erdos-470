"""Two-level products of signed identities, with overlaps outside the marks."""
from cyclicunit import unit,prod,product,combinations,prime,runs,covers
from math import gcd
assert __debug__
def verify(top,bottom):
    seen=set()
    width=offset=0
    for leaf in bottom:
        for k in range(len(top)+1):
            for J in combinations(top,k):
                z=[prod(t) for t in product(unit(leaf),*(unit(b) for b in J))]
                assert sum(z)==1
                for t in z:
                    assert abs(t) not in seen
                    seen.add(abs(t))
                width+=1
                offset+=sum(-t for t in z if t<0)
    assert width==len(bottom)*2**len(top)
    if len(seen)==72:
        assert sum(seen)<10**7
        assert covers(runs(seen),offset,width)
    return len(seen),width
# 5+1=2*3 and 13+1=2*7, marks 5,13,3,7.
top=[[(5,1,3),(13,1,7)]]
# Selected lower terms can share factors across blocks.
leaves=[[(p,1,(p+1)//2),(q,1,(q+1)//2)] for p,q in [(37,61),(3001,421)]]
assert all(prime(p) and gcd(p*r,5*13*3*7)==1 for b in leaves for p,a,r in b)
assert gcd(leaves[0][0][-1],leaves[1][0][-1])>1
print('overlapping lower factors',verify(top,leaves))
# A lower sum can equal another lower base times a non-selected prime.
# Only the individual unmultiplied signed terms must be distinct.
print('single rows',verify(top,[[(p,2,p*p+p+1)] for p in (17,41,47,59) if gcd(p*p+p+1,5*13*3*7)==1]))
tests=0
for p in range(3,180,2):
    if not prime(p):continue
    for a in range(1,24):
        h=sum(p**i for i in range(a+1))
        for ell in range(2,a+2):
            if (a+1)%ell or not prime(ell):continue
            f=sum(p**i for i in range(ell))
            assert h%f==0
            for r in range(2,300):
                if prime(r) and f%r==0:
                    assert r==ell or (r-1)%ell==0
                    tests+=1
print('order checks',tests)
