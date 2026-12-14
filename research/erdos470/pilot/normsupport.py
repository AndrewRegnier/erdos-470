"""Exact finite controls for normsupport.md. No numerical Chebotarev assumption."""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,prod
assert __debug__

def gap(ps,exps):
    k=len(ps)
    actual=prod((F(p**(a+1)-1,(p-1)*p**a) for p,a in zip(ps,exps)),start=F(1))
    assert actual<=3
    events=sorted([(p,F(p,p-1)) for p in ps]+
                  [(p**(a+1),F(p**(a+1)-1,p**(a+1))) for p,a in zip(ps,exps)])
    ratio=F(1)
    for threshold,f in events:
        assert ratio.numerator%2
        assert ratio.denominator*abs(2-ratio)>=1
        if threshold>64*k*ratio.denominator:
            assert abs(actual-ratio)<F(1,2*ratio.denominator)
            return True
        before=ratio.denominator
        ratio*=f
        # Reduced denominators may lose cancellation when a new event
        # reverses an old factor; multiplying by f bounds this change.
        assert ratio.denominator<=before*threshold
    assert actual==ratio and ratio.numerator%2
    return False

counts=[0,0]
for k in range(1,5):
    for ps in combinations((3,5,7,11,13,17,19,23,101,1009),k):
        for es in product((2,4,10,40),repeat=k):
            counts[gap(ps,es)]+=1
print('gap cases',sum(counts),'early separations',counts[1])

# Formula for composition: g(h(u)) = g(zeta^b u^t).
def compose(g,h,d):
    s,k,a=g
    t,l,b=h
    return s*t,k*l%d,(k*b+t*a)%d
def project(g,d):
    s,k,a=g
    return s*k%d,s*a%d
def affine(g,h,d):
    k,a=g
    l,b=h
    return k*l%d,(a+k*b)%d
for d in (3,5,7,15,21,35,105):
    units=[k for k in range(d) if gcd(k,d)==1]
    G=list(product((-1,1),units,range(d)))
    tau=(-1,d-1,0)
    image=set()
    bad=set()
    for g in G:
        assert compose(tau,g,d)==compose(g,tau,d)
        assert project(compose(tau,g,d),d)==project(g,d)
        image.add(project(g,d))
        s,k,a=g
        if (k-s)%d==0 and gcd(a,d)==1:bad.add(project(g,d))
        for h in [tau,(1,1,1),(1,2,0),(-1,1,0)]:
            assert project(compose(g,h,d),d)==affine(project(g,d),project(h,d),d)
    assert len(image)*2==len(G) and len(bad)*d==len(image)
    assert bad=={(1,a) for a in units}
    print('d, projected group, simultaneous exclusions',d,len(image),len(bad))

def sf_table(n):
    s=list(range(n+1))
    for i in range(2,int(n**0.5)+1):
        for v in range(i*i,n+1,i*i):
            while s[v]%(i*i)==0:s[v]//=i*i
    return s
sf=sf_table(160000)
for E in (-1,3,5,7,11,13,15):
    candidates=0
    misses=[]
    for j in range((3*E+6)%8,100001,8):
        if 3*j<=E:continue
        candidates+=1
        a,b=(j+E)//2,(3*j-E)//2
        assert a%4==b%4==1
        assert (a*b-E*2+1)%8==0
        ok=abs(E)%sf[a]==0 and abs(E)%sf[b]==0
        assert ok==(abs(E)%sf[a*b]==0 if a*b<len(sf) else
                    (abs(E)%(sf[a]*sf[b]//gcd(sf[a],sf[b])**2)==0))
        if ok:misses.append(j)
    if E in (-1,3,7,11):assert not misses
    print('E, candidates, exceptions',E,candidates,misses)
for E,q in product(range(-15,26,2),range(1,32,2)):
    assert ((2+E*q)*pow(q*q+q+1,-1,8)-3*E-6)%8==0
