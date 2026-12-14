"""Exact examples distinguishing three numerical bridge tests."""
from math import prod,isqrt
from fractions import Fraction as F
def prime(t):return t>1 and all(t%i for i in range(2,isqrt(t)+1))
def nxt(t):
    while not prime(t):t+=1
    return t
def test(m,S,G,L):
    R=S-m
    print('seed',m,'D',m-R,'2mG/R',float(F(2*m*G,R)))
    ps=[nxt(S+1)]
    for k in range(2,6):
        ps.append(nxt(max(ps[-1]+1,k*R//G+1)))
        lim=2*m*(1-prod(F(p-1,p) for p in ps))
        print('k',k,'primes',ps,'strict D ceiling',float(lim),'integer max',(lim.numerator-1)//lim.denominator)
    if m not in [315,1155]:return
    # Consecutive near-minimum primes until a large final prime can cross.
    ps=[];n=m;s=S
    p=nxt(S+1)
    while p*(2*n-s)>s:
        ps.append(p);n*=p;s*=p+1;p=nxt(p+1)
    q=nxt(max(p,(len(ps)+1)*R//G+1))
    assert q*(2*n-s)<s
    a,b=ps[0],ps[3]
    j=2*L+(a-R+2*L-1+b-a-1)//(b-a)
    B=L+a*j+(b-a)*L; W=(1+a+b)*R-2*B+1
    assert a>S and b-a<=R-2*L+1 and 2*L<=j<=R
    assert W>=m and W+m>=m*a and W+m+m*a>=m*b and m*(1+a+b)+1>=2*B
    assert q<a*a and (len(ps)+1)*R<q*G<=W+m*(1+a+b)
    assert R*(2*m-S)>=2*m*G and R*sum(F(1,t) for t in ps+[q])>=G
    N=n*q; A=s*(q+1)
    assert A-2*N>=B and n*2>s
    for t in range(2,m+1):
        if m%t==0 and prime(t):
            assert sum(d for d in range(1,m+1) if (m//t)%d==0)*(A//S)<2*(N//t)
    print('primitive weighted example',ps+[q],'B',B,'E',A-2*N)
for testrow in [(315,624,2,3),(1155,2304,2,3),(11385,22464,2,23),(1301375075,2564835840,4,16)]:test(*testrow)
