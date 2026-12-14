"""Complete the unit-quotient search x=b*r, above a direct root cutoff."""
from collections import Counter
from math import gcd,isqrt
from sys import argv


def check(rows,cutoff):
    ct=Counter()
    def accept(b,s,p,r):
        if gcd(b,p*r)>1 or p==r or b*r<=cutoff:return
        m=(b*r)**2
        assert (2*m-s*(r*r+r+1))*p==2*m-1
        ct['arithmetic']+=1
        for z in (p,r):
            if z%2==0 or any(z%d==0 for d in range(3,isqrt(z)+1,2)):return
        print('prime unit quotient',b,r,p,flush=True)
        ct['prime pairs']+=1
    for line in open(rows):
        b,s,p0=map(int,line.split());h=2*b*b;A=h-s
        rlo=max(3,cutoff//b+1,s//A+1)
        while rlo*(A*rlo-s)<=s:rlo+=1
        rcap=s*p0//(A*p0-h)+1
        split=max(rlo,2*(s//A)+3)
        # h*r² / (A*r²-s*r-s) is decreasing where the denominator is
        # positive. Its value at split bounds p for r >= split.
        phi=h*split**2//(split*(A*split-s)-s)
        if rcap-rlo+1 <= max(0,split-rlo)+max(0,phi-p0+1):
            split=rcap+1;phi=p0-1
        for r in range(rlo|1,min(split,rcap+1),2):
            ct['root visits']+=1
            p,rem=divmod(h*r*r-1,r*(A*r-s)-s)
            if not rem and p>=p0 and p%2:accept(b,s,p,r)
        for p in range(p0,phi+1,2):
            ct['quotient visits']+=1
            d=A*p-h;sp=s*p
            r=sp//d+1
            if r>=split and r%2 and r*(d*r-sp)==sp-1:accept(b,s,p,r)
    print('complete',ct,flush=True)


if __name__=='__main__':
    check(argv[1],int(argv[2]))
