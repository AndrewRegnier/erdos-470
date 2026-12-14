"""Finite controls for the factor selection and congruence in squaremesh.md."""
from math import prod,isqrt,gcd
from collections import Counter
assert __debug__
def powers(n):
    p=3
    while p*p<=n:
        if n%p==0:
            a=0
            while n%p==0:n//=p;a+=1
            yield p,a
        p+=2
    if n>1:yield n,1
def sigma(ps):return prod((p**(a+1)-1)//(p-1) for p,a in ps)
def value(ps):return prod(p**a for p,a in ps)
def check(n):
    ps=list(powers(n))
    e=sigma(ps)-2*n
    f=prod(p for p,a in ps if a%2)
    def count(u,case):
        v=value(u)
        h=sigma(u)
        g=f//gcd(f,v)
        r=isqrt(n//v//g)
        assert r*r*v*g==n and (2*v*g*r*r+e)%h==0 and e%gcd(2*v*g,h)==0
        return case
    odd=[x for x in ps if x[1]%2]
    for j in range(1,len(odd)+1):
        if value(odd[:j])**7>=n*n:return count(odd[:j],'odd')
    even=[x for x in ps if x[1]%2==0]
    for p,a in even:
        if a>=4 and p**(7*a)>=n*n:return count([(p,a)],'high')
        if a==2:
            assert (2*(n//p**2)+e*p)%(p*p+p+1)==0
            if n*n<=p**14<=n**3:return count([(p,a)],'middle')
    small=[x for x in even if x[0]**(7*x[1])<=n**3]
    if value(odd+small)**7<n*n:return 'below asymptotic threshold'
    prev=value(odd)
    for mask in range(1,1<<len(small)):
        u=odd+[x for i,x in enumerate(small) if mask>>i&1]
        if value(u)**7>=n*n:
            j=(mask&-mask).bit_length()-1
            assert prev==value(u)//value([small[j]])*value(small[:j])
            return count(u,'binary')
        prev=value(u)
    raise AssertionError
if __name__=='__main__':
    print(Counter(check(i*i) for i in range(3,5000,2)))
    print(Counter(check(i) for i in range(3,50000,2)))

def margins():
    from fractions import Fraction as F
    for j in range(1001):
        h=F(j,1000)
        theta=max(F(3,16),(3-5*h)/14)
        l=F(1,2)-theta-3*h/2
        assert 3*l/2+h<=2*theta
        assert h>F(3,40) or h+theta<=F(3,40)+F(3,16)
        assert h>F(1,3) or h+min(theta,max(0,F(1,2)-3*h/2))<=F(19,48)
    assert F(3,7)/6==F(1,14) and F(1,2)-F(1,14)==F(3,7)
    assert F(1,2)-F(5,48)==F(19,48)
    count=0
    for r in range(1,2000,2):
        s=sigma(list(powers(r)))
        d=2*r-s
        for p,q in [(3,5),(7,11),(13,17),(19,29)]:
            if gcd(p*q,r)>1:continue
            e=s*(p+1)*(q+1)-2*r*p*q
            assert (d*p-s)*(d*q-s)==2*r*s-d*e
            count+=1
    print('exponent margins passed; two-prime identities',count)
if __name__=='__main__':margins()
