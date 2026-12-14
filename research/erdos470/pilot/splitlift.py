"""Exact divisor witnesses for the residue elimination in splitlift.md."""
from math import prod,isqrt
assert __debug__
m=315
digits=[i for i in range(1,m) if m%i==0]
S={0:()}
for d in digits:
    S.update({y+d:z+(d,) for y,z in S.items()})
R=3
T=sum(digits)
assert all(y in S for y in range(R,T-R+1))
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def gap(r,q,L):
    residues=sorted(r*i%q for i in range(L))
    return max(b-a for a,b in zip(residues,residues[1:]+[q]))

def solve(e,r,q,lo,L):
    assert gap(r,q,L)<=L
    for b in range(lo,lo+L):
        a=R+(e-r*b-R)%q
        if a<R+L:return a,b
    raise AssertionError

def sigma(n):
    v=1
    for p in range(2,isqrt(n)+1):
        if n%p:continue
        power=1
        while n%p==0:n//=p;power*=p
        v*=(p*power-1)//(p-1)
    return v*(n+1 if n>1 else 1)

def certify(tail,r,L):
    s=tail[-1]
    n=m*prod(tail)
    e=(m+T)*prod(p+1 for p in tail)-2*n
    if not 0<e<2*n//s:return
    total=e;factor=1;w=[]
    def use(a,b):
        w.extend(factor*d for d in S[a])
        w.extend(factor*r*d for d in S[b])
    for q in tail:
        if q in (r,s):continue
        a,b=solve(e,r,q,R,L)
        use(a,b)
        e=(e-a-r*b)//q
        factor*=q
    shifted=2*e>3*m*r
    if shifted:
        e-=m*r
        w.append(factor*m*r)
    lo=e//(2*r)-L//2
    if lo<R or lo+L-1>T-R:return
    a,b=solve(e,r,s,lo,L)
    c=(e-a-r*b)//s
    if c<R or c>T-R:return
    use(a,b)
    w.extend(factor*s*d for d in S[c])
    assert sum(w)==total and all(0<d<n and n%d==0 for d in w) and len(set(w))==len(w)
    for p in (3,5,7):
        assert sigma(m//p)*prod(q+1 for q in tail)<2*(n//p)
    for p in tail:assert (m+T)*prod(q+1 for q in tail if p!=q)<2*(n//p)
    return n,total,len(w),shifted
if __name__=='__main__':
    primes=[p for p in range(503,991) if prime(p)]
    seen=set();count=0
    for k in range(5,11):
        for i in range(len(primes)-k+1):
            tail=primes[i:i+k]
            for r in tail[:-1]:
                L=next((l for l in range(30,141,5) if all(gap(r,q,l)<=l for q in tail if q!=r)),None)
                if L is None:continue
                hit=certify(tail,r,L)
                if hit:
                    count+=1
                    if hit[-1] not in seen:print('tail',tail,'r',r,'L',L,'N, excess, terms, shift',hit)
                    seen.add(hit[-1])
    print('verified choices',count)
    assert seen=={False,True}

def constants():
    from fractions import Fraction as F
    B=F(91,100)
    A=F(37,100)
    rate=F(1043,1000)
    lo,hi=F(73,100),F(137,100)
    assert min((lo+1/lo)/2,(hi+1/hi)/2)>rate
    assert F(5,4)>rate and lo*(F(5,2)-B)>rate
    assert min(3*A,2-B,F(109,100),2*B)>rate**2
    assert 2*(2*B+B/2-(1+F(6,10)+1-B))>rate**2
    assert 4*(B/2)/(2*A)>rate**2 and (1+B/2)/A<5
    assert 1-F(71,100)<F(3,10) and 1-F(3,10)<F(71,100)
    assert F(909,1000)+B-F(109,100)>F(71,100)
    print('rate and residue margins passed')
if __name__=='__main__': constants()
