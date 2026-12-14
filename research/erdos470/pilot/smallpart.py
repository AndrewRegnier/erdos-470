"""Check exact gaps and interval joins for a variable small-prime part."""
from math import isqrt
assert __debug__
def divisors(n):
    low=[i for i in range(1,isqrt(n)+1) if n%i==0]
    return low+[n//i for i in reversed(low) if i*i!=n]
def sums(ds):
    a=1
    for x in ds:a|=a<<x
    return a
def gap(ds):
    total=g=0
    for v in ds:
        g=max(g,v-total)
        total+=v
    return g
def run():
    counts=[0]*3
    examples=[None]*3
    for w in range(1,100001,2):
        ds=divisors(w)[:-1]
        D=w-sum(ds)
        if D<=0:continue
        G=gap(ds)
        k=0 if G<D else 1 if G==D else 2
        counts[k]+=1
        if examples[k] is None:examples[k]=(w,D,G)
        if w<=5001:
            digits=sums(ds)
            assert G==(max(len(x)+1 for x in bin(digits)[2:].split('1')) if ds else 0)
    print('deficient odd w through 100000, strict/equal/failed',counts,examples)
    for w in (3,9,15,21,45,105,315,1155,9018009):
        ds=divisors(w)[:-1]
        print(w,w-sum(ds),gap(ds))
    # Exact Cartesian layer weights, using coprime factors.
    from math import gcd
    ok=miss=0
    for C in (45,105,225,315,525,675,945,1155):
        cd=divisors(C)[:-1]
        t=sum(cd)
        ac=sums(cd)
        if not ac>>(t//2)&1:continue
        R=t//2
        while R and ac>>(R-1)&1:R-=1
        for w in range(1,160,2):
            if gcd(w,C)>1:continue
            ds=divisors(w)
            lower=[i*j for i in ds for j in cd]
            weights=lower+[C*i for i in ds[:-1]]
            assert sorted(weights)==divisors(w*C)[:-1]
            # Check the sufficient width condition for each scaled copy.
            if any((1-2*R+t*sum(ds[:j])<i*gap(cd)) for j,i in enumerate(ds) if j):continue
            if sum(lower)-2*R+1<C*gap(ds[:-1]):
                miss+=1
                continue
            a=sums(weights)>>R
            length=sum(weights)-2*R+1
            assert a&((1<<length)-1)==(1<<length)-1
            ok+=1
    print('actual interval joins',ok,'top tests skipped for width',miss)
    assert ok>10
run()
