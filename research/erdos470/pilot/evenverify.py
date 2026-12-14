from math import prod,isqrt
from collections import Counter
from flint import fmpz
from pathlib import Path
L=720720
def inputs():
    total=Counter();jobs={}
    for line in open('evenq.log'):
        kind,*fields=line.split()
        e,j,*data=map(int,fields)
        if kind=='row':
            assert (e,j) not in total and len(data)==9
            assert sum(data)==664578-sum(j%p==0 and fmpz(p).is_prime() for p in range(3,102,2))
            total[e,j]=data[-1]
        else:
            assert kind=='hit'
            p,c,k,last=data
            assert 1<=k<=last<L and c>=1 and (c==1)==(k==last)
            assert (e,j,p) not in jobs
            jobs[e,j,p]=k
    assert set(total)=={(e,j) for e in (2,6,14,18,22,26) for j in range(1,102,2)}
    assert Counter((e,j) for e,j,p in jobs)==total
    return jobs
if __name__=='__main__':
    assert __debug__
    jobs=inputs()
    least=10**1000;cnt=Counter()
    for i in range(1,5):
        for line in open(f'lifteven{i}.log'):
            e,j,p,*ts=map(int,line.split())
            k=jobs.pop((e,j,p))
            assert len(ts)==len(set(ts)) and all(17<=t<=307 and fmpz(t).is_prime() and L%t for t in ts)
            least=min(least,2*L*prod(ts))
            a=2*k-1
            m=(j*((p**(a+1)-1)//(p-1))-e*p)//2
            assert m>0 and isqrt(m)**2==m
            fac=fmpz(m).factor()
            assert prod(int(q)**b for q,b in fac)==m and all(q.is_prime() for q,b in fac)
            assert prod((int(q)**(b+1)-1)//(int(q)-1) for q,b in fac)!=j*p**a-e*(p-1)
            cnt[e]+=1
    assert not jobs and least>10**83
    print(cnt,sum(cnt.values()),'shortest gap',least)
