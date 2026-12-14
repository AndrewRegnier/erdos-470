"""Check omitted even local exponents and all explicit obstruction factors."""
from math import gcd
from flint import fmpz
assert __debug__
rows = [(17,7,12,10,2),(19,7,12,10,4),(17,11,16,2,2),(19,11,16,2,6)]
roots = set()
for line in open('roots.txt'):
    q,a,e,b = map(int,line.split())
    assert b>1 and b%2 and (q**(a+1)-1)%((q-1)*b)==0
    assert gcd(b,e)>1 or fmpz(-2*e).jacobi(b)==-1
    roots.add((q,a,e))
for p,e,x,y,z in rows:
    for q,start,floor in ((3,4,x),(5,2,y),(p,2,z)):
        for j in range(start,floor,2):
            h = (q**(j+1)-1)//(q-1)
            assert gcd(h,15*p*e)>1 or (q,j,e) in roots
    print('verified local omissions',p,e,x,y,z,'except exponent two on 3')
