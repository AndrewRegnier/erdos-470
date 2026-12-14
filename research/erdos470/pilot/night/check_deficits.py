"""Second implementation using exact minimum corners, binary exponent splits and FLINT primality."""
from flint import fmpz
from math import prod,gcd,isqrt
from collections import Counter
def verify():
    counts=Counter()
    def visit(f,missing,D):
        counts['boxes']+=1
        n=s=u=v=fixed=1
        candidates=[]
        for j,(p,w,o) in enumerate(f):
            sigma=(p*w-1)//(p-1)
            n*=w;s*=sigma
            if o:u*=p;v*=p-1;candidates.append((w*p,j))
            else:u*=sigma;v*=w;fixed*=sigma
        if 2*n-s==D and not missing:raise AssertionError(f)
        if s>=2*n or D%gcd(fixed,2*n):return
        if u<2*v:
            if missing:
                # S/N + D/N = 2. At a fresh q, the RHS is bounded
                # by u*q/(v*(q-1)) + D/(n*(q-1)).
                hi=(2*v*n+D*v)//((2*v-u)*n)
                lo=max(f[-1][0]+2,s//(2*n-s)+1)
                if hi-lo<=32 or not candidates:
                    for q in range(lo|1,hi+1,2):
                        if not fmpz(q).is_prime():continue
                        counts['last bases']+=1
                        visit(f+((q,q,True),),False,D)
                    return
            elif n*(2*v-u)>D*v:return
        if not candidates:return
        _,j=min(candidates)
        p,w,_=f[j]
        for slot in ((p,w,False),(p,w*p,True)):
            visit(f[:j]+(slot,)+f[j+1:],missing,D)
    # For rank five, r>=203 gives index at most 1.98*(203/202)^2,
    # plus the correction 6/(495*203^2), strictly below two.
    assert 198*203**2*495*203**2+600*202**2<200*202**2*495*203**2
    for p in (11,13,17,19,23,29,31,37,41):
        base=((3,9,True),(5,5,False),(p,p,True))
        for D in (6,12):visit(base,True,D)
        for r in range(p+2,203,2):
            if all(r%i for i in range(2,isqrt(r)+1)):
                visit(base+((r,r,True),),True,6)
    print(counts)
if __name__=='__main__':verify()
