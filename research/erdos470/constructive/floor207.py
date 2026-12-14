from math import isqrt
def prime(n):
    return n>1 and all(n%t for t in range(2,isqrt(n)+1))
def div(c):
    a=[t for t in range(1,isqrt(c)+1) if c%t==0]
    return a+[c//t for t in reversed(a) if t*t!=c]
counts=[0]*8;seen=set()
for c in range(3,300000,2):
    ds=div(c);s=sum(ds);d=2*c-s
    if d<=0:continue
    r=0
    for t in ds:
        if t>r+d:break
        r+=t
    if r<s:continue
    q,e=divmod(s,d)
    if q<3:continue
    b=1
    for t in ds:
        if t>max(e,q):break
        b|=b<<t
    def test(j,a,x):
        counts[j]+=1
        if j not in seen:print(j,c,a,x,q,d,flush=True);seen.add(j)
    test(0,q,e)
    if not (b>>e)&1:
        test(1,q,e)
        if q%2 and prime(q) and c%q:test(2,q,e)
        if q%2 and prime(q) and c%q and e<q:test(3,q,e)
    for a in range((s//(d+1))+1,(s-1)//d+1):
        if a%2 and prime(a) and c%a:
            x=s-a*d
            assert 0<x<a
            test(4,a,x)
            if a!=q:test(5,a,x)
            if not (b>>x)&1:test(6,a,x)
            if a!=q and e and c%q and prime(q):test(7,a,x)
print(counts)
