"""Replay the dominant-power exclusions without consuming previous logs."""
from dominantfloors import rows,test
import dominantfinish as first, dominantlift as lifted
from flint import fmpz
from functools import cache
from collections import Counter
import sys
assert __debug__
@cache
def linear_dual(r,e,a):
    assert fmpz(r).is_prime()
    if r==2:return True
    X=first.fmpz_mod_poly_ctx(r).gen()
    T=X**a-e*(X-1)
    for x,_ in T.roots():
        x=int(x)
        z=2*(sum(pow(x,i,r) for i in range(a+1))-e*x)
        if pow(z,(r-1)//2,r)!=r-1:return True
    return False
def run(maximum,alt=False,start=2):
    if alt:
        first.dual=lifted.dual=linear_dual
    c=Counter()
    for a in range(start,maximum+1):
        for f,e in rows():
            c['tested']+=1
            if not test(f,e,a):continue
            method=lifted if f[1]==5 and e in (2,7,11) else first
            n,status=method.check(f,e,a)
            c[status.split()[0]]+=1;c['nodes']+=n
            print(e,a,','.join(map(str,f)),n,status,flush=True)
            if status!='pass':break
        if c['open']:break
    print(c,file=sys.stderr)
    assert not c['open']
if __name__=='__main__':run(int(sys.argv[1]),len(sys.argv)>2 and sys.argv[2]=='alt',int(sys.argv[3]) if len(sys.argv)>3 else 2)
