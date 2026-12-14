"""Polynomial certificates for three late primes of exponent one in the 105 family."""
from itertools import combinations, permutations
from math import gcd

# Coefficients are in ascending powers of the deficient prefix m.
def times_linear(poly, offset):
    return tuple((poly[i-1] if i else 0) +
                 (offset*poly[i] if i < len(poly) else 0) for i in range(len(poly)+1))

def excess(offsets):
    s, n = (-6,2), (0,2)
    for i in offsets:
        s = times_linear(s,i+1)
        n = times_linear(n,i)
    c = tuple(a-b for a,b in zip(s,n))
    assert c[3:] == (0,0)
    return c[:3]

# For m >= CUTOFF, the full divisors attain these affine functions of m.
# Proper digits include [18,m-24] and all values below 18 except 2,14,17.
CUTOFF = 100_000_000
def proper(c):
    a,b = c
    return (a==0 and b>=0 and b not in (2,14,17) and b+24<=CUTOFF or
            a==1 and proper((0,-6-b)))

def full(a,b):
    return proper((a,b)) or proper((a-1,b))

def divide_digit(poly, offset):
    # Pick a digit a*m+b congruent to poly modulo m+offset.
    rem=sum(v*(-offset)**i for i,v in enumerate(poly))
    for a in (0,1,2):
        b=rem+a*offset
        if not full(a,b):
            continue
        coeff=list(poly)
        coeff[0]-=b
        coeff[1]-=a
        quot=[0]*(len(coeff)-1)
        for j in range(len(coeff)-1,0,-1):
            quot[j-1]=coeff[j]
            coeff[j-1]-=offset*coeff[j]
        assert coeff[0]==0
        yield (a,b),tuple(quot)

def certificate(c, offsets):
    for p,q in permutations(offsets,2):
        for d0,h in divide_digit(c,p):
            for d1,(k,) in divide_digit(h,q):
                if full(0,k):
                    return p,q,d0,d1,k
    return None

def verify(c, cert):
    p,q,(a,b),(x,y),k=cert
    high=times_linear((y+q*k,x+k),p)
    assert (high[0]+b,high[1]+a,high[2])==c
    assert full(a,b) and full(x,y) and full(0,k)

def run():
    offsets=[i for i in range(-40,90,2) if gcd(i,105)==1]
    open_cases=[]; found=deficient=0
    for t in combinations(offsets,3):
        c=excess(t)
        if c[2]*CUTOFF+abs(c[1])<0 and abs(c[0])<CUTOFF:
            deficient+=1
            continue
        cert=certificate(c,t)
        if cert:
            verify(c,cert)
            found+=1
        else:
            open_cases.append((t,c))
    print('offset triples',found+deficient+len(open_cases),'deficient',deficient,
          'represented',found,'open',len(open_cases))
    return open_cases

if __name__=='__main__':
    for t,c in run()[:15]:
        print('open',t,c)
