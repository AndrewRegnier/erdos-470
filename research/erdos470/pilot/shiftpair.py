"""Rational upper sum for the shifted-prime majorant, using log tangent bounds."""
from fractions import Fraction as F
assert __debug__
t=F(8,25)
z=F(1,10)
def lowerlog(r):
    u=(r-1)/(r+1)
    # |u| <= 1/4, tail starts at u^13.
    assert abs(u)<=F(1,4)
    return 2*sum(u**j/j for j in range(1,13,2))-2*abs(u)**13/(13*(1-u*u))
def bound(x):
    one=1-2*(1-x-z)**2
    two=F(1,2)-(1-z-2*t)**2+4*((1-z)*(x-t)-(x*x-t*t)/2-t*t*lowerlog(x/t))
    three=(1-2*(F(1,4)-z)**2)/3+4*(F(1,4)-z)*(x-F(1,4))
    return max(one,two,three)
# All three functions are increasing. Round each ratio up independently.
N=10000
S=0
for j in range(N):
    x=F(N+j,4*N)
    b=bound(x+F(1,4*N))/x*10**10
    S+=-(-b.numerator//b.denominator)
cost=2*((F(1,4)-z)**2+F(1,32))+F(S,4*N*10**10)
print('cost upper',cost,float(cost),'source fraction lower',float(1-cost))
assert cost<F(4423,10000)
