from sevenbranch_seed import *
@lru_cache(200000)
def can7(q): # some local sum is 0 mod 7 and nonzero mod 3
    if q==7:return False
    if q==3:return True
    return q%7==1 or q%7==6 and q%3==1 or q%7 in (2,4) and q%3==2
def solve(p,r,x,y,e,limit):
    assert e==14
    forbidden=13 if e==26 else 1
    if e==26:assert p==11 and r>=29
    def visit(f):
        nonlocal count
        count+=1
        if count%5000000==0:print("progress",count,f,flush=True)
        if count>limit:raise OverflowError('budget')
        n=s=u=v=F=1
        choices=[]
        for i,(q,w,o) in enumerate(f):
            _,S,U,V,B=local(q,w,o)
            n*=w;s*=S;u*=U;v*=V;F*=B
            if o:choices.append((q*w,i))
        d=2*n-s;left=7-len(f)
        if d<=0:
            assert left or -d!=e,('HIT',f,e)
            return
        gap=2*v-u
        if not left and gap>=0:return
        if e%gcd(2*n,F) or (forbidden>1 and F%forbidden==0):return
        if not left and F%7 and not any(can7(f[i][0]) for _,i in choices):return
        if not left and F%3!=e%3 and not any(f[i][0]%3==1 for _,i in choices):return
        if not left and len(choices)==1:
            q,w,o=f[choices[0][1]]
            # (q S - 2m(q-1)) q^a = S + e(q-1)
            assert F==s//local(q,w,o)[1]
            A=F+e*(q-1);B=q*F-2*(n//w)*(q-1)
            assert B>0
            if A%B or (A//B)%w:return
            W=A//B//w
            while W%q**o==0:W//=q**o
            assert W!=1,('HIT',f,e,A//B)
            return
        if left and gap>0:
            q=nextp(max(f[-1][0],(29,47,53)[len(f)-4]-1))
            hi=(2*left*v-1)//gap
            lo=max(q,s//d+1 if left>1 else (s-e+d-1)//d)
            if hi<lo:return
            if hi-lo<1200 and nextp(lo-1)>hi:return
        for power,i in (choices if left>=2 else (min(choices),) if choices else ()):
            q,w,o=f[i]
            if o==1 and e%gcd(2*n,F*(q+1)):
                o=2
                if w%(q+1)!=1:w*=q
            for _ in range(5):
                S=local(q,w,o)[1]
                if not e%gcd(2*n,F*S) and not (forbidden>1 and S%forbidden==0):break
                w*=q**o
            if w!=f[i][1]:
                visit(f[:i]+((q,w,o),)+f[i+1:]);return
            if o!=f[i][2]:f=f[:i]+((q,w,o),)+f[i+1:]
        if left and gap>0:
            if hi-lo<(12 if left==1 else 800) or not choices or min(choices)[0]>hi*hi:
                if hi-lo>15000000:raise OverflowError(('wide',lo,hi,f))
                if left==1 and not choices:
                    for z in range(lo|1,hi+1,2):
                        if (s-e)%z==0 and prime(z):visit(f+((z,z,1),))
                    return
                z=nextp(lo-1)
                while z<=hi:
                    if left>1 and u*z**left<=2*v*(z-1)**left:break
                    o=2 if e%gcd(2*n,F*(z+1)) or (forbidden>1 and (z+1)%forbidden==0) else 1
                    if left==1 and F%7 and not can7(z) and not any(can7(f[i][0]) for _,i in choices):
                        z=nextp(z);continue
                    if left>1 or o==1 or s+z*(s-d*z)<=e:visit(f+((z,z**o,o),))
                    z=nextp(z)
                return
        assert choices
        _,i=min(choices); q,w,o=f[i]
        visit(f[:i]+((q,w,0),)+f[i+1:])
        visit(f[:i]+((q,w*q**o,o),)+f[i+1:])
    count=0
    try:
        visit(((3,3**x,1),(7,7**y,1),(p,p,1),(r,r,1)))
    except OverflowError as err:
        return count,'open '+str(err)
    return count,'complete'
if __name__=='__main__':
    assert __debug__
    for entry in sys.argv[2:]:
        p,r,e=map(int,entry.split(','))
        x,y=next((x,y) for a,b,x,y in strata() if (p,r)==(a,b))
        s=monotonic();c,res=solve(p,r,x,y,e,int(sys.argv[1]))
        print(p,r,e,round(monotonic()-s,3),c,res,flush=True)
