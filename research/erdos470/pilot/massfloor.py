"""Certificate for a false positive of the small-divisor filter."""
from math import isqrt
assert __debug__
b,s=315,624
digits=1
for d in range(1,b):
    if b%d==0:digits|=digits<<d
assert digits.bit_length()==310
assert [i for i in range(310) if not (digits>>i)&1]==[2,307]
last=7
for r in (107,3761,828547,31455630509):
    assert r>last and all(r%d for d in range(2,isqrt(r)+1))
    assert s<2*b and 2*r<=s-b-5 and r*(s-b)>b
    last=r
    b,s=b*r,s*(r+1)
    print(b,s-2*b)
assert b>10**21 and 3<=s-2*b<=s-b-3
assert all(s*(p**e-1)*p < 2*b*(p**(e+1)-1)
           for p,e in [(3,2),(5,1),(7,1),(107,1),(3761,1),(828547,1),(last,1)])
