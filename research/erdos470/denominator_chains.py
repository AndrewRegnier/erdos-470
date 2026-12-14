"""Exclude primitive odd weird candidates with bounded reduced abundancy denominator."""
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
import argparse


@lru_cache(maxsize=80000)
def factor(n):
    result = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            a = 0
            while n % d == 0:
                a += 1
                n //= d
            result.append((d, a))
        d = 3 if d == 2 else d+2
    if n > 1:
        result.append((n,1))
    return tuple(result)


def divisors(factors, limit):
    ds = [1]
    for p,a in factors:
        old = tuple(ds)
        w = 1
        for j in range(a):
            w *= p
            ds.extend(d*w for d in old if d*w <= limit)
    return sorted(ds)


def sigma_power(p,a):
    return (p**(a+1)-1)//(p-1)


def verify(n,s,fs,k,kf,stats):
    if s <= 2*n or n//gcd(n,s) != k: return
    for p,a in fs:
        z = sigma_power(p,a)
        if (s//z)*(z-p**a) >= 2*(n//p): return
    e = s-2*n
    assert e<n
    h = e//(n//k)
    stats['primitive abundant'] += 1
    stats['largest verified candidate'] = max(stats['largest verified candidate'],n)
    if h == 1:
        assert n%e==0
        stats['one divisor']+=1
        return
    kd = divisors(kf,k)
    for i,u in enumerate(kd):
        for v in kd[i+1:]:
            if u*v>k: break
            if k%(u*v)==0 and gcd(u,v)==1 and (u+v)%h==0 and e%(u+v)==0:
                x=e//(u+v)
                assert n%(x*u)==0 and n%(x*v)==0
                stats['two divisors']+=1
                return
    ds = divisors(fs,e)
    def represents(i,x):
        if not x: return True
        while i:
            j=bisect_right(ds,x,0,i)-1
            if j<0:return False
            if represents(j,x-ds[j]): return True
            i=j
        return False
    if not represents(len(ds),e):
        raise ArithmeticError(('odd weird',n,fs,k,e))
    stats['subset sums']+=1


def search(limit, lower=3):
    stats=Counter()
    for k in range(max(3,lower)|1,limit+1,2):
        kf=factor(k)
        if len(kf)<2:continue
        roots=dict(kf)
        root_order=tuple(sorted(roots,reverse=True))
        max_exp={}
        def cap(q):
            if q not in max_exp:
                w=1
                a=0
                while w*q<k:
                    a+=1
                    w*=q
                max_exp[q]=a
            return max_exp[q]
        selected={}
        def visit(n,s,s_factors,largest,root_index):
            if s>=2*n:
                if root_index==len(root_order):
                    fs=tuple((p,a) for p,a in selected.items() if a)
                    verify(n,s,fs,k,kf,stats)
                return
            # If A=2k+h, then s|A*g. For every prime q we know an upper
            # bound on v_q(g), since all exact powers of n must be < k.
            least_multiple=1
            options=[]
            for q,b in s_factors.items():
                available=0 if q==2 else selected.get(q,max_exp.get(q,-1))
                if available==-1:
                    available=cap(q)
                available-=roots.get(q,0)
                if b>available:
                    if q in roots:return
                    least_multiple*=q**(b-available)
                if q!=2 and q<k and q not in selected and q not in roots:
                    options.append(q)
            last=2*k+(2*k-1)//largest
            first=(2*k//least_multiple+1)*least_multiple
            if first>last:return
            if first+8*least_multiple>last and not any(
                    gcd(A,k)==1 for A in range(first,last+1,least_multiple)):return
            if root_index<len(root_order):
                q=root_order[root_index]
                next_index=root_index+1
                start=roots[q]
            elif options:
                q=max(options)
                next_index=root_index
                selected[q]=0
                visit(n,s,s_factors,largest,root_index)
                del selected[q]
                start=1
            else:
                return
            for a in range(start,cap(q)+1):
                selected[q]=a
                w=q**a
                z=sigma_power(q,a)
                fs=s_factors.copy()
                for t,b in factor(z):
                    fs[t]=fs.get(t,0)+b
                visit(n*w,s*z,fs,max(w,largest),next_index)
            selected.pop(q,None)
        visit(1,1,{},1,0)
    return stats


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bound',type=int,nargs='?',default=255)
    parser.add_argument('--from',dest='lower',type=int,default=3)
    args=parser.parse_args()
    if not __debug__: raise RuntimeError('Assertions must be enabled')
    print('range',args.lower,args.bound,dict(search(args.bound,args.lower)),flush=True)
