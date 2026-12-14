"""A narrower final-prime test for exact positive excess."""
from fiveeven import *
from pairall import candidates
from fivesquare import valid
@lru_cache(500000)
def admissible(q,w,e):
    s=slot(q,w,0)[0]
    if e in (7,11) and s%e==0:return False
    if e%2 and not valid(q,w,e):return False
    if e%gcd(450,s):return False
    if e%4==0 and s%4==0:return False
    return True

def solve(p,k,e,limit):
    assert (e==11 and p>=17) or e==7
    step=2
    cnt=Counter()
    def visit(f):
        cnt['nodes']+=1
        if cnt['nodes']>limit:raise OverflowError('budget')
        fixed=n=1
        for q,w,o in f:
            n*=w
            if not o:fixed*=slot(q,w,0)[0]
        if e%gcd(fixed,2*n) or (fixed%4==0 and e%4!=2):return
        minimum=n
        def stride(q):
            if step==2 or e%gcd(2*minimum,q+1) or (e%4==0 and (fixed%2==0 or q%4==3)):return 2
            return 1
        s=u=v=n=1
        choices=[];new=[]
        for i,(q,w,o) in enumerate(f):
            if o:
                if o==1 and stride(q)==2:
                    o=2
                    if w%(q+1)!=1:w*=q
                for _ in range(5):
                    if admissible(q,w,e) and (e%4 or fixed%2 or slot(q,w,o)[0]%2):break
                    w*=q**o
                choices.append((q*w,i))
            new.append((q,w,o))
            S,U,V,A=slot(q,w,o)
            s*=S;u*=U;v*=V;n*=w
        f=tuple(new)
        left=k-len(f);d=2*n-s
        if d<=0:
            assert left or -d!=e,(n,e,f)
            assert s>e and all(s//slot(*z)[0]>e for z in f if z[2])
            return
        if not left and u<=2*v:return
        if left:
            q=nextprime(f[-1][0])
            a=u;b=v;y=q
            for _ in range(left):
                a*=y;b*=y-1;y=nextprime(y)
            if a<=2*b:return
            if u<2*v:
                hi=(2*left*v-1)//(2*v-u)
                lo=max(q,s//d+1 if left>1 or step==2 else (s-e+d-1)//d)
                if hi<lo:return
                if left==1:
                    # q^2 may not overshoot e if exponent >= 2
                    # s*(q+1)-d*q^2 <= e. Test the last q, on decreasing arc.
                    if hi*(s-d*hi)+s>e:
                        if step==2:return

                    if hi<lo:return
                if hi-lo<(10 if left==1 else 800) or not choices or min(choices)[0]>hi**2:
                    if left==2 and hi-lo>64 and 2*n>=e*hi:
                        for r in candidates(lo,hi,n,s,u,v,e):
                            if e%gcd(fixed,r)==0:visit(f+((r,r**stride(r),stride(r)),))
                        return
                    if hi-lo>limit:raise OverflowError((f,lo,hi))
                    r=nextprime(lo-1)
                    while r<=hi:
                        if u*r**left<=2*v*(r-1)**left:break
                        o=stride(r)
                        if (left==1 and o==2 and r*(s-d*r)+s>e) or e%gcd(fixed,r):pass
                        else:visit(f+((r,r**o,o),))
                        r=nextprime(r)
                    return
        assert choices
        _,j=min(choices)
        q,w,o=f[j]
        for row in ((q,w,0),(q,w*q**o,o)):
            visit(f[:j]+(row,)+f[j+1:])
    try:
        visit(((3,9,step),(5,25,2),(p,p**step,step)))
        return cnt['nodes'],'pass'
    except OverflowError as exc:return cnt['nodes'],'open '+str(exc)
if __name__=='__main__':
    assert __debug__
    for arg in sys.argv[2:]:
        p,k,e=map(int,arg.split(','))
        print(p,k,e,*solve(p,k,e,int(sys.argv[1])),flush=True)
