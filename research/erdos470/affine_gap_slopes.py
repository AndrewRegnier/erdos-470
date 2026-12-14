"""Check the strict inverse-power coefficient for four affine prime locations."""
from itertools import combinations,product
from flint import fmpz_poly as Poly

def verify():
    t=Poly([0,1])
    cases=0
    least=None
    for offsets in combinations((-14,-2,2,4,8,20),3):
        for ex in product((1,2,3),repeat=4):
            # A bucket labelled 3 allows every exponent at least three.
            B=3+sum((k>=2)-c for c,k in zip(offsets,ex))
            C=1+2*(B-3)+sum(c*c-2*(k>=2)*c+(k>=3) for c,k in zip(offsets,ex))
            a=3+t
            b0=B+3*t+(ex[3]>=2)*t*t
            c0=C+B*t+3*(ex[3]>=2)*t*t+(ex[3]>=3)*t**3
            k=-2*b0+a*(3+2*(ex[3]>=2)*t)
            f=12*(a*c0-b0*b0)-t*k*k
            n=f.degree()
            # t=w/(1+w) ranges over (0,1) as w ranges over positive reals.
            cert=sum((f[i]*t**i*(1+t)**(n-i) for i in range(n+1)),Poly())
            assert f(1)>0 and all(v>0 for v in cert)
            least=min(cert) if least is None else min(least,*cert)
            cases+=1
    print('offset/exponent profiles',cases,'minimum certificate coefficient',least)

if __name__=='__main__':
    verify()
