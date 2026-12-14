"""Exact squarefree odd E<Q search, including equality and off-floor counts."""
from math import isqrt, prod
from bisect import bisect_left,bisect_right
from time import process_time
import sys
assert __debug__
L=5000000
a=bytearray([1])*(L+1)
for d in range(2,isqrt(L)+1):
    if a[d]:
        a[d*d::d]=bytes((L-d*d)//d+1)
ps=[n for n in range(3,L,2) if a[n]]
def run(P,digits):
    U=10**digits
    nodes=allcross=good=equal=off=offeven=0
    records={}
    start=process_time()
    def scan(c,s,i,fs):
        nonlocal nodes,allcross,good,equal,off,offeven
        nodes+=1
        D=2*c-s
        assert D>0
        end=min(U//c,s//D)
        assert end<L,(end,c)
        j=bisect_right(ps,end,lo=i)
        allcross+=j-i
        assert j==i or s>ps[j-1]*D
        z=bisect_right(ps,s//(D+1),lo=i,hi=j)
        for q in ps[z:j]:
            e=s-q*D
            n=c*q
            assert 0<e<q and n<=U
            f=fs+(q,)
            F=2*c//D
            assert F==q+1+e//D
            floor=size=True
            for p in f:
                t=n//p
                h=2*t-s*(q+1)//(p+1)
                assert 2*t==(p+1)*h+e and h>0
                assert p==q or ((p+2)*e<2*t and 2*t//h==p+1)
                floor &= 2*t//h==p+1
                size &= (p+2)*e<2*t
            assert floor==size==(e<D)==(q*(q+2)*e<2*n)
            assert q*(q+2)*e<=2*n or not size
            ds=[1]
            for p in fs:
                ds+=[p*x for x in ds if p*x<=e]
            bits=1
            mask=(1<<(e+1))-1
            for x in sorted(ds):
                bits=(bits | (bits<<x))&mask
                if bits>>e:break
            assert bits>>e, (n,f,e)
            if e<D: tag='pass';good+=1
            elif e==D: tag='equal';equal+=1
            else:
                tag='off'
                off+=1
                if F%2==0:
                    tag='off-even'
                    offeven+=1
            rec=(n,f,e,D,F)
            if tag not in records or n<records[tag][0]:
                records[tag]=rec
        for k in range(j,len(ps)):
            p=ps[k]
            if c*p*p>=U:return
            x,b,h=c,s,2*c
            for r in range(k,len(ps)):
                z=ps[r]
                if x*z>U:return
                x*=z;b*=z+1;h*=z
                if b>=h:break
            else:raise RuntimeError("table exhausted")
            scan(c*p,s*(p+1),k+1,fs+(p,))
        raise RuntimeError("table exhausted")
    i=bisect_left(ps,P)
    assert ps[i]==P
    scan(P,P+1,i+1,(P,))
    print('P',P,'through 10^',digits,'cpu',round(process_time()-start,3),'nodes',nodes,'crossings',allcross,'pass',good,'equal',equal,'off',off,'of which off-even',offeven,flush=True)
    for k,(n,qs,e,d,F) in sorted(records.items()):
        ds=[1]
        for p in qs:
            ds+=[p*x for x in ds if p*x<=e]
        sums={0:()}
        for x in sorted(ds):
            for t,ids in list(sums.items()):
                if t+x<=e:sums[t+x]=ids+(x,)
            if e in sums:break
        print(k,'min n',n,qs,'E',e,'D',d,'F',F,'witness',sums.get(e),flush=True)
for item in sys.argv[1:]:
    run(*map(int,item.split(':')))
