"""Rational certificates for audit221.md. Run python3 -B audit221.py."""
from fractions import Fraction as F
assert __debug__
def log_bounds(x):
    assert x >= 1
    w = (x-1)/(x+1)
    n = 14
    lower = 2*sum(w**(2*i+1)/(2*i+1) for i in range(n))
    return lower, lower + 2*w**(2*n+1)/((2*n+1)*(1-w*w))

a,b,d=F(43,25),F(161,80),F(9,1000)
z=2/a-1
mid=2*(sum((-1)**j*z**(i+j+1)/(i*(i+j+1))
           for i in range(1,4) for j in range(7))+z**5/(4*5*(1-z)))
big=8*d/(1-d)**2
k=(F(1,2)-big)*log_bounds(b/a)[0]-mid
c=2*(4*log_bounds(F(2))[1]+log_bounds((1-a*(1-d)/b)/(16*d))[1])
surplus=k/(1+c)-log_bounds(b/2)[1]
assert mid<F(25336,10**6) and big<F(7332,10**5)
assert k>F(4164,10**5) and c<F(5667,1000)
assert surplus>F(1,10**5)
for name,x in [('middle_upper',mid),('large_upper',big),('edge_lower',k),
               ('incoming_upper',c),('mass_surplus_lower',surplus)]:
    print(name,float(x))
