"""Integer-only controls for pell195.md. Run with assertions enabled."""
from math import gcd, isqrt
assert __debug__
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def mul(x,y,D,r):
    a,b=x
    u,v=y
    return (a*u+D*b*v)%r,(a*v+b*u)%r
def power(x,n,D,r):
    z=(1,0)
    while n:
        if n&1:z=mul(z,x,D,r)
        x=mul(x,x,D,r)
        n//=2
    return z
def cycle(j,unit,seed,mods):
    D=2*j
    live=set(range(60))
    for r in mods:
        rows=[]
        x,y=seed
        for i in range(60):
            q,rem=divmod(x-(j+1)//2,j)
            if not rem:
                if r==24:ok=q%24 in (5,23) and gcd(y,6)==1
                else:ok=q%r and (2*q*q*y*y-3)%r and (r%8 in (1,7) or (2*q*q*y*y-1)%r)
                if ok:rows.append(i)
            x,y=mul((x,y),unit,D,j*r)
        assert (x-seed[0])%(j*r)==0 and (y-seed[1])%r==0
        live.intersection_update(rows)
        if not live:break
    return sorted(live)
units={99:(197,14),195:(79,4),243:(485,22),339:(677,26),
       483:(57499,1850),579:(1157,34),723:(1445,38)}
for j,unit in units.items():
    D=2*j
    N=(j-1)*(3*j+1)//4
    A,B=unit
    assert A*A-D*B*B==1
    for q in range(5,32):
        if prime(q) and q%24 in (5,23):
            v=(j*(q*q+q+1)+q)//2
            assert isqrt(v)**2!=v
    Y=isqrt(N*(A+1)//(2*D))
    seeds=[]
    for y in range(1,Y+1):
        c=D*y*y-N
        if c<0 or isqrt(c)**2!=c:continue
        for x in set((isqrt(c),-isqrt(c))):
            if all((x*m-(j+1)//2)%j for m in [1,A]):continue
            seeds.append((x,y))
    print(j,Y,seeds)
    if j==195:
        assert set(seeds)=={(137,11),(-1033,53)}
        for s in seeds:
            rows=cycle(j,unit,s,[24,5,11,19,31])
            assert rows==([13] if s==(137,11) else [])
            print('allowed mod 60',s,rows)
    elif j==483:assert not seeds
    else:
        t=isqrt((j-1)//2)
        assert j==2*t*t+1 and prime(t)
        for x,y in seeds:
            if y==t:
                assert x%t==0 and B%t==0 and A%(t*t)==1
                u=t*t+t+1
                assert any(prime(r) and u%r==0 and r%8 in (3,5) for r in range(3,u+1))
            else:assert j==579 and not cycle(j,unit,(x,y),[24,5])
for j in range(99,387,24):
    if j in units:continue
    N=(j-1)*(3*j+1)//4
    r=next(r for r in range(3,N+1,2) if N%r==0 and prime(r) and N%(r*r) and pow(2*j,(r-1)//2,r)==r-1)
    print('obstructed',j,r)
D=390
seed=(137,11)
U=(79,4)
def pair(i,r):
    return mul(seed,power(U,i,D,r),D,r)
assert pair(13,109)[1]==0 and power(U,60,D,109)==(1,0)
W=(109**17-1)//108
fac=[2]*4+[5,11,13,17,41,97,109,457,1721441,6041730265889]
v=1
for r in fac:
    assert prime(r)
    v*=r
assert v==W-1
for r in set(fac):
    a=next(a for a in range(2,100) if pow(a,W-1,W)==1 and gcd(W,pow(a,(W-1)//r,W)-1)==1)
print('Lucas certificate passed',W)
for h,r in [(3,3),(19,1787),(41,83),(43,173)]:
    assert prime(r) and r%8 in (3,5) and (109**h-1)//108%r==0
for h,r in [(11,9967),(17,W)]:
    assert (prime(r) if h==11 else r==W) and (109**h-1)//108%r==0
    s=pow(D,(r-1)//2,r)
    assert s in (1,r-1)
    k=r-(1 if s==1 else -1)
    assert k%6==0 and power(U,k,D,r)==(1,0)
    target=power(pair(13,r),k//6,D,r)
    # Roots by a direct modular square-root routine using p-1=odd*2^e.
    def root(c):
        b=r-1
        while b%2==0:b//=2
        z=next(a for a in range(2,100) if pow(a,(r-1)//2,r)==r-1)
        x=pow(c,(b+1)//2,r)
        for _ in range((r-1)//b):
            if x*x%r==c%r:return x
            x=x*pow(z,b,r)%r
        raise ValueError(c)
    a=root(781)
    for u in (a,-a):
        q=(u-1)*pow(390,-1,r)%r
        assert (195*q*q+q-1)%r==0
        x=(195*q+98)%r
        b=root((195*(q*q+q+1)+q)*pow(2,-1,r)%r)
        for y in (b,-b):
            assert power((x,y),k//6,D,r)!=target
    print('excluded length',h,'mod',r)
# Jacobi via reciprocity: 781=11*71, 781≡1 mod 4
v=(109**59-1)//108
assert pow(v,5,11) in (1,10) and pow(v,35,71) in (1,70)
assert (pow(v,5,11)==1)!=(pow(v,35,71)==1)
assert all(h in (3,11,17,19,41,43,59) for h in range(3,67,2) if prime(h) and h%8 in (1,3))
i,L=13,60
for e in range(1,34):
    r=109**e
    assert pair(i,r)[1]==0 and power(U,L,D,r)==(1,0)
    print(e,i,L,min(i,L-i)) if e in (1,2,5,10,33) else None
    if e==33:break
    R=r*109
    step=power(U,L,D,R)
    assert power(step,109,D,R)==(1,0)
    good=[i+a*L for a in range(109) if pair(i+a*L,R)[1]==0]
    assert len(good)==1
    i,L=good[0],109*L
assert min(i,L-i)>10**64
