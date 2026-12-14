"""Periodic obstructions in the prime-square family with cofactor equation of quotient one."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, lcm, prod

PERIOD=lcm(*range(1,17))
ALL=(1<<PERIOD)-1


def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def factor(n):
    fs=[]
    p=2
    while p*p<=n:
        a=0
        while n%p==0:n//=p;a+=1
        if a:fs.append((p,a))
        p=3 if p==2 else p+2
    if n>1:fs.append((n,1))
    return fs


def pell_power(k,m):
    a,b,c,d=1,0,3,2
    while k:
        if k%2:a,b=(a*c+2*b*d)%m,(a*d+b*c)%m
        c,d=(c*c+2*d*d)%m,2*c*d%m
        k//=2
    return a,b


@lru_cache(None)
def period(m):
    if pell_power(PERIOD,m)!=(1,0):return 0
    k=PERIOD
    for p,a in factor(k):
        while k%p==0 and pell_power(k//p,m)==(1,0):k//=p
    return k if k<=2000 else 0


@lru_cache(200)
def repeat(k):
    return ALL//((1<<k)-1)


def weight_certificate(root,e):
    ds=[1]
    for p,a in root:
        ds=[d*p**j for d in ds for j in range(2*a+1) if d*p**j<=e]
    bits=1;mask=(1<<(e+1))-1
    for d in ds:bits=(bits|(bits<<d))&mask
    return bool(bits>>e&1)


def test_orbit(h,u,x,ps,root_certs):
    e=2*h+1
    # In these periodic filters p is assumed larger than the screening primes.
    states={}
    def residues(m):
        if m not in states:
            v,w=u%m,x%m
            row=[]
            for k in range(period(m)):
                row.append(((v+h)%m,w))
                v,w=(3*v+4*w)%m,(2*v+3*w)%m
            if row:assert (v,w)==(u%m,x%m)
            states[m]=row
        return states[m]
    def mask(m,predicate):
        row=residues(m)
        assert row
        return repeat(len(row))*sum(1<<i for i,(t,y) in enumerate(row) if predicate(t,y))
    active=ALL
    for l in ps:
        if period(l):
            active &= ~mask(l,lambda p,y:p==0)
            if not active:return False
    for r in ps:
        if r>31:break
        for a in range(1,4):
            m=r**(a+1)
            if not period(m):continue
            exact=mask(m,lambda p,y:y!=0 and y%(m//r)==0)
            if not active&exact:continue
            for l,b in factor((r**(2*a+1)-1)//(r-1)):
                modulus=l**b
                if not period(modulus):continue
                ok=mask(modulus,lambda p,y:(p*p-e*(p-1))%modulus==0)
                active &= ~(exact&~ok)
                if not active:return False
    divisor_masks={}
    for root in root_certs:
        events=ALL
        for r,a in root:
            m=r**a
            if m not in divisor_masks:
                divisor_masks[m]=mask(m,lambda p,y:y==0)
            events &= divisor_masks[m]
        active &= ~events
        if not active:return False
    return True


def check(E):
    ps=primes(211)[1:];ct=Counter()
    for h in range(8,(E-1)//2+1,8):
        e=2*h+1;N=h*h-1
        if any(p%8 in (3,5) and a%2 for p,a in factor(N)):
            ct['inert norm']+=1
            continue
        choices=[(p,a) for p in ps if p<=min(e,31) for a in (1,2) if period(p**a)]
        certs=[]
        for k in range(1,4):
            for root in combinations(choices,k):
                if len(set(p for p,a in root))!=k:continue
                if any(all(dict(root).get(p,0)>=a for p,a in cert) for cert in certs):continue
                if weight_certificate(root,e):certs.append(root)
        total=open_count=0
        for x in range(1,isqrt(4*N)+1,2):
            u=isqrt(N+2*x*x)
            if u*u!=N+2*x*x or 3*x>=2*u:continue
            total+=1;ct['orbits']+=1
            if test_orbit(h,u,x,ps,certs):open_count+=1
        ct['open orbits']+=open_count
        print(e,'orbits',total,'open',open_count,flush=True)
    print('complete',E,ct,flush=True)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('excess_bound',type=int)
    check(parser.parse_args().excess_bound)
