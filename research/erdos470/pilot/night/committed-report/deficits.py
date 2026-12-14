"""Classify D=6 or 12 on the specified four- and five-prime prefixes."""
import run
import deficiency_six_cores as ds
from fractions import Fraction as F
from collections import Counter
from support_probe import primes
def check():
    for D,k in [(6,4),(12,4),(6,5)]:
        ds.DEFICIENCY=D
        stats=Counter()
        found=[]
        for p in primes(41):
            # 3^x*5*p^a, x>=2 and a>=1, has saturated index <=1.98
            upper=F(9,5)*F(p,p-1)
            minimum=45*p
            for r in ([None] if k==4 else range(p+2,ds.next_prime_cap(upper,minimum,2)+1,2)):
                if r is not None and not ds.prime(r):continue
                free=((3,9),(p,p))+(((r,r),) if r is not None else ())
                for ff,idx,n,_ in ds.exponent_boxes(free,F(6,5),5,stats):
                    found.extend(ds.finish_last_prime(ff,idx,n,(r or p)+2,None,stats))
        print(D,k,found,stats,flush=True)
        assert not found
if __name__=='__main__':check()
