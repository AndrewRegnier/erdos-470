from math import isqrt
def divisors(n):
    d=[i for i in range(1,isqrt(n)+1) if n%i==0]
    return d+[n//i for i in d[::-1] if i*i<n]
def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def gap(ds):
    s=g=0
    for d in ds:g=max(g,d-s);s+=d
    return g
hits=0;top=(0,);trials=0
for c in range(3,60001,2):
    ds=divisors(c)
    s=sum(ds);d=2*c-s
    if d<=0:continue
    g=gap(ds[:-1])
    if g>d:continue
    if g/d>top[0]:
        top=(g/d,c,d,g)
        print('gap',top,flush=True)
    b=0
    for a in range(3,(s-1)//d+1,2):
        if c%a==0 or not prime(a):continue
        if not b:
            b=1
            for t in ds:b|=b<<t
        trials+=1;e=s-a*d
        if b>>e&1:continue
        y=next((i for i in range(1,e//a+1) if b>>i&1 and b>>(e-a*i)&1),None)
        assert y is not None,(c,a,e)
        if hits<6:print('miss',c,a,e,d,y,ds,flush=True)
        hits+=1
print('complete',trials,hits)
