"""Odd primitive abundance, no assumptions on the size of the excess."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as R
from flint import fmpz_mpoly_ctx
assert __debug__
U,s,p,q=fmpz_mpoly_ctx.get(('U','s','p','q')).gens()
d=2*U-s
E=d*p-2*U
L=2*U*(p-1)-E*q
def geom(x,k):return sum(x**i for i in range(k+1))
for h in range(1,13):
    P=p**h
    B=geom(p,h)
    F=q*s*B-2*U*P*(q-1)
    assert L*P==q*s+F*(p-1)
    assert (p-1)*(2*U*P-s*B)==E*P+s
    if h==3:
        assert (d*d-L*E)*p*p==2*U*d+4*U*E+E*E+L*d-E*F+L*E*(p+1)
    for a in range(1,13):
        Q=q**a
        S=geom(q,a)
        e=s*B*S-2*U*P*Q
        assert F*Q==s*B+(q-1)*e
        assert e-s*B==q*(s*B*geom(q,a-1)-2*U*P*q**(a-1))
        assert F*S==2*U*P+e*q
print('144 polynomial pairs')
assert R(18,125)+R(8,50)+R(4,100)+R(27,3125)<1
limit=1000000
spf=list(range(limit+1))
for x in range(3,1001,2):
    if spf[x]==x:
        for y in range(x*x,limit+1,2*x):
            if spf[y]==y:spf[y]=x
cases=Counter()
count=peak=0
for n in range(3,limit,2):
    m=n
    t=1
    powers=[]
    while m>1:
        p=spf[m]
        P=1
        h=0
        while m%p==0:
            m//=p
            h+=1
            P*=p
        B=(P*p-1)//(p-1)
        powers.append((p,h,P,B))
        t*=B
    e=t-2*n
    if e<=0 or any(e>=t//B for p,h,P,B in powers):continue
    count+=1
    peak=max(peak,e)
    for (p,h,P,B),(q,a,Q,S) in combinations(powers,2):
        U=n//(P*Q)
        s=t//(B*S)
        L=s*p*q-2*U*(p-1)*(q-1)
        assert p<4*U and q<8*U*U and L>=1
        assert L*P*Q<s*q*Q+s*p*q*P
        assert L*P*Q<s*p*P+s*p*q*Q
        assert n<1000000*U**9
        if (h,a)!=(4,2):assert n**3<1000000**3*U**26
        if Q<=4*U*p:case='small Q'
        elif P<=4*U*q:case='small P'
        else:case='large both'
        cases[case]+=1
print('odd primitive abundant below',limit,count,'largest excess',peak,'pair tests',sum(cases.values()),cases)
# Synthetic prefix sums stress the inequalities without requiring sigma(U)=s.
from math import gcd
seen={}
for p,q in combinations([x for x in range(3,100,2) if spf[x]==x],2):
    for h in range(1,9):
        P=p**h
        B=(P*p-1)//(p-1)
        for a in range(1,8):
            Q=q**a
            S=(Q*q-1)//(q-1)
            for U in range(1,100,2):
                if gcd(U,p*q)>1:continue
                s=2*U*P*Q//(B*S)+1
                e=s*B*S-2*U*P*Q
                if e>=s*min(B,S) or s>=2*U:continue
                L=s*p*q-2*U*(p-1)*(q-1)
                assert p<4*U and q<8*U*U and L>=1
                if Q<=4*U*p:continue
                case='small P' if P<=4*U*q else 'large both'
                if case=='large both':assert max(P,Q)<4*U*p*q
                seen.setdefault(case,(U,s,p,h,q,a,e))
print('synthetic prefixes',seen)
