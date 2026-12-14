"""Exact extremal surplus search. No prime-power or distinct-prime caps."""
from math import isqrt,prod
from time import process_time
from bisect import bisect_left,bisect_right
import sys
assert __debug__
L=2000000
a=bytearray([1])*(L+1)
for d in range(2,isqrt(L)+1):
    if a[d]: a[d*d::d]=bytes((L-d*d)//d+1)
ps=[n for n in range(3,L,2) if a[n]]

def run(P,j):
    bound=10**j
    init=process_time()
    nodes=linear=higher=0
    first=bisect_left(ps,P)
    assert ps[first]==P
    best=bestN=None
    small=[]
    def record(t,E):
        nonlocal best,bestN
        assert E>0,(t,E)
        if E<P*P:small.append((t,E))
        if best is None or E<best:
            best,bestN=E,t
    def scan(n,s,i):
        nonlocal nodes,linear,higher
        nodes+=1
        assert s<2*n
        gap=2*n-s
        if n>1:
            # At all ordinary crossings within the prime table only the largest
            # prime has to be tested, since E=s-gap*p decreases strictly.
            top=min(s//gap,bound//n)
            assert top<L
            stop=bisect_right(ps,top,lo=i)
            if i<stop:
                p=ps[stop-1]
                record(n*p,s-gap*p)
                linear+=stop-i
                i=stop
        for k in range(i,len(ps)):
            p=ps[k]
            if n*p*p>bound:return
            # Saturate the tightest available distinct-prime packing.
            h=k
            x,b,c=n,s,2*n
            while h<len(ps) and x*ps[h]<=bound:
                r=ps[h]
                x*=r
                b*=r
                c*=r-1
                if b>c:break
                h+=1
            assert h<len(ps)
            if b<=c:return
            t=n*p
            u=s*(p+1)
            assert u<2*t
            while t*p<=bound:
                scan(t,u,k+1)
                t*=p
                u=p*u+s
                if u>=2*t:
                    record(t,u-2*t)
                    higher+=1
                    break
            if n==1:return
        raise AssertionError("prime table exhausted")
    scan(1,1,first)
    print('P',P,'digits',j,'nodes',nodes,'linear',linear,'higher',higher,'minE',best,'at',bestN,'cpu',process_time()-init,flush=True)
    if best is None:return
    if small:
        assert all(E==6 and t%5==0 for t,E in small),small
        print("recorded near endpoints",len(small),small[:5])
    # Recompute the extremizer, proper deletions, and simultaneous tests.
    x=bestN
    f=[]
    for p in ps:
        if p*p>x:break
        if x%p:continue
        r=1
        while x%p==0:x//=p;r*=p
        f.append((p,r))
    assert x<L*L
    if x>1:f.append((x,x))
    sig=prod((p*r-1)//(p-1) for p,r in f)
    assert sig==2*bestN+best and f[0][0]==P
    primitive=all(sig//((p*r-1)//(p-1))*((r-1)//(p-1))<2*(bestN//p) for p,r in f)
    simultaneous=all((p+2)*best<2*(bestN//r) for p,r in f)
    print('factors',f,'primitive',primitive,'simultaneous',simultaneous,'E<P',best<P,'E<2P',best<2*P,'E<P^2',best<P*P,flush=True)
if __name__=='__main__':
    for job in sys.argv[1:]:
        run(*map(int,job.split(':')))
