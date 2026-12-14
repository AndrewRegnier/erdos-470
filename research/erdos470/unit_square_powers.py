"""Unbounded fresh prime-power extension of the unit-quotient square search."""
from collections import Counter
from math import gcd,isqrt
from sys import argv


def check(rows, cutoff):
    stats=Counter()
    def hit(b,s,r,c,p):
        x=b*r**c
        if x<=cutoff or p==r or gcd(b,p*r)>1:return
        v=r**(2*c)
        assert (2*x*x-s*((r*v-1)//(r-1)))*p==2*x*x-1
        stats['integral']+=1
        if all(z>=3 and z%2 and all(z%d for d in range(3,isqrt(z)+1,2)) for z in (r,p)):
            print('prime pair',b,r,c,p,flush=True);stats['prime pairs']+=1
    for line in open(rows):
        b,s,p0=map(int,line.split());h=2*b*b;A=h-s
        t=s//A;rlo=max(3,t+1);rcap=s*p0//(A*p0-h)+1
        split=max(3,2*t+3)
        # When Ar>h the rational upper bound for p decreases with r.
        phi=(h*(split-1)-1)//(A*split-h)
        if rcap-rlo+1<=max(0,split-rlo)+max(0,phi-p0+1):
            split=rcap+1;phi=p0-1
        for r in range(rlo|1,min(split,rcap+1),2):
            if gcd(r,b)>1:continue
            z=A*r-h
            if z==0:continue  # An odd prime r dividing h=2b² cannot be fresh.
            max_v=(s-1)//(-z) if z<0 else s*((h*(r-1)-1)//z)+r-1
            v=r*r;c=1
            while v<=max_v:
                stats['power visits']+=1
                if b*b*v>cutoff**2:
                    Dn=z*v+s
                    if Dn<=0:break
                    p,rem=divmod((h*v-1)*(r-1),Dn)
                    if not rem and p>=p0 and p%2:hit(b,s,r,c,p)
                v*=r*r;c+=1
        for p in range(p0,phi+1,2):
            stats['quotient visits']+=1
            d=A*p-h;r=s*p//d+1
            if r<split or r%2==0 or gcd(r*p,b)>1:continue
            B=s*p-d*(r-1)
            if B<=0:continue
            v,rem=divmod(s*p+r-1,B)
            if rem or b*b*v<=cutoff**2:continue
            c=0
            while v>1 and v%(r*r)==0:v//=r*r;c+=1
            if v==1 and c:hit(b,s,r,c,p)
    print('finished',stats,flush=True)


if __name__=='__main__':
    check(argv[1],int(argv[2]))
