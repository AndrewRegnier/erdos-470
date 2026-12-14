from fiveevenlimit import *
import ctypes as C
scan=C.CDLL('./powers36.dylib').scan
scan.argtypes=[C.c_uint64]*5
scan.restype=C.c_uint64
def wide(a,b,D,lo,hi,B,E,c):
    N=2*a*b-E*D
    fs=[(int(p),j) for p,j in fmpz(N).factor()]
    assert prod(p**j for p,j in fs)==N and all(prime(p) for p,j in fs)
    cap=D*hi-b
    ds=[1]
    for p,j in fs:
        ds=[d*p**i for d in ds for i in range(j+1) if d*p**i<=cap]
    for x in ds:
        if (x+b)%D:continue
        y=N//x
        if (y+b)%D:continue
        u=(x+b)//D;v=(y+b)//D
        assert not (lo<=u<v and u*v<=B and prime(u) and prime(v)),(a,u,v)
    c['factored']+=1
def filtered(a,b,lo,hi,B,E,c):
    assert B==10**36//a and 0<a<2**62 and 0<b<2*a
    hi=min(hi,10**12)
    if hi-lo<100:
        yield from candidates(lo,hi,B)
        return
    c['native']+=1
    while lo<=hi:
        u=scan(a,b,lo,hi,E)
        if not u:return
        assert lo<=u<=hi
        if prime(u):yield u
        lo=u+1
def solve(a,b,D,g,lo,B,c,E):
    step=b//g
    if B<6*step:
        P=(-E//g*pow(2*a//g,-1,step))%step
        if P<lo*lo:P+=((lo*lo-P+step-1)//step)*step
        while P<=B:
            c['products']+=1
            if P%2 and gcd(P,a)==1:
                factors=[(int(p),i) for p,i in fmpz(P).factor()]
                assert all(prime(p) for p,i in factors) and prod(p**i for p,i in factors)==P
                if len(factors)==2 and min(factors)[0]>=lo:
                    assert b*prod(sigma(p,p**i) for p,i in factors)!=2*a*P+E,(a,P)
            P+=step
        return
    c['split']+=1
    hi=min((4*a-1)//D,isqrt(B))
    # Both remaining powers have exponent one.
    mod=D//g
    H=(E//g*pow(b//g,-1,mod)-1)%mod
    Hmax=hi+min(B//lo,b*(lo+1)//(D*lo-b))
    if H<2*lo:H+=((2*lo-H+mod-1)//mod)*mod
    if Hmax-H>500*mod:
        wide(a,b,D,lo,hi,B,E,c)
        H=Hmax+1
    while H<=Hmax:
        c['sums']+=1
        P=(b*(H+1)-E)//D
        disc=H*H-4*P
        if 0<=disc and P<=B and isqrt(disc)**2==disc:
            u=(H-isqrt(disc))//2
            v=H-u
            assert not (lo<=u<v and prime(u) and prime(v)),(a,u,v)
        H+=mod
    # One exponent at least two.
    if lo**3>B:return
    c['powerrows']+=1
    for u in filtered(a,b,lo,hi,B,E,c):
        c['primes']+=1
        for w,h in powers(u,1,B//u):
            S=b*h
            d=2*a*w-S
            if d<=0:break
            if w>u and (S-E)%d==0:
                v=(S-E)//d
                assert not (u<v and w*v<=B and prime(v)),(a,w,v)
            v=S//d+1
            if v<=u or w*v*v>B or (S-E)%v:continue
            if not prime(v):continue
            for W,s in powers(v,2,B//w):
                assert S*s!=2*a*w*W+E,(a,w,W)
def run(p,L,estimate):
    c=Counter()
    es=[e for e in cases[p] if e%2==0]
    E=max(es)
    for n,s,r in fourth(p,E,L):
        c['four']+=1
        d=2*n-s
        t=nextp(max(r,s//d))
        while t*d<6*n and t**3*n<=L:
            for w,h in powers(t,1,L//(n*t*t)):
                a,b=n*w,s*h
                D=2*a-b
                if D<=0:break
                g=gcd(2*a,b)
                if E%g:continue
                lo=max(t+2,b//D+1)
                B=L//a
                if lo*lo>B:break
                c['rows']+=1
                for e in es:
                    if e%g:continue
                    if estimate:
                        if B>=6*(b//g):
                            c['split']+=1
                            if lo**3<=B:c['cost']+=min((4*a-1)//D-lo+1,int(B**(1/3))-lo+2)
                            c['sums']+=(4*a//D+min(B//lo,b*(lo+1)//(D*lo-b)))//(D//g)+1
                    else:solve(a,b,D,g,lo,B,c,e)
            t=nextp(t)
    print('estimate' if estimate else 'complete',p,L,es,c,flush=True)
if __name__=='__main__':
    assert __debug__
    for p in map(int,sys.argv[3:]):run(p,10**int(sys.argv[1]),sys.argv[2]=='estimate')
