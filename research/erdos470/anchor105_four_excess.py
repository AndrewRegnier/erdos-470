"""Exclude an unrepresented excess 2m for four late prime powers above 105."""
from itertools import product
from flint import fmpq_poly as Poly

X=Poly([0,1])
CUTOFF=10**8

def positive(f):
    shifted=f(X+CUTOFF)
    assert shifted[0]>0 and all(v>=0 for v in shifted), f

def verify(offsets,exps):
    low_a,low_b=X-3,X
    high_a,high_b=X-3,X
    for i,a in zip(offsets,exps):
        p=X+i
        s=sum((p**j for j in range(a+1)),Poly())
        low_a*=s
        low_b*=p**a
        if a==5:  # exponent at least five
            high_a*=p
            high_b*=p-1
        else:
            high_a*=s
            high_b*=p**a
    den=low_b-low_a
    upper_den=high_b-high_a
    positive(den)
    positive(upper_den)
    # L=low_a/den and U=high_a/upper_den bound the odds A/(B-A).
    positive(100*low_a-X**2*den)
    positive(X**2*upper_den-high_a)
    # The actual denominator B-A = B*(1-A/B) is >= low_b*(1-upper_a/upper_b).
    positive(low_b*upper_den-16*X**2*high_b)
    quotient,_=divmod(low_a,den)
    h=quotient.denom()
    # Place the entire interval [L - 1/(16m), U] strictly inside an
    # interval between consecutive multiples of 1/h.
    lower=16*X*(low_a-quotient*den)-den
    upper=high_a-quotient*upper_den
    if lower(CUTOFF)>0:
        positive(lower)
        positive(upper_den-h*upper)
    else:
        positive(16*X*den+h*lower)
        positive(-upper)

def run():
    # If at most two primes are close, even saturation gives a deficient index.
    small=(X-2,X+4,2*X-17,2*X+1)
    a,b=X-3,X
    for p in small:
        a*=p;b*=p-1
    assert b-a==Poly([408,530,-237,5])
    assert all(v>=0 for v in (b-a)(X+1155))
    for c in (-2,2):
        for exps in product(range(1,6),repeat=3):
            verify((c,4,8),exps)
    # Needed for the q exponent at least two bound.
    positive(X**2-160000*X-100)
    assert 1159==19*61
    print("250 exponent boxes, both close-prime triples, all fourth prime powers excluded")

if __name__=='__main__':
    run()
