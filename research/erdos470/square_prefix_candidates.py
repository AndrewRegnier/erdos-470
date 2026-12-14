"""Test the first nondeficient prime extension of each square-prefix row."""
from collections import Counter
from math import isqrt,prod
from sys import argv
from smooth_odd import (
    divisors_below, represented, represented_by_products, interval_represents,
    digit_interval_represents,
)


def factors(x):
    fs=[]
    r=3
    while r*r<=x:
        a=0
        while x%r==0:x//=r;a+=1
        if a:fs.append((r,2*a))
        r+=2
    if x>1:fs.append((x,2))
    return fs


def check(infile):
    counts=Counter();largest=0
    for line in open(infile):
        x,s,p,j=map(int,line.split())
        m=x*x; fs=factors(x);P=p;a=1
        assert prod((r**(b+1)-1)//(r-1) for r,b in fs)==s and (2*m-s)*p+j==2*m
        while j*P<s:
            P*=p;a+=1
        G=tuple(sorted(fs+[(p,a)]));n=m*P;e=(j*P-s)//(p-1)
        assert prod(r**b for r,b in G)==n and s*((p*P-1)//(p-1))==2*n+e
        counts['prefixes']+=1;largest=max(largest,n)
        if e==0:counts['perfect']+=1;continue
        if n>10**21:counts['large']+=1
        if interval_represents(G,n,2*n+e,e) or digit_interval_represents(G,n,e):
            counts['interval']+=1;continue
        ds=divisors_below(G,min(e,n-1),40000)
        if (ds is not None and represented(ds,e)) or represented_by_products(G,e,n):
            counts['subset certificate']+=1;continue
        if e<=1000000 and ds is not None:
            mask=(1<<(e+1))-1;bits=1
            for d in ds:bits=(bits|bits<<d)&mask
            if (bits>>e)&1:counts['exact bitset certificate']+=1;continue
            print('WITNESS',n,e,G,flush=True);return
        counts['open']+=1
        print('OPEN',n,e,G,flush=True)
    print('finished',counts,'largest',largest)


if __name__=='__main__':
    check(argv[1])
