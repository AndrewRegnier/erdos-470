"""Enumerate odd squarefree m with D(m)=h as specified by P:h:digits."""
from bisect import bisect_left, bisect_right
from math import gcd,prod,isqrt
from time import process_time
import sys
assert __debug__
L=2_000_000
a=bytearray([1])*(L+1)
for d in range(2,isqrt(L)+1):
    if a[d]: a[d*d::d]=bytes((L-d*d)//d+1)
primes=[n for n in range(3,L,2) if a[n]]
def prime(q):
    if q<L:return a[q]
    for r in primes:
        if r*r>q:return True
        if q%r==0:return False
    raise RuntimeError('increase sieve')
def run(P,h,digits):
    start=process_time()
    U=10**digits
    assert prime(P) and P%2==1
    hits=[]; nodes=0; tests=0
    def scan(c,s,fs,i):
        nonlocal nodes,tests
        nodes+=1
        D=2*c-s
        assert D>0 and h%gcd(c,s)==0
        q,r=divmod(s+h,D)
        if r==0 and q>fs[-1] and q%2==1 and c*q<=U:
            tests+=1
            if prime(q):
                assert 2*c*q-s*(q+1)==h
                hits.append((c*q,fs+(q,)))
        # Any nonterminal child is deficient.
        i=bisect_right(primes,s//D,lo=i)
        if i==len(primes) and c*L*L>=U:return
        for k in range(i,len(primes)):
            p=primes[k]
            if c*p*p>=U:return
            # Necessary for eventual common factors. A prime of c dividing
            # h may enter the gcd at a later step.
            if h%gcd(c,p+1) or (s%p==0 and h%p):continue
            x,b=c,s
            for j in range(k,len(primes)):
                z=primes[j]
                if h%gcd(c,z+1):continue
                if x*z>U:return
                x*=z;b*=z+1
                if 2*x-b<=h:break
            else:raise RuntimeError('packing exhausted')
            scan(c*p,s*(p+1),fs+(p,),k+1)
        raise RuntimeError('sieve exhausted')
    if P-1==h:hits.append((P,(P,)))
    scan(P,P+1,(P,),bisect_right(primes,P))
    for n,fs in sorted(hits):
        assert prod(fs)==n and n<=U and prod(p+1 for p in fs)==2*n-h
        print('hit',h,n,fs)
    print(P,h,digits,'nodes',nodes,'tests',tests,'hits',len(hits),'cpu',round(process_time()-start,4),flush=True)
for item in sys.argv[1:]:
    run(*map(int,item.split(':')))
# A separate size-unrestricted rank exclusion for D=2.
def rank(R):
    nodes=0; tests=0
    start=process_time()
    def rec(c,s,i,fs):
        nonlocal nodes,tests
        nodes+=1
        D=2*c-s
        assert D>=2 and gcd(c,s)==1
        q,r=divmod(s+2,D)
        if r==0 and q>fs[-1] and q%2==1 and prime(q):
            raise AssertionError((fs,q))
        if len(fs)+1==R:return
        i=bisect_right(primes,s//D,lo=i)
        for k in range(i,len(primes)):
            p=primes[k]
            if gcd(c,p+1)>1:continue
            x,b=c,s
            left=R-len(fs)
            for j in range(k,len(primes)):
                z=primes[j]
                if gcd(c,z+1)>1:continue
                x*=z;b*=z+1;left-=1
                if 2*x-b<=2:break
                if not left:return
            else:raise RuntimeError('rank table')
            rec(c*p,s*(p+1),k+1,fs+(p,))
        y=max(L,s//D+1)
        assert s*(y+1)**(R-len(fs))<(2*c-2)*y**(R-len(fs)), (fs,y)
    for i,p in enumerate(primes):
        if (p+1)**R < (2*p-2)*p**(R-1):break
        rec(p,p+1,i+1,(p,))
    else:raise RuntimeError('rank start')
    print('rank',R,'nodes',nodes,'cpu',round(process_time()-start,4),flush=True)
import os
if os.getenv('RANK'): rank(int(os.getenv('RANK')))
