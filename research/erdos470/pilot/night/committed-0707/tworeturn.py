"""All exponent pairs for first return with two new primes. Requires python-flint."""
from audit_return import a,b,d,P,m,h
from math import isqrt,gcd,prod
from pathlib import Path
from tempfile import NamedTemporaryFile
import json

def require(ok):
    if not ok: raise ArithmeticError('failed certificate')

def eliminate():
    # q < a*p/(d*p-a) < 3*p^2
    require(d*P>a and a<3*P*(d*P-a))
    # i>=4 gives b*q/p^i + b*p/q^j < 1
    require(3*b*P + 2*b*b < P**3 and P>2*b//P)
    require(P*P>2*b and 2*m%h==0)
    # Remaining exponent pairs with both exponents >=2
    for i,j,k in [(2,2,8),(2,3,7),(3,2,7),(3,3,9),(3,4,3)]:
        units=range(1,k)
        for x in units:
            for y in units:
                if gcd(x*y,k)!=1:continue
                sx=sum(x**r for r in range(i+1))
                sy=sum(y**r for r in range(j+1))
                require((a*x**i*y**j-b*sx*sy-1)%k!=0)
    C=a*b
    L=C+b+d
    # p<2a/d by saturated abundance plus positive deficit correction.
    # Instead use q>p and q<a*p/(d*p-a) to get d*p<2a.
    require(L>2*a)
    R=1127167
    require(d==3*R and all(R%i for i in range(2,isqrt(R)+1)))
    roots=[x for x in range(R) if (x*x+x+1)%R==0]
    require(len(roots)==2 and gcd(b,R)==1)
    counts=[]
    for scale,step,starts in [(3,2,[P]),(d,R,[P+(x-P)%R for x in roots])]:
        # F > p^2(dp-a), so F|scale*(L-dp) forces dp < a + scale*L/P^2.
        upper=(a*P**2+scale*L-1)//(d*P**2)
        tested=0
        for lo in starts:
            for p in range(lo,upper+1,step):
                if p%2==0:continue
                F=d*p**3-b*(p*p+p+1)
                tested+=1
                if scale*(L-d*p)%F==0:
                    require((b*(p**3+p*p+p+1)+1)%F!=0)
        counts.append(tested)
    return counts
if __name__=='__main__':
    counts=eliminate()
    print('PASS cubic candidate counts',counts)
    report=dict(title='Minimum deficiency requires three fresh primes',status='ordinary proof and exact computation',
        summary=f'Any odd weird multiple of the twelve-prime core requires at least {h//2+6:,} distinct primes outside it. All two-prime returns to deficiency h are excluded.',
        next='Test the three-prime return equation. The support deduction still relies on the earlier layer arguments.',
        counts=dict(minimum_new_primes=str(h//2+6),quadratic_divisors=128,cubic_tests=sum(counts)))
    path=Path(__file__).resolve().parent.parent/'tworeturn.json'
    with NamedTemporaryFile('w',dir=path.parent,delete=False) as out:json.dump(report,out,indent=2)
    Path(out.name).replace(path)
