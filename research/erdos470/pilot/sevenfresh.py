"""Square branch with exact powers of 3. Run with assertions and python-flint."""
from functools import lru_cache
from math import gcd,prod
from collections import Counter
from flint import fmpz
import sys
assert __debug__

@lru_cache(200000)
def local(q,w,e,p):
    s=(q*w-1)//(q-1)
    if gcd(15*e*p,s)>1:return False
    if fmpz(-2*e).jacobi(s)!=1:return False
    return all(s%l or pow(-2*e,(l-1)//2,l)==1 for l in [13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97])

def solve(p,e,x,budget=500000):
    assert p in (17,19) and e in (7,11) and x>=2 and x%2==0
    c=Counter()
    def visit(f):
        c['boxes']+=1
        if c['boxes']>budget:raise OverflowError('budget')
        base=prod(q for q,w,o in f)
        n=s=u=v=fixed=1
        choices=[];new=[]
        for i,(q,w,o) in enumerate(f):
            if o:
                for _ in range(6):
                    if local(q,w,e,p) and gcd(base,(q*w-1)//(q-1))==1:break
                    w*=q*q
                choices.append((q*w,i))
            new.append((q,w,o))
            h=(q*w-1)//(q-1)
            n*=w;s*=h
            if o:u*=q;v*=q-1
            else:
                if gcd(base,h)>1 or not local(q,w,e,p):return
                u*=h;v*=w;fixed*=h
        f=tuple(new)
        left=7-len(f);d=2*n-s
        if d<=0:
            assert left or -d!=e,(n,e,f)
            return
        if not left and u<=2*v:return
        if left and u<2*v:
            hi=(2*left*v-1)//(2*v-u)
            lo=max(f[-1][0]+2,s//d+1)
            if hi<lo:return
            if left==1 and hi*(s-d*hi)+s>e:return
            if hi-lo<(10 if left==1 else 800) or not choices or min(choices)[0]>hi**2:
                if hi-lo>20000000:raise OverflowError((f,lo,hi))
                if lo%2==0:lo+=1
                for r in range(lo,hi+1,2):
                    if u*r**left<=2*v*(r-1)**left:break
                    if fixed%r==0:continue
                    if left==1 and r*(s-d*r)+s>e:continue
                    if left==2:
                        c['pair_trials']+=1
                        S=s*(r*r+r+1);D=2*n*r*r-S
                        if D<=0:continue
                        B=2*v*(r-1)-u*r
                        if B>0:
                            t=(2*v*(r-1)-1)//B
                            if t<=r or D*t<=S or S+t*(S-D*t)>e:continue
                            if t-S//D<=20 and not any(fmpz(z).is_prime() for z in range(max(r+1,S//D+1),t+1)):continue
                    if fmpz(r).is_prime():visit(f+((r,r*r,True),))
                return
        assert choices
        _,j=min(choices)
        q,w,o=f[j]
        for row in ((q,w,False),(q,w*q*q,True)):
            visit(f[:j]+(row,)+f[j+1:])
    try:
        visit(((3,3**x,False),(5,25,True),(p,p*p,True)))
        print('complete',p,e,x,c,flush=True)
    except OverflowError as exc:print('open',p,e,x,c,exc,flush=True)
if __name__=='__main__':
    if len(sys.argv)==1:
        from squarefloors import allowed
        for p,e,x,y,z in [(17,7,12,10,2),(19,7,12,10,4),(17,11,16,2,2),(19,11,16,2,6)]:
            for q,a in [(3,x),(5,y),(p,z)]:
                assert allowed(q,a,e,p)
                assert not any(allowed(q,b,e,p) for b in range(4 if q==3 else 2,a,2))
            n=3**x*5**y*p**z
            s=prod((q**(a+1)-1)//(q-1) for q,a in [(3,x),(5,y),(p,z)])
            r=s//(2*n-s)+1
            while not fmpz(r).is_prime():r+=1
            print('floors',p,e,x,y,z,s//(2*n-s),r)
            solve(p,e,2)
    for arg in sys.argv[1:]:
        solve(*map(int,arg.split(',')))
