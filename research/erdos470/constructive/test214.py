"""Exhaust all first nondeficient prefixes, sorted by prime and exponents.
Serial, no modules outside Python stdlib. Run with assertions enabled."""
from math import isqrt
from time import process_time
import sys
assert __debug__
limit = 2000000
sieve=bytearray([1])*(limit+1)
for p in range(2,isqrt(limit)+1):
    if sieve[p]:
        sieve[p*p::p]=bytes((limit-p*p)//p+1)
primes=[p for p in range(5,limit+1,2) if sieve[p]]

def run(P, digits):
    begin=process_time()
    U=10**digits
    least=primes.index(P)
    hits=nodes=rigid=0
    best=best2=best3=sample=None
    def search(n,s,start,fs):
        nonlocal hits,nodes,rigid,best,best2,best3,sample
        nodes+=1
        for j in range(start,len(primes)):
            if not fs and j!=least:
                return
            k=j
            u,v=n,s
            d=2*n
            while k<len(primes) and u*primes[k]<=U:
                q=primes[k]
                u*=q
                v*=q
                d*=q-1
                if v>d: break
                k+=1
            assert k<len(primes)
            if v<=d: return
            p=primes[j]
            t=p
            a=1
            sig=p+1
            while n*t<=U:
                m=n*t
                S=s*sig
                E=S-2*m
                f=fs+((p,a,t),)
                if E<0:
                    search(m,S,j+1,f)
                else:
                    assert E>0 and E>=P*P and E*E>=p,(m,E,f)
                    hits+=1
                    if best is None or E<best[0]: best=E,m,f
                    if best2 is None or E*E*best2[1]<p*best2[0]**2: best2=E,p,m,f
                    if best3 is None or E*best3[1]<m*best3[0]: best3=E,m,f
                    if all((q+2)*E<2*(m//r) for q,b,r in f):
                        rigid+=1
                        if sample is None or E<sample[0]:
                            for q,b,r in f:
                                C=m//r
                                A=S//((q*r-1)//(q-1))
                                D=2*C-A
                                assert D>E and ((A if b==1 else 2*C)//D)==q
                            sample=E,m,f
                    break
                t*=p
                a+=1
                sig+=t
        raise AssertionError(('extend prime table',n,s,start,fs))
    search(1,1,least,())
    print('P',P,'digits',digits,'nodes',nodes,'hits',hits,'rigid',rigid,'cpu',process_time()-begin)
    print('min E',best,'min E^2/Q',best2,'min E/N',best3,'min rigid E',sample,flush=True)

for job in sys.argv[1:]:
    run(*map(int,job.split(':')))
