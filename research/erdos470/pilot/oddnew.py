"""Cyclotomic necessary tests for the j=1 branch. Python 3, assertions on."""
from math import isqrt, prod
from itertools import combinations
assert __debug__

def factors(n):
    fs=[]
    for r in range(2,isqrt(n)+1):
        if n%r==0:
            fs.append(r)
            while n%r==0:n//=r
    if n>1:fs.append(n)
    return fs

def candidates(k):
    fs=factors(k-1)
    if any(r%8 not in (1,7) for r in fs+factors(2*k+1)):return
    for i in range(1,len(fs)+1):
        for c in combinations(fs,i):
            d=prod(c)
            if d%24!=1:continue
            if all(pow(d,(l-1)//2,l)==1 for l in factors(k)+factors(k+1)+factors(2*k-1) if l!=2):
                yield d
if __name__=='__main__':
    hits=[(k,d) for k in range(24,19225,24) for d in candidates(k)]
    print(hits)
    assert hits==[(19224,409)]
    # Check polynomial reductions on odd test bases, not necessarily prime.
    tests=0
    for q in range(25,250,24):
        for k in range(24,241,24):
            S=(q**(2*k+1)-1)//(q-1)
            G=(S+q)//(q+1)
            for l in factors(k-1):
                assert (S+q-(q+1)**2)%((q**l-1)//(q-1))==0
                tests+=1
            for l in factors(k):
                if l>2:
                    assert (G-1)%((q**l+1)//(q+1))==0
                    tests+=1
            for l in factors(k+1):
                assert (q*G-(q-1))%((q**l+1)//(q+1))==0
                tests+=1
            for l in factors(2*k-1):
                assert (G*(q-1)+1)%((q**l+1)//(q+1))==0
                tests+=1
    print('polynomial reductions',tests)
