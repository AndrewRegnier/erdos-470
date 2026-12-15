import sys,resource
from math import gcd,prod,isqrt
from bisect import bisect_right,insort
from time import process_time
resource.setrlimit(resource.RLIMIT_CPU,(int(sys.argv[1]),int(sys.argv[1])+2))
assert __debug__
def sieve(n):
    flags=bytearray(b'\1')*(n+1)
    flags[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if flags[p]:
            flags[p*p::p]=bytes((n-p*p)//p+1)
    return flags
flags=sieve(1000000)
primes=[i for i,v in enumerate(flags) if v]
def split(A,N,S,U,V,K):
    x,p=A[0]
    g=(x-1)//(p-1)
    if gcd(g,K)==1:
        yield A[1:],N,S,U//p*g,V//(p-1)*(x//p),K
    C=A[1:]
    insort(C,(x*p,p))
    yield C,N*p,S//g*(g*p+1),U,V,K

def cap(A,N,S,U,V,K):
    if S>=2*N:return 0,1
    if U<2*V:return U,V
    assert A and U!=2*V
    a,b=0,1
    for child in split(A,N,S,U,V,K):
        c,d=cap(*child)
        if c*b>a*d:a,b=c,d
    return a,b

def init(L):
    K=prod(L)
    N=S=1
    A=[]
    for p in L:
        h=p
        g=p+1
        while gcd(g,K)>1:
            h*=p
            g=g*p+1
        N*=h
        S*=g
        insort(A,(p*h,p))
    return A,N,S,K,prod(p-1 for p in L),K

def survey(T):
    L=[5,7,11,13]+T
    a,b=cap(*init(L))
    jobs=[]
    for p in primes[bisect_right(primes,L[-1]):]:
        if a*p**3<=2*b*(p-1)**3: break
        c,d=cap(*init(L+[p]))
        # c*q^2>2d*(q-1)^2 implies q<4d/(2d-c)
        end=(4*d-1)//(2*d-c)
        # Require a next prime in the table before testing the upper bound.
        if primes[bisect_right(primes,p)]<=end:
            jobs.append((p,end))
    else:raise ArithmeticError
    return jobs

prefixes=[[p,q,t] for p,q,s,e in [(17,19,23,73),(17,23,29,53),(17,29,31,43),(17,31,37,41),(19,23,29,43),(19,29,31,31)] for t in primes if s<=t<=e]
assert len(prefixes)==32
def solve(A,N,S,U,V,K):
    global full
    full+=1
    if U<=2*V:return
    if S>=2*N:
        if 2<=S-2*N<5:raise ArithmeticError(('check',N,S-2*N,K))
        return
    assert A
    for child in split(A,N,S,U,V,K):solve(*child)

def last(A,N,S,U,V,K,p):
    global boxes
    boxes+=1
    if S>=2*N:return
    if U<2*V:
        lo=max(p+1,(S-5)//(2*N-S)+1)
        hi=(2*V-1)//(2*V-U)
        if hi<lo:return
        if hi-lo<=3 or not A:
            for q in range(lo|1,hi+1,2):
                if q<len(flags) and not flags[q]:continue
                if not A and S-q*(2*N-S)>4:continue
                C=A.copy()
                insort(C,(q*q,q))
                solve(C,N*q,S*(q+1),U*q,V*(q-1),K*q)
            return
    assert A and U!=2*V
    for child in split(A,N,S,U,V,K):last(*child,p)

def segment(lo,hi):
    if hi<len(flags):
        yield from primes[bisect_right(primes,lo-1):bisect_right(primes,hi)]
        return
    assert isqrt(hi)<len(flags)
    for start in range(lo,hi+1,500000):
        end=min(hi,start+499999)
        B=bytearray(b'\1')*(end-start+1)
        for p in primes:
            if p*p>end:break
            first=max(p*p,(start+p-1)//p*p)
            B[first-start::p]=bytes((end-first)//p+1)
        for i,v in enumerate(B):
            if v:yield start+i

if sys.argv[2] in ('first','resume'):
    for i in map(int,sys.argv[3:]):
        T=prefixes[i]
        jobs=survey(T)
        trials=boxes=full=0
        print('start',i,T,len(jobs),flush=True)
        for p,end in jobs:
            if sys.argv[2]=='resume' and i==29 and p<=53:continue
            for q in segment(p+1,end):
                trials+=1
                last(*init([5,7,11,13]+T+[p,q]),q)
            print('finished',i,p,0,trials,boxes,full,round(process_time(),3),flush=True)
        print('done',i,T,0,trials,boxes,full,round(process_time(),3),flush=True)

if sys.argv[2]=='survey':
    from functools import lru_cache
    from array import array
    from itertools import accumulate
    small=array('I',accumulate(flags))
    @lru_cache(maxsize=150000)
    def phi(x,a):
        # Count 1..x coprime to the first a primes.
        if a==0 or not x:return x
        if x<=primes[a-1]:return 1
        if x<len(flags) and x<primes[a]**2:return 1+small[x]-a
        return phi(x,a-1)-phi(x//primes[a-1],a-1)
    @lru_cache(maxsize=150000)
    def pi(x):
        if x<len(flags):return small[x]
        assert isqrt(x)<len(flags)
        a=small[isqrt(isqrt(x))]
        ans=phi(x,a)-1+a
        for i in range(a,small[isqrt(x)]):
            y=x//primes[i]
            ans-=pi(y)-i
            for j in range(i,small[isqrt(y)]):
                ans-=pi(y//primes[j])-j
        return ans
    assert pi(10**9)==50847534
    assert sum(1 for _ in segment(43,2000000))==pi(2000000)-pi(42)
    total=n=0
    for i,T in enumerate(prefixes):
        jobs=survey(T)
        count=sum(pi(end)-pi(p) for p,end in jobs)
        peak=max((end,p) for p,end in jobs)
        total+=count
        n+=len(jobs)
        print(i,T,len(jobs),count,peak,flush=True)
    print('total',n,total,round(process_time(),3),flush=True)
