"""Exact polynomial identities and coefficient bounds for powerparity.md."""
from flint import fmpz_mpoly_ctx

assert __debug__
ctx = fmpz_mpoly_ctx.get(('q','d','C','K','p','A'))
q,d,C,K,p,A = ctx.gens()
H = C*K
U2 = d*q-C  # twice u^2
s = d*(q-1)-C
den = q*(q-1)
T = (C-2*K)*d + C*C+2*C-2*H  # q times t

def check_recurrence(j):
    G = sum(q**i for i in range(2*j))
    D = C*G+d
    assert (q-1)*D == C*q**(2*j)+s
    # (q-1)u^2-C(p+1)/2 = (C+u^2 s)/D under (p+1)D=2(m^2-1).
    assert ((q-1)*U2-C*(p+1))*D-(2*C+U2*s) == C*(U2*q**(2*j)-2-(p+1)*D)
    P = sum((i+1)*q**(2*j-3-i) for i in range(2*j-2))
    assert G == P*den + (2*j-1)*q+1
    Delta = d*d-2*H*P
    assert Delta*den-(2*C*d*q+2*(2*j-1)*H*q-T) == 2*C+U2*s-2*K*D
    assert (C-2*K)*(2*C*d+2*(2*j-1)*H+A)-2*C*T == (C-2*K)*(2*(2*j-1)*H+A)-2*C*(C*C+2*C-2*H)
    print('recurrence and elimination verified, j =',j)
    return P

check_recurrence(2)
P = check_recurrence(3)
assert P == q**3+2*q**2+3*q+4
# A and B numerators over den. B=A-2t.
a = 2*C
b = 2*K-C
c = 10*H
e = 2*H-C*C-2*C
X = (a*q+b)*d+c*q+e
Y = (4*K*q-b)*d+(14*H-2*C*C-4*C)*q-e
assert X == 2*C*d*q+10*H*q-T
assert Y == X-2*T*(q-1)

def norm(F, degree_q, degree_ck):
    coeffs = F.to_dict()
    assert all(i<=degree_q and j+k<=degree_ck and h==l==m==0
               for (i,h,j,k,l,m) in coeffs)
    return sum(abs(int(v)) for v in coeffs.values())

def check_square(f,g):
    p1,p2 = a*q+b,4*K*q-b
    r1,r2 = c*q+e,(14*H-2*C*C-4*C)*q-e
    M = f*p1*p1 + g*p2*p2
    U = f*a*a+g*(4*K)**2
    V = 2*b*(f*a-g*4*K)
    main = 2*H*(U*q+4*U+V)
    leading = 40*C*H if g==0 else 560*K*H-160*H
    R = 2*H*P*M-main*den**2
    L = 2*(f*p1*r1+g*p2*r2)-leading*q*q
    W = f*r1*r1+g*r2*r2
    assert f*X**2+g*Y**2-main*den**2 == R + d*(leading*q*q+L)+W+d*d*M-2*H*P*M
    bounds = norm(R,3,4), norm(M,2,2), norm(L,1,3), norm(W,2,4)
    print('square weights',f,g,'coefficient norms R M L W =',*bounds)
    assert max(bounds)<100000
    assert (f+g)%2==1

check_square(1,0)
check_square(2,5)

from fractions import Fraction as Q
# Endpoint values in the small-H contradictions and final constant.
assert Q(36,128)+Q(248,128**2)<1 and Q(724,128**2)<1
assert 3120+295*100+930*9+3175 <= 45000
assert Q(9,4)*(Q(45000,128**4)+Q(720*9,128**2))<1
assert 384**4 < 3**23
print('strict endpoint tests and 384^4 < 3^23 verified')
