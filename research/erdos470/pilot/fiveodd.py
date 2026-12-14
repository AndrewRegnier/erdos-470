"""Exact excess 36 under 3^2 || n, v5>=3 odd, least remaining prime >=29."""
from collections import Counter
from math import gcd,prod
from flint import fmpz

def solve():
    stats=Counter()
    def visit(f,left,start):
        stats['nodes']+=1
        n=s=u=v=fixed=1
        options=[]
        for j,(p,w,step) in enumerate(f):
            b=(w*p-1)//(p-1)
            n*=w;s*=b
            if step:
                options.append((p*w,j))
                u*=p;v*=p-1
            else:
                fixed*=b;u*=b;v*=w
        if s>=2*n:
            assert s>2*n+36 or left>0 or s!=2*n+36,(f,n)
            # Further increases add at least one other-factor divisor sum.
            assert all(s//((w*p-1)//(p-1))>36 for p,w,step in f if step)
            assert s>36
            stats['crossed']+=1
            return
        if 36%gcd(2*n,fixed):
            stats['gcd']+=1
            return
        if u*start**left<=2*v*(start-1)**left:
            stats['short']+=1
            return
        if left and u<2*v:
            hi=(2*left*v-1)//(2*v-u)
            # q first appears squared, so already its first power cannot cross.
            lo=max(start,s//(2*n-s)+1)
            if hi<lo:return
            if hi-lo<=64 or not options or (left>1 and hi-lo<3000):
                for q in range(lo|1,hi+1,2):
                    if u*q**left<=2*v*(q-1)**left:break
                    if fmpz(q).is_prime():
                        visit(f+((q,q*q,2),),left-1,q+2)
                return
        assert options
        _,j=min(options)
        p,w,step=f[j]
        for row in ((p,w,0),(p,w*p**step,step)):
            visit(f[:j]+(row,)+f[j+1:],left,start)
    for k in range(1,6):
        visit(((3,9,0),(5,5**5,4)),k,29)
        print('through',k,stats,flush=True)
    return stats
if __name__=='__main__':
    assert __debug__
    solve()

def certify():
    import sys
    from pathlib import Path
    sys.path.insert(0,str(Path(__file__).resolve().parent/'night'))
    from support_probe import seed,primes,F
    import auditfive
    w=F(82,100)
    ps=primes(110)
    k=ps.index(71)
    assert F(15,8)*prod(F(q,q-1) for q in ps[k:k+5])<2
    for p in ps[:k]:
        n,t,c,g,missing=seed([(3,2),(5,3),(p,1)])
        assert c<=t//2 and t-2*c+1>=w*n and g<=2
        assert not missing or (missing==[36] and p>=29)
        for q,base in [(3,[(5,3),(p,1)]),(5,[(3,2),(p,1)]),(p,[(3,2),(5,3)])]:
            m,T,_,G,_=seed(base)
            weights=sorted([n]+[(q*n//m)*j for j in range(1,m) if m%j==0])
            room=w*n
            for digit in weights:
                assert digit<=room,(p,q,digit,room)
                room+=digit
            assert 3*sum(weights)>=q*n
    for rank,Ds in [(3,(6,12,18)),(4,(6,12)),(5,(6,))]:
        for D in Ds:
            row=auditfive.solve(D,rank,((3,9,1),(5,125,2)),11)
            assert not row['hits']
    assert all(w*d>=4*(7-r) for r,d in [(3,24),(4,18),(5,12),(6,6)])
    print('passed',k,'seeds and all lift checks')
if __name__=='__main__':certify()
