from sevenbranch_seed import *
def normalize(f,ts):
    n=prod(w for q,w,o in f)
    fixed=prod(local(q,w,o)[1] for q,w,o in f if not o)
    result=[]
    for q,w,o in f:
        if o:
            if o==1:
                h=gcd(2*n,fixed*(q+1))
                if not any(e%h==0 for e in ts):
                    o=2
                    if w%8!=1 or q%8==1:
                        a=0;b=w
                        while b>1:a+=1;b//=q
                        if a%2:w*=q
            for i in range(4):
                S=fixed*local(q,w,o)[1]
                h=gcd(2*n,S)
                if S%13==0:
                    w*=q**o
                    continue
                if any(e%h==0 and (S%4 or e%4==2) for e in ts):break
                w*=q**o
        result.append((q,w,o))
    return tuple(result)
def search(p,r,x,y,k,targets,counter,budget=1000000):
    # target e means sigma=2n+e; choose matching parity class externally
    square=bool(targets[0]%2)
    assert all(t%2==int(square) for t in targets)
    step=2 if square else 1
    start=tuple((q,q**(a+a%step),step) for q,a in ((3,x),(7,y),(p,1),(r,1)))
    def visit(f,ts):
        f=normalize(f,ts)
        counter['nodes']+=1
        if counter['nodes']>budget:raise OverflowError('budget')
        n=s=u=v=fixed=1
        choices=[]
        for j,(q,w,o) in enumerate(f):
            W,S,U,V,B=local(q,w,o)
            n*=W;s*=S;u*=U;v*=V;fixed*=B
            if o:choices.append((q*w,j))
        h=gcd(2*n,fixed)
        ts=tuple(e for e in ts if e%h==0 and (fixed%4 or e%4==2))
        if not ts or fixed%13==0:return
        left=k-len(f)
        d=2*n-s
        if not left and -d in ts:raise AssertionError((p,r,k,-d,f))
        if d<=0:
            # Any increase of prime power adds at least sigma of all other powers.
            if ts[-1]>0:assert all(s//local(*slot)[1]>ts[-1] for slot in f)
            return
        gap=2*v-u
        slack=max(0,-ts[0])
        if not left:
            if n*gap>slack*v:return
        else:
            q=nextp(max(f[-1][0],(29,47,53)[len(f)-4]-1))
            a=u;b=v;t=q;minimum=n
            for j in range(left):
                a*=t;b*=t-1;minimum*=t
                t=nextp(max(t,((29,47,53)[len(f)-3+j]-1 if len(f)-3+j<3 else 0)))
            if (2*b-a)*minimum>slack*b:return
            if gap>0:
                # D/N<=sum reciprocals*2 + slack/n q
                hi=(2*left*v*n+slack*v)//(gap*n)
                if left==1:
                    # q >= (s-E)/d from minimum corner
                    lo=max(q,s//d+1 if ts[-1]<0 else (s-ts[-1]+d-1)//d)
                    if lo>hi:return
                    if hi-lo<48 or not choices:
                        if hi-lo>1000000:raise OverflowError(('wide q',lo,hi))
                        for z in range(lo|1,hi+1,2):
                            if prime(z):
                                counter['final primes']+=1
                                visit(f+((z,z**step,step),),ts)
                        return
                else:
                    if hi<q:return
                    # for exact solutions an intermediate prefix is deficient
                    lo=max(q,s//d+1)
                    if lo>hi:return
                    if hi-lo<5000 or not choices or (min(choices)[0]>hi**2):
                        if hi-lo>5000000:raise OverflowError(('wide p',lo,hi,f))
                        for z in range(lo|1,hi+1,2):
                            if prime(z):visit(f+((z,z**step,step),),ts)
                        return
        if not choices:
            assert not left
            return
        _,i=min(choices)
        q,w,st=f[i]
        visit(f[:i]+((q,w,0),)+f[i+1:],ts)
        visit(f[:i]+((q,w*q**st,st),)+f[i+1:],ts)
    visit(start,targets)



if __name__=='__main__':
    assert __debug__
    e=int(sys.argv[1]);assert e==26
    for p,r,x,y in reversed(list(strata())):
        if r>{11:47,13:31,17:23,19:23}.get(p,0):continue
        if e not in verify(p,r,x,y):continue
        if len(sys.argv)>3 and p!=int(sys.argv[3]):continue
        if len(sys.argv)>4 and r!=int(sys.argv[4]):continue
        c=Counter();before=monotonic()
        try:
            search(p,r,x,y,7,(e,),c,int(sys.argv[2]))
            result='complete'
        except OverflowError as exc:
            result='open '+str(exc)
        print(p,r,e,round(monotonic()-before,3),dict(c),result,flush=True)
