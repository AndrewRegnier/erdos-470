"""Test whether the six prime powers of a square cofactor can get close enough to 2."""
from dominantfloors import *
from quotient_run import pairs
import sys
@cache
def ok(q,e,a):
    t=q*q if q!=2 else 16
    for x in range(1,t):
        if x%q==0:continue
        s=(pow(x,a+1,t*(x-1))-1)//(x-1) if x!=1 else a+1
        if (J*s-e*x-(2 if q==2 else 0))%t==0:return True
    return False

from flint import fmpz_mod_poly_ctx
@cache
def root(q,e,a):
    if q<100:return ok(q,e,a)
    X=fmpz_mod_poly_ctx(q).gen()
    poly=J*sum(X**i for i in range(a+1))-e*X
    return poly.gcd(pow(X,q,poly)-X).degree()>0
@cache
def dual(r,e,a):
    # r | sigma(m) forces both T(x)=0 and 2F(x) square at x=p.
    if r==2:return True
    X=fmpz_mod_poly_ctx(r).gen()
    poly=J*X**a-e*(X-1)
    lin=poly.gcd(pow(X,r,poly)-X)
    if lin.degree()==0:return False
    f=2*(J*sum(X**i for i in range(a+1))-e*X)
    return bool((pow(f,(r-1)//2,lin)+1)%lin)
@cache
def weight(q,e,a):
    if q>1000:return q*q
    for b in range(2,22,2):
        s=(q**(b+1)-1)//(q-1)
        if s>10**16 or all(dual(int(r),e,a) for r,t in fmpz(s).factor()):return q**b
    return q**22
@cache
def compatible(q,w,e,a):
    s=(w*q-1)//(q-1)
    if gcd(s,15)>1:return False
    if e in (7,11):
        if s%e==0 or fmpz(-2*e).jacobi(s)<0:return False
    if s>10**17:return True
    for r,_ in fmpz(s).factor():
        if e%2 and fmpz(-2*e).jacobi(r)<0:return False
        if not dual(int(r),e,a):return False
    return True
@cache
def pfloor(q,w,e,a):
    if q>10000:return (1,(0,))
    def val(x):return J*sum(x**j for j in range(a+1))-e*x
    if q<100:
        R=[j for j in range(1,q) if val(j)%q==0]
    else:
        X=fmpz_mod_poly_ctx(q).gen()
        R=[int(r) for r,_ in val(X).roots()]
    if not R:return (1,())
    M=q
    while M<w and len(R)<100:
        nxt=[]
        for x in R:
            d=(J*sum(j*pow(x,j-1,q) for j in range(1,a+1))-e)%q
            v=val(x)//M%q
            if d:nxt.append(x+M*((-v*pow(d,-1,q))%q))
            elif not v:nxt.extend(x+M*t for t in range(q))
        R=nxt
        M*=q
        if not R:return (1,())
    return M,tuple(R)
@cache
def combine(inputs):
    if len(inputs)==1:return inputs[0]
    M,R=combine(inputs[:-1])
    w,S=inputs[-1]
    if not S:return 1,()
    if w==1 or len(R)*len(S)>256:return M,R
    t=pow(M,-1,w)
    return M*w,tuple(x+M*((y-x)*t%w) for x in R for y in S)
def floor_for(z,e,a):
    inputs=tuple(pfloor(q,w,e,a) for q,w,o in z if q<=10000)
    if any(not R for _,R in inputs):return 0
    M,R=combine(inputs)
    return min(10000001+(x-10000001)%M for x in R)
def check(f,e,a):
    assert f[1]==5 and e in (2,7,11) and (e!=11 or f[2]>=17)
    nodes=0
    def visit(z):
        nonlocal nodes
        nodes+=1
        if nodes>400000:raise OverflowError('nodes')
        fixed=prod((w*q-1)//(q-1) for q,w,o in z if not o)
        if gcd(fixed,prod(q for q,w,o in z))!=1:return
        new=[]
        for q,w,o in z:
            if o:
                for _ in range(12):
                    if compatible(q,w,e,a):break
                    w*=q*q
            elif not compatible(q,w,e,a):return
            new.append((q,w,o))
        z=tuple(new)
        left=6-len(z)
        n=s=u=v=1
        choices=[]
        for j,(q,w,o) in enumerate(z):
            n*=w;S=(w*q-1)//(q-1);s*=S
            u*=q if o else S;v*=q-1 if o else w
            if o:choices.append((q*w,j))
        if s>=2*n:return
        U,V=u,v
        P=floor_for(z,e,a)
        if not P:return
        u*=P;v*=P-1
        if not left:
            if u<=2*v:return
            # p must exceed s/D (the first power alone is deficient).
            if U<2*V:
                hi=(2*V-1)//(2*V-U)
                lo=max(P,s//(2*n-s)+1)
                if hi<lo or n>J*hi**a:return
                if hi-lo<=100 or not choices:
                    for p in range(lo|1,hi+1,2):
                        if not fmpz(p).is_prime():continue
                        m=(J*(p**(a+1)-1)//(p-1)-e*p)//2
                        if m%n:continue
                        for q,w,o in z:
                            while m%q==0:m//=q
                        if m==1:raise OverflowError(('check',z,p))
                    return
        else:
            lo=max(z[-1][0]+2,(19,29,47)[len(z)-3],s//(2*n-s)+1)|1
            if u*lo**left<=2*v*(lo-1)**left:return
            if u<2*v:
                hi=(2*left*v-1)//(2*v-u)
                if hi-lo<=300 or not choices or min(choices)[0]>hi**2:
                    if hi-lo>200000:raise OverflowError(('range',lo,hi,z))
                    for q in range(lo,hi+1,2):
                        if u*q**left<=2*v*(q-1)**left:break
                        if fmpz(q).is_prime() and root(q,e,a):
                            visit(z+((q,weight(q,e,a),True),))
                    return
        if not choices:raise OverflowError('limit')
        _,j=min(choices);q,w,o=z[j]
        for row in ((q,w,False),(q,w*q*q,True)):visit(z[:j]+(row,)+z[j+1:])
    try:
        visit(tuple((q,weight(q,e,a),True) for q in f))
        return nodes,'pass'
    except OverflowError as exc:return nodes,'open '+str(exc)
def run():
    global J
    for l in open("quotient_large.log"):
        e,j,a,c,n,status,*_=l.split()
        if status!="open":continue
        e,J,a,c=map(int,(e,j,a,c))
        for fn in (ok,root,dual,weight,compatible,pfloor,combine):fn.cache_clear()
        print(e,J,a,c,*check((3,5,c),e,a),flush=True)
if __name__=='__main__':
    assert __debug__
    run()
