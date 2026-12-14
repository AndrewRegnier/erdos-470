"""Check constants in the odd-tail proof without searching over candidate N."""
from math import isqrt,prod
def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))
def S(p,a):return (p**(a+1)-1)//(p-1)
assert __debug__
for p,a,l,k in [(3,3,5,3),(19,3,181,19),(7,3,5,7),(3,7,41,399),(13,2,61,7),(13,2,61,399),(3,9,61,7),(3,9,61,399)]:
    assert prime(l) and S(p,a)%l==0 and pow(-k,(l-1)//2,l)==l-1
    print(p,a,l,k,'verified')
for exps in [(7,4,4,2),(10,3,4,2)]:
    pairs=list(zip([3,7,13,19],exps))
    assert prod(S(p,a) for p,a in pairs)>2*prod(p**a for p,a in pairs)
for l,expect in [(61,(1,1,-1,1)),(127,(-1,-1,-1,1))]:
    assert prime(l)
    assert all(pow(d,(l-1)//2,l)==c%l for d,c in zip((-1,3,7,19),expect))
    print('tail signs',l,expect)
assert S(19,2)%127==0
