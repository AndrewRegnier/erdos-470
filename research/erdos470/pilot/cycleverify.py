"""Check all first-stage and period-lift logs and exact small representatives."""
from math import prod,isqrt
from collections import Counter
from flint import fmpz
from pathlib import Path
import sys
L=720720
def replay(names,proof,targets):
    wanted={(e,j) for e in targets for j in range(1,102,2)}
    rows={};jobs={};n=0
    for name in names:
        for line in Path(name+'.log').read_text().splitlines():
            kind,*fields=line.split()
            e,j,*data=map(int,fields)
            if kind=='row':
                assert (e,j) not in rows and len(data)==9
                assert sum(data)==664578-sum(j%p==0 and fmpz(p).is_prime() for p in range(3,102,2))
                rows[e,j]=data[-1];n+=sum(data)
            else:
                assert kind=='hit'
                p,c,k,last=data
                assert 0<=k<=last<L and c>=1 and (c==1)==(k==last)
                assert 3<=p<=10**7 and (e,j,p) not in jobs and j%p and fmpz(p).is_prime()
                jobs[e,j,p]=k
    assert set(rows)==wanted and Counter((e,j) for e,j,p in jobs)==Counter(rows)
    total=len(jobs);least=10**1000;cnt=Counter();answers=[]
    for line in Path(proof+'.log').read_text().splitlines():
        words=line.split()
        e,j,p=map(int,words[:3])
        first=jobs.pop((e,j,p))
        assert ":"+str(first) in words
        if '?' in line:
            from cycles import forced
            for w in words[3:]:
                if w.startswith('?'):
                    k=int(w[1:])-L//2
                    assert 0<=k<=16 and ':'+str(k) in words
                    a=2*k-1+e%2
                    assert a>=0
                    ts=[t for t in range(17,300) if fmpz(t).is_prime() and forced(p,e,j,a,t)]
                    least=min(least,L*prod(ts))
                    assert L*prod(ts)>10**83
            line=' '.join(w for w in words if not w.startswith('?'))
        for branch in line.split(' :')[1:]:
            k,*ts=map(int,branch.split())
            assert 0<=k<=16 and len(ts)==len(set(ts)) and all(17<=t<=307 and fmpz(t).is_prime() and L%t for t in ts)
            least=min(least,2*L*prod(ts))
            a=2*k-1+e%2
            cnt[e]+=1
            if a<1:continue
            y=j*((p**(a+1)-1)//(p-1))-e*p
            if y<=0 or y%2 or isqrt(y//2)**2!=y//2:continue
            m=y//2
            if m%p==0:continue
            fac=fmpz(m).factor()
            assert prod(int(q)**b for q,b in fac)==m and all(q.is_prime() for q,b in fac)
            if prod((int(q)**(b+1)-1)//(int(q)-1) for q,b in fac)==j*p**a-e*(p-1):
                answers.append((e,j,p,a,m,m*p**a))
    assert not jobs and least>10**83
    print(n,total,cnt,'shortest gap',least,'solutions',answers)
    return answers
if __name__=='__main__':
    assert __debug__
    base={2,6,7,11,14,18,22,26}
    assert not replay(['universalq','evenq'],'cyclebase',base)
    if len(sys.argv)>1:
        assert not replay(['oddextra','oddextra2','evenextra'],'cycleextra',set(range(1,27))-base)
