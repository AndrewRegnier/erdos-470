"""Single-process fresh traversal. No pilot code or saved search logs."""
from math import prod, gcd, isqrt
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
from time import process_time
from flint import fmpz
assert __debug__
def prime(x):
    return x>1 and bool(fmpz(x).is_prime())
@lru_cache(50000)
def above(x):
    z=max(3,(x+1)|1)
    while not prime(z):z+=2
    return z
def tail(last,floors):
    for floor in floors:
        last=above(max(last,floor-1))
        yield last
def saturation(ps):return prod(F(p,p-1) for p in ps)
def holes(m):
    ds=sorted({k for j in range(1,isqrt(m)+1) if m%j==0 for k in (j,m//j) if k<m})
    bits=1
    for k in reversed(ds):bits|=bits<<k
    return missing(bits,sum(ds)//2)
def missing(bits,top):
    x=(~bits)&((1<<(top+1))-1)
    while x:
        yield (x&-x).bit_length()-1
        x&=x-1
def cases():
    # signature: lane, rank, p3, p4 (or 0), signed excess
    for rank in range(3,7):
        for d in range(1,5*(7-rank)+1):
            yield ('def5',rank,0,0,-d),[(3,2),(5,2)],[11]*(rank-2)
    p=11
    while F(15,8)*saturation(tail(p-1,[p]*5))>2:
        for e in holes(225*p):
            if (p,e) in {(11,2),(11,7),(11,22),(13,2),(17,2),(17,7),(17,11),
                        (19,2),(19,7),(19,11),(23,2),(23,22),(29,2),(29,22),(31,2)}:continue
            lane='fresh22' if (p,e)==(31,22) else 'pos5'
            yield (lane,7,p,0,e),[(3,2),(5,2),(p,1)],[19,29,47,53]
        p=above(p)
    assert p==71
    p=11
    while F(7,4)*saturation(tail(p-1,[p]*5))>2:
        r=above(max(p,18))
        while True:
            sat=F(7,4)*saturation([p,r,*tail(r,[29,47,53])])
            if sat<=2:break
            x=2
            while sat*(1-F(1,3**(x+1)))<=2:x+=1
            old=(p==11 and r<=47 or p==13 and r<=31 or p==17 and r<=23 or p==19 and r==23)
            for e in holes(3**min(x,3)*7*p*r):
                if (e in (2,6) and (p,r) in [(11,19),(11,23),(13,19),(13,23),(17,19)]) or (p,r,e) in [(11,29,6),(13,19,18)]:continue
                isnew=old and (e in (2,6) or e==26 and p==11 and r>=29 or
                        e==18 and p in (13,19) or e==14 and p in (17,19))
                # Start at all 3,7 exponents consistent with 9|N.
                yield ('new7' if isnew else 'signed7',7,p,r,e),[(3,2),(7,1),(p,1),(r,1)],[29,47,53]
            r=above(r)
        p=above(p)
@lru_cache(80000)
def geom(p,a):return (p**(a+1)-1)//(p-1)
def primes(lo,hi):
    # Fully deterministic primality, bounded memory. No bitmap or prime-size ceiling.
    for p in range(lo|1,hi+1,2):
        if prime(p):yield p
def square_ok(z,e):
    return fmpz(-2*e).jacobi(z)!=-1 and all(z%p or pow(-2*e,(p-1)//2,p)!=p-1
        for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97))
def represented(box,e):
    # Positive targets here are smaller than the full integer.
    ds=[1]
    for p,a,_ in box:
        ds=[d*p**j for d in ds for j in range(a+1) if d*p**j<=e]
    b=1
    for d in ds:b|=b<<d
    return bool((b>>e)&1)
def possible_pair(n,s,U,V,q,e,square):
    assert 0<e<s
    # Test a superset of last-prime choices. No assumed primality for the endpoint.
    for b in ((2,) if square else (1,2)):
        x=q**b;S=s*geom(q,b);D=2*n*x-S
        if D<=0:continue
        J,K=(U*(q+1),V*q) if b==1 else (U*q,V*(q-1))
        gap=2*K-J
        if gap<=0:return True
        if not square and max(q+1,(S-e+D-1)//D)<=(J-1)//gap:return True
        r=(2*K-1)//gap
        if r>q and D*r>S and S*(1+r+r*r)<=2*n*x*r*r+e:return True
    return False
def solve(job,cap=None):
    key,initial,floors=job
    lane,rank,P,R,e=key
    assert rank==len(initial)+len(floors) and e
    square=bool(e%2)
    def slot(p,a):
        step=2 if square or (p==5 and lane in ('def5','pos5','fresh22')) else 1
        return p,a+(-a)%step,step
    stack=[tuple(slot(*f) for f in initial)]
    cnt=Counter();start=process_time()
    def children(box,lo,hi,n,s,u,v,fixed,k,hasfree):
        for q in primes(lo,hi):
            cnt['primes']+=1
            if cap and cnt['primes']>=cap*4:
                yield None
                return
            if fixed%q==0 and e%q:continue
            if k==1 and not hasfree and (s-e)%q:continue
            if k==2 and e>0 and not possible_pair(n,s,u,v,q,e,square):continue
            yield box+(slot(q,1),)
    while stack:
        if cap is not None and cnt['nodes']>=cap:return 'partial',dict(cnt),process_time()-start
        box=stack.pop()
        if not isinstance(box,tuple):
            try:child=next(box)
            except StopIteration:continue
            if child is None:return 'partial',dict(cnt),process_time()-start
            stack.extend((box,child));continue
        cnt['nodes']+=1
        n=prod(p**a for p,a,j in box)
        fixed=prod(geom(p,a) for p,a,j in box if not j)
        # 9+27 is available at every larger power of 3.
        if e==36 and box[0][1]>=3:
            cnt['digit36']+=1
            continue
        if e%gcd(fixed,2*n) or (fixed%4==0 and e%4!=2):continue
        # Any prime divisor of e absent from N must also be absent from sigma(N).
        if e==26 and P==11 and R>=29 and fixed%13==0:continue
        if e==22 and P>11 and lane=='fresh22' and fixed%11==0:continue
        s=u=v=1;free=[]
        for i,(p,a,j) in enumerate(box):
            z=geom(p,a);s*=z
            if j:
                u*=p;v*=p-1;free.append((p**(a+1),i))
            else:u*=z;v*=p**a
        k=rank-len(box);d=2*n-s;gap=2*v-u
        if not k and -d==e:
            if e<0 or not represented(box,e):raise ArithmeticError((key,box,n,e))
            cnt['represented']+=1
        if d<=0:
            if e>0:
                assert s>e and all(s//geom(box[i][0],box[i][1])>e for _,i in free)
            continue
        if not k:
            if not free or n*gap>max(0,-e)*v or (e>0 and gap>=0):continue
        else:
            lower=floors[-k:]
            small=list(tail(box[-1][0],lower))
            x=prod(small);y=prod(p-1 for p in small)
            if (2*v*y-u*x)*n*x>max(0,-e)*v*y:continue
            if gap>0:
                lo=max(small[0],s//d+1 if e<0 or k>1 else (s-e+d-1)//d)
                hi=1+(k*u*n+max(0,-e)*v-int(e>0))//(n*gap)
                if lo>hi:continue
                if not free or hi-lo<=(4 if k==1 else 192) or min(free)[0]>hi**(3 if k==2 else 2):
                    # Stream candidates depth first. A prime iterator is resumed after its child.
                    stack.append(children(box,lo,hi,n,s,u,v,fixed,k,bool(free)))
                    continue
        assert free
        _,i=min(free)
        p,a,j=box[i]
        if j==1 and e%gcd(2*n,fixed*(p+1)):
            j=2;a+=a%2
        stack.append(box[:i]+((p,a+j,j),)+box[i+1:])
        z=geom(p,a)
        if e%gcd(fixed*z,2*n):continue
        if square and not square_ok(z,e):continue
        stack.append(box[:i]+((p,a,0),)+box[i+1:])
    return 'complete',dict(cnt),process_time()-start
