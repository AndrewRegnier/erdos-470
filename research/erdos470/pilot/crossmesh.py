"""Finite checks for binary subproduct transitions in crossmesh.md."""
from math import prod,isqrt,gcd
from fractions import Fraction as F
from collections import Counter
assert __debug__
def factor(n):
    p=3
    while p*p<=n:
        a=0
        while n%p==0:a+=1;n//=p
        if a:yield p,a
        p+=2
    if n>1:yield n,1
def v(ps):return prod(q**a for q,a in ps)
def s(ps):return prod((q**(a+1)-1)//(q-1) for q,a in ps)
def step(ps,accept):
    prev=1
    for mask in range(1,1<<len(ps)):
        j=(mask&-mask).bit_length()-1
        q,a=ps[j]
        w=v(ps[:j])
        R=prod(p**b for i,(p,b) in enumerate(ps) if i>j and mask>>i&1)
        A=R*q**a
        assert R*w==prev
        if accept(A):
            assert not accept(w) and not accept(R*w)
            return q,a,w,R,A
        prev=A
    raise AssertionError
def test(limit):
    c=Counter()
    for n in range(3,limit,2):
        ps=list(factor(n))
        if s(ps)<=2*n:continue
        if any(s(ps[:j]+[(q,a-1)]+ps[j+1:])>=2*(n//q) for j,(q,a) in enumerate(ps)):continue
        c['primitive']+=1
        linear=[(p,a) for p,a in ps if a==1]
        H=n//v(linear)
        if H*H>=n:continue
        p,a,w,R,A=step(linear,lambda x:(x*H)**2>=n)
        V=H*R*w
        assert a==1 and V*V<n<=(H*A)**2
        D=list(factor(V))
        assert all(V%(q**b)==0 for q,b in ps if q<p)
        assert 0<(2*V-s(D))*p<2*V*len(ps)
        assert p<=2*H*w*len(ps)
        assert (2*n+(s(ps)-2*n))%s(D)==0
        c['outer']+=1
        for num,den in [(1,3),(3,10)]:
            test=lambda x:x**den>=p**num
            if not test(v([(q,b) for q,b in D if q<p])):continue
            q,b,W,T,U=step(D,test)
            assert q<p and q<=2*W*len(ps)
            assert gcd(U,V//U)==1
            if test(q**b):c['one power']+=1
            else:
                assert U**den<p**(2*num)
                if b<=2:assert U**2<=4*len(ps)**2*p
                c['several powers']+=1
    print(c)
if __name__=='__main__':
    for i in range(1001):
        x=F(i,1000)
        assert max(F(1,2),1-2*x)+x/6>=F(13,24)
        assert min(x,1)-3*x/20<=F(17,20)
    test(200000)

def extra():
    from math import log
    assert 1.44*log(2)<1 and 1.44*log(1.44)-.44>.085
    c=Counter()
    # Exercise the inner transitions separately at larger synthetic thresholds.
    for bases in ((3,5,7,11),(3,7,19,43),(5,11,13,17)):
        for ex in range(1,6):
            ps=[(p,ex if i==2 else 1) for i,p in enumerate(bases)]
            for j in range(1,14):
                threshold=2**j
                if v(ps)<threshold:continue
                q,a,w,R,A=step(ps,lambda x:x>=threshold)
                assert R*w<threshold<=A and A==R*q**a
                c['large bit' if q**a>=threshold else 'small bit']+=1
    for n in range(3,50000,2):
        ps=list(factor(n))
        e=s(ps)-2*n
        if e<=0:continue
        h=[(p,a) for p,a in ps if a>1]
        t=[(p,a) for p,a in ps if a==1]
        for mask in range(1<<len(t)):
            V=h+[x for i,x in enumerate(t) if mask>>i&1]
            b=len(ps)-len(V)
            assert (2*n+e)%(s(V)*2**b)==0
            c['parity modulus']+=1
    print(c)
if __name__=='__main__':extra()
