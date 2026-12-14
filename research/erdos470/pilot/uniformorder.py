"""Small independent controls for uniformorder.md. Standard library only."""
from math import gcd, isqrt
from collections import Counter

def primes(n):
    return [p for p in range(2,n+1) if all(p%i for i in range(2,isqrt(p)+1))]

def sf(n):
    i=2
    while i*i<=n:
        while n%(i*i)==0: n//=i*i
        i+=1
    return n

def least(n):
    return next(i for i in range(2,n+1) if n%i==0)

def orders(r,h):
    for z in range(2,r):
        if pow(z,h,r)==1 and all(pow(z,h//q,r)!=1 for q in primes(h) if h%q==0):
            yield z

def witnesses():
    tests=Counter()
    rs=primes(5000)
    largest=0
    for d,j,e in [(1,3,2),(1,1,3),(1,15,9),(3,2,2),(5,4,2),(7,6,4),
                   (15,12,18),(21,8,12),(1,5,10),(11,22,66),(35,20,30)]:
        g=gcd(j,e)
        D,J,F=sf(2*d*g),j//g,e//g
        if D==1:
            tests['degenerate']+=1
            continue
        disc=-sf(D*F)
        if disc%4!=1: disc*=4
        ban=least(D)*least(abs(disc))
        for h in range(5,52,2):
            if gcd(h,ban)>1: continue
            pending=set(range(h))
            for r in rs:
                if (r-1)%h or r<=2 or D%r==0: continue
                squares={x*x%r for x in range(r)}
                for z in orders(r,h):
                    for t in list(pending):
                        G=(pow(z,t,r)-1)*pow(z-1,-1,r)
                        if D*(J*G-F*z)%r in squares: continue
                        # Recheck the original equation directly, at a positive length.
                        assert (j*sum(z**i for i in range(t+h))-e*z)%r not in {
                            2*d*x*x%r for x in range(r)}
                        pending.remove(t)
                        tests['prime' if least(h)==h else 'composite']+=1
                        largest=max(largest,r)
                if not pending: break
            assert not pending,(d,j,e,h,pending)
    print(tests,'largest tester',largest)

def controls():
    limit=100000
    sigma=[0]*(limit+1)
    for i in range(1,limit+1):
        for n in range(i,limit+1,i): sigma[n]+=i
    counts=Counter()
    for n in range(3,limit+1,2):
        e=sigma[n]-2*n
        if e<=0: continue
        u=n
        while u>1:
            p=least(u) if u<1000 else next((q for q in range(3,isqrt(u)+1,2) if u%q==0),u)
            P=p
            while u%(P*p)==0: P*=p
            u//=P
            m=n//P
            G=(P*p-1)//(p-1)
            j,rem=divmod(2*m+e*p,G)
            assert rem==0 and sigma[m]==j*P-e*(p-1)
            d=sf(m)
            assert (j%2==1)==(d==1)
            g=gcd(j,e)
            D=sf(2*d*g)
            assert isqrt(D*(j//g*G-e//g*p))**2==D*(j//g*G-e//g*p)
            assert D>1 or e%2==0 and e!=2
            counts['odd quotient' if j%2 else 'even quotient']+=1
            if D==1: counts['D=1']+=1
    print(counts)

if __name__=='__main__':
    witnesses()
    controls()
