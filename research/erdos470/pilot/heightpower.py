"""Independent polynomial gcds and direct divisor sums for heightpower.md."""
from flint import fmpz_poly
from math import isqrt
assert __debug__
X=fmpz_poly([0,1])
one=fmpz_poly([1])
tests=0
for a in range(3,41):
    S=fmpz_poly([1]*(a+1))
    G=X*S.derivative()-S
    assert G(1) and G(-1)
    assert G[0]==-1 and sum((i-1)*2**(a-i) for i in range(2,a+1))<2**a
    for j in range(1,10):
        for E in range(-16,33):
            F=j*S-E*X
            P=(X-1)*F
            assert (a+1)*P-X*P.derivative()==-E*(a-1)*X**2+a*E*X-(a+1)*j
            assert F.gcd(F.derivative()).degree()==0
            tests+=1
print('exact polynomial gcds',tests)
assert (one+X+X**2-3*X).gcd((one+X+X**2-3*X).derivative()).degree()==1
# Enumerate every eligible full power, including powers with negative E.
limit=200000
sigma=[0]*(limit+1)
for d in range(1,limit+1):
    for m in range(d,limit+1,d):sigma[m]+=d
rows=zero=dominant=near=0
for q in range(3,limit,2):
    if q**3>limit:break
    if sigma[q]!=q+1:continue
    a,Q=3,q**3
    while Q<=limit:
        for m in range(1,limit//Q+1,2):
            if m%q==0:continue
            N=Q*m
            E=sigma[N]-2*N
            j,r=divmod(2*m+E*q,sigma[Q])
            assert not r and j%q and sigma[m]==j*Q-E*(q-1)
            assert (j%2==1)==(isqrt(m)**2==m)
            assert 2*m==j*sum(q**i for i in range(a+1))-E*q
            rows+=1
            zero+=j==0
            if E>0 and Q>m:
                dominant+=1
                if E<=2*q**(a-2):
                    assert j==1 and isqrt(m)**2==m
                    near+=1
                else:assert E**6>64*N
        a+=1
        Q*=q
print('full powers',rows,'zero quotients',zero,'abundant dominant',dominant,'small excess',near)
# Synthetic cofactor identities test both sides of the strict dominance cut.
# These are not asserted to be divisor-sum solutions.
forced=boundary=0
for q in (3,5,7,11,13,17,19):
    for a in range(3,15):
        Q=q**a
        S=(Q*q-1)//(q-1)
        for j in (1,2,3):
            for E in (1,2,2*q**(a-2)-1,2*q**(a-2),2*((S-Q)//q+1)):
                twice=j*S-E*q
                if 0<twice<2*Q and twice%2==0:
                    if E<=2*q**(a-2):
                        assert j==1
                        forced+=1
                    elif j==2:
                        assert twice==2*(Q+1-q)
                        boundary+=1
assert forced and boundary
print('synthetic small excess',forced,'synthetic quotient two beyond cutoff',boundary)
