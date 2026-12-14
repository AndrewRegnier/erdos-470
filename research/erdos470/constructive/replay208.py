"""Independent subtotal via divisors of the entire clipped core."""
from math import isqrt,prod
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
assert __debug__
def primes(b):
    return [p for p in range(3,b+1,2) if all(p%i for i in range(2,isqrt(p)+1))]
def folds(p,m):
    if not p:
        yield 1,[1],F(201,200),False
        return
    powers=[1,p,p*p]
    while powers[-1]*p<=m:powers.append(powers[-1]*p)
    for i in range(1,len(powers)):
        h=powers[i]
        for j in range(1,i+1):
            upper=F(sum(powers[:i+1]),h) if i+1<len(powers) else F(p,p-1)
            yield powers[j],powers[:i+1],upper,j+1<len(powers)
def verify(p,q,r,m,L):
    ps=[x for x in primes(L) if x not in (p,q,r)]
    count=0
    for boxes in product(*(folds(t,m) for t in (p,q,r))):
        Z=prod(b[0] for b in boxes)
        core=[prod(t) for t in product(*(b[1] for b in boxes))]
        low=F(sum(core),max(core))
        if low>=2:continue
        hi=prod(b[2] for b in boxes)
        digits=[d for d in core if Z%d==0]
        @lru_cache(None)
        def charge(u):
            return F(sum(max(core)//d for d in core if d*u>Z)*Z,max(core)*u)
        @lru_cache(None)
        def coeff(y):return sum(d for d in digits if d<y)
        stack=[(0,[1],F(1),charge(1))]
        while stack:
            i,div,total,cost=stack.pop()
            count+=1
            goal=(2-2*(1-cost)/(Z if r else Z*201))/hi
            if cost>=1 or low*total>=2:continue
            if (goal-total)*coeff(L+1)<1-cost and not (div==[1] and all(b[3] for b in boxes) and Z<=L and goal>=1):return None
            for j in range(i,len(ps)):
                x=ps[j]
                if (goal-total)*coeff(x)>=1-cost:break
                ds=div[:];s=total;c=cost
                h=x
                while h<=L:
                    for d in div:
                        if h*d<=L:
                            ds.append(h*d);s+=F(1,h*d);c+=charge(h*d)
                    stack.append((j+1,ds[:],s,c))
                    if s*low>=2 or c>=1:break
                    h*=x
    return count
for p,end in [(3,29),(5,19)]:
    for q in primes(end):
        if q<=p:continue
        for r in [0]+[x for x in primes(200) if x>q]:
            for m,L in [(700,200),(200000,4000)]:
                assert r or L==200
                n=verify(p,q,r,m,L)
                if n is not None:break
            assert n is not None,(p,q,r)
            print(p,q,r,m,L,n,flush=True)
print("complete")
