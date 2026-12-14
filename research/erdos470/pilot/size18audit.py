"""Independent four-prime enumeration, direct sums and all exponent tuples."""
from itertools import product
from math import gcd
from size18 import roots
assert __debug__
L=10**36
def options(p):
    n=s=1
    while n*p<=L:
        n*=p
        s+=n
        yield n,s
actual=set(roots(L))
want=set()
for (a,b),(c,d),(e,f),(g,h) in product(*(options(p) for p in [3,7,13,19])):
    n=a*c*e*g
    if n*23**3>L:continue
    s=b*d*f*h
    if 2*n>s and 18%gcd(2*n,s)==0:want.add((n,s))
assert actual==want
print(len(actual),'prefixes agree')
