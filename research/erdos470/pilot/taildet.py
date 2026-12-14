"""Check joint residue costs and the full common divisor in the determinant."""
from fractions import Fraction as Q
from itertools import combinations,product
from collections import Counter
from math import gcd,prod,isqrt
assert __debug__
def allowed(a,M):
    v=1
    out=[]
    for j in range(1,33):
        v=(a*v+1)%M
        if gcd(v,M)==1:out.append(j)
    return out
def price(c,d,t):
    return min(c*(1+2*t),d+c*t)
for S,t,lo in [((),1,11547),((3,),1,16329),((5,),1,13731),((7,),1,12961),
               ((3,5),Q(85,100),19225),((3,7),Q(69,100),20225),
               ((3,5,7),Q(66,100),23947),((3,5,7,11),Q(67,100),26528),
               ((3,5,7,11,13),Q(66,100),29109)]:
    M=prod(S)
    classes=Counter()
    t=Q(t)
    for a in range(M):
        if gcd(a,M)!=1:continue
        c,d=allowed(a,M)[:2]
        assert all(all(sum(a**i for i in range(j+1))%r for r in S) for j in (c,d))
        for j in range(1,d):
            assert (j==c)==all(sum(a**i for i in range(j+1))%r!=0 for r in S)
        classes[c,d]+=1
    n=sum(classes.values())
    assert n==prod(r-1 for r in S)
    P=prod((c*price(c,d,t))**v for (c,d),v in classes.items())
    assert (Q(lo,10000)*(2+t)/2)**(2*n)<P
    assert (Q(lo+1,10000)*(2+t)/2)**(2*n)>P
    for c,d in classes:
        for i,j in product([0,c,*range(d,33)],repeat=2):
            assert i+j+t*(min(i,j)+i*(i==j))>=c*bool(i+j)+price(c,d,t)*bool(i*j)
    print(S,t,n,'strictly above',Q(lo,10000))
def factors(n):
    f={}
    for p in range(3,isqrt(n)+1,2):
        while n%p==0:
            n//=p
            f[p]=f.get(p,0)+1
    if n>1:f[n]=1
    return f
def sigma(f):
    return prod((p**(a+1)-1)//(p-1) for p,a in f.items())
cases=[]
for n in range(3,60001,2):
    f=factors(n)
    e=sigma(f)-2*n
    if e>0:cases.append((n,e,f))
cnt=Counter()
for (x,e,f),(y,h,g) in combinations(cases,2):
    M=prod((p**(gcd(f[p]+1,g[p]+1))-1)//(p-1) for p in f.keys()&g.keys())
    div=gcd(x,y)*M
    delta=e*y-h*x
    assert delta%div==0
    cnt['pairs']+=1
    if any(f[p]!=g[p] for p in f.keys()&g.keys()):cnt['unequal']+=1
    if not delta:print('equal ratio',x,y,e,h)
print(cnt)
# An artificial equal-repunit example verifies the index identity,
# with base 2 here only for this algebraic control.
x=2**3*5
assert sigma(factors(5))*31*5==sigma(factors(25))*15*2
assert (2**5-1)==(5**3-1)//4
print('repunit control',2*x,5*x)
