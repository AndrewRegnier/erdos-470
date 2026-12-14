"""Candidate generator for odd abundant numbers without perfect divisors.
Use an explicit bit limit for controls. Output has false positives.
"""
from math import gcd,isqrt
assert __debug__

def odd(x):
    return x//(x&-x)

def monomials(T):
    # All odd prime powers q with q*C(q)<=T. Trial sieve for small controls.
    limit=isqrt(2*T)+1
    sieve=bytearray([1])*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((limit-p*p)//p+1)
    # Sieve c on each progression c*2^b-1, skipping p equal to the tester.
    for b in range(1,T.bit_length()+1):
        cap=isqrt(2*T//(1<<b))
        live=bytearray([1])*(cap+1)
        for q in range(3,isqrt(T)+1,2):
            if not sieve[q]:continue
            start=pow(1<<b,-1,q)
            if (start<<b)-1==q:start+=q
            if start<=cap:live[start::q]=bytes((cap-start)//q+1)
        for c in range(1,cap+1,2):
            p=(c<<b)-1
            if live[c] and p>=3 and p*c<=T:yield p,p,c
    for p in range(3,isqrt(T)+1,2):
        if not sieve[p]:continue
        q=p*p
        while q<=T:
            c=odd((q*p-1)//(p-1))
            if q*c<=T:yield p,q,c
            q*=p

def products(T):
    rows=sorted(monomials(T),key=lambda z:z[1]*z[2])
    def rec(i,r,c):
        yield r,c
        for j in range(i,len(rows)):
            p,q,h=rows[j]
            if r*c*q*h>T:break
            if r%p:yield from rec(j+1,r*q,c*h)
    yield from rec(0,1,1)

def generate(T,Y,B):
    """Yield (n,route) with 1 <= n < 2^B. B bounds bit length."""
    assert T>=1 and Y>=1 and B>=2
    top=1<<B
    def complete(v,c,route):
        for j in range(2*B+1):
            a=c<<j
            G=gcd(a,v)
            if G>Y:continue
            mod=v//G
            inv=pow(a//G,-1,mod)
            for e in range(G,Y+1,G):
                u=inv*(e//G)%mod or mod
                while u<=T//c:
                    if u%2 and (a*u-e)%4==2:
                        n=(a*u-e)//2
                        if 0<n<top:yield n,route
                    u+=mod
    for R,C in products(T):
        for t in range(1,min(Y,(top-1)//R)+1):
            yield R*t,'short'
        Z=R*C
        for p in range(3,isqrt(T//Z)+1,2):
            if R%p==0:continue
            q=p
            while q*R<top:
                h=odd((p*q-1)//(p-1))
                if Z*q*h>=T and C*h<=T:
                    yield from complete(R*q,C*h,'power')
                q*=p
        cap=isqrt(4*B*B*T//Z)
        for c in range(1,min(cap,T//C)+1,2):
            for D in range(1,cap//c+1):
                for i in range(B+2):
                    w=(c<<i)+D
                    if w%4!=2:continue
                    U=w//2
                    if Z*c*U>=T:break
                    if U>=D and gcd(U,R)==1 and (2*B*U)**2*Z>=D*D*T:
                        yield from complete(R*U,C*c,'prefix')

def controls():
    B=15
    top=1<<B
    sigma=[0]*top
    for d in range(1,top,2):
        for n in range(d,top,2*d):
            sigma[n]+=d
    from collections import Counter
    from crossmesh import factor,v
    tally=Counter()
    for n in range(3,top,2):
        e=sigma[n]-2*n
        if e<1:continue
        fs=list(factor(n))
        def weight2(u):return u*odd(sigma[u])
        for T in (odd(sigma[n]),n,n+1):
            if T<odd(sigma[n]):continue
            for mask in range(1,1<<len(fs)):
                i=(mask&-mask).bit_length()-1
                p,a=fs[i]
                R=v([row for j,row in enumerate(fs) if j>i and mask>>j&1])
                if weight2(R*p**a)>=T:break
            else:raise AssertionError
            U=v(fs[:i])
            Z=weight2(R)
            assert Z*weight2(U)<T
            if Z*p*p<=T:
                tally['power']+=1
                V=R*p**a
            elif sigma[U]>2*U:
                assert n//U<=e
                tally['abundant']+=1
                continue
            else:
                D=2*U-sigma[U]
                assert 0<D<=U and D*p<2*B*U
                assert (D*odd(sigma[U]))**2*Z<=4*B*B*T
                tally['prefix' if U>1 else 'empty']+=1
                V=R*U
            c=odd(sigma[V])
            assert odd(sigma[n])%c==0 and (sigma[n]-e)%V==0
    # Force the abundant-prefix alternative with n=945*127.
    U,p=945,127
    T=weight2(U)+1
    assert sigma[U]>2*U and T<p*p and T>=odd(sigma[U]*(p+1))
    assert sigma[U]*(p+1)-2*U*p>=p
    print('actual transitions',dict(tally),'abundant control',U*p)
    for T in (2,8,15,64,99,1024,32767):
        rows=list(products(T))
        assert len(rows)==len(set(rows))
        assert set(rows)=={(v,odd(sigma[v])) for v in range(1,T+1,2) if v*odd(sigma[v])<=T}
    for T in (32,180,900):
        rows=list(products(T))
        assert len(rows)==len(set(rows))
        assert set(rows)=={(v,odd(sigma[v])) for v in range(1,T+1,2) if v*odd(sigma[v])<=T}
        Y=60
        targets={v for v in range(1,top,2) if 0<sigma[v]-2*v<=Y and odd(sigma[v])<=T}
        hits={route:set() for route in ('short','power','prefix')}
        for n,route in generate(T,Y,B):
            if n in targets:hits[route].add(n)
        assert targets==set.union(*hits.values())
        print(T,len(rows),sorted(targets),{k:len(v) for k,v in hits.items()})

if __name__=='__main__':controls()
