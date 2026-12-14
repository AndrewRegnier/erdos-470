"""Check the replacement inequality by exact arithmetic on odd integers."""
from fractions import Fraction as F
assert __debug__
limit=100001
divs=[[] for _ in range(limit)]
for d in range(1,limit,2):
    for n in range(d,limit,2*d):divs[n].append(d)
def val(n,p):
    a=0
    while n%p==0:n//=p;a+=1
    return a
def mesh(d):
    return max((F(y,x) for x,y in zip(divs[d],divs[d][1:])),default=F(1))
cases=paid=positive=0
for n in range(3,limit,2):
    D=2*n-sum(divs[n])
    assert all(n%d==0 for d in divs[n])
    lower=0
    for d in divs[n][:-1]:
        gap=d-lower
        lower+=d
        if gap<=0:continue
        positive+=1
        bases=[p for p in divs[n//d] if len(divs[p])==2]
        rho=mesh(d)
        good=[]
        late=[]
        for p in bases:
            b=val(d,p)
            P=p**(b+1)
            if P>d:late.append(p);continue
            if p<=2*rho:break
            u=d//p**b
            assert mesh(u)<=rho*p**b
            t=next(x for x in divs[u] if x>p)
            assert t<=rho*P
            good.append(d*p//t)
        else:
            assert len(set(good))==len(good)
            assert all(x<d and n%x==0 and d%x for x in good)
            assert gap<F(D*d,n)*F(sum(divs[d])*n,d*sum(divs[n]))+2*len(late)
            paid+=len(good)
            cases+=1
print('positive cuts',positive,'mesh comparisons',cases,'replacement divisors',paid)
# Floor and necessity checks in parameter models (not assumed realizable).
tests=accepted=0
for B in range(3,150,2):
    for D in range(1,B):
        S=2*B-D
        for q in range(S//D+1,S//D+6):
            Fq=D*q-S
            for d in range(1,B):
                for g in {D-1,D,D+1}:
                    if not 0<g<=d:continue
                    s=((2*B-d)*q)//Fq
                    E=S*(q+1)-Fq*s
                    ok=(d-g)*q+S<E<d*q
                    if g==D:assert ok==bool((2*B-d)*q%Fq)
                    if ok and s>E:
                        assert g>=D
                        accepted+=1
                    tests+=1
print('interval models',tests,'accepted parameters',accepted)
