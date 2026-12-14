"""Test two primes just beyond the deficient pole, at every divisor."""
from math import log,lcm,isqrt
def prime(t):
    assert t<2**64
    if t%2==0:return t==2
    s=0;d=t-1
    while d%2==0:s+=1;d//=2
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%t==0:continue
        x=pow(a,d,t)
        if x==1 or x==t-1:continue
        for _ in range(s-1):
            x=x*x%t
            if x==t-1:break
        else:return False
    return True
def nxt(t):
    t+=1+t%2
    while not prime(t):t+=2
    return t
for seed in (315,495,1155,3003,3465,4095,5005,5985,6435,8085,8925,9555,10395):
    ds=[i for i in range(1,seed+1) if seed%i==0]
    c=seed
    for step in range(12):
        d=2*c-sum(ds)
        if not 0<d<c//2:break
        x=2*c//d
        if x>10**15:break
        best=None;trials=0;visits=0
        p=2*x
        for i in range(64):
            p=nxt(p)
            if c%p==0:continue
            q=nxt(sum(ds)*(p+1)//(d*(p+1)-2*c))
            if q==p or c%q==0 or q*2<p:continue
            n=c*p*q;D=2*n-sum(ds)*(p+1)*(q+1)
            assert D>0
            trials+=1
            div=sorted(t*y for t in ds for y in (1,p,q,p*q))
            rem=2*n;r=1
            for k in div:
                rem-=n//k;r=lcm(r,k)
                if k==1:continue
                visits+=1
                deficit=rem-n//k
                if deficit<=0:raise ArithmeticError((c,p,q,k,deficit))
                if r==n:
                    val=(deficit*k,n)
                    if best is None or val[0]*best[1]<val[1]*best[0]:
                        best=(*val,p,q,k)
        if best:
            u,n,p,q,k=best
            print(seed,step,trials,visits,c,p,q,k,'theta',round(log(n)/log(k),6),'scaled',round(u/n,8),flush=True)
        t=nxt(x+1)
        while c%t==0:t=nxt(t)
        ds=sorted(ds+[v*t for v in ds]);c*=t
print('complete')
