"""Serial WSL check of finite failed-jump controls, Python 3, no packages."""
from math import isqrt, log
from bisect import bisect_right

def primes(n):
    a=bytearray(b'\1')*(n+1)
    for p in range(2,isqrt(n)+1):
        if a[p]:
            a[p*p::p]=b'\0'*((n-p*p)//p+1)
    return [p for p in range(3,n+1,2) if a[p]]

def block(ts,a):
    if len(ts)==1:
        p=ts[0]
        x=p**a
        return x,(p*x-1)//(p-1)
    i=len(ts)//2
    x,y=block(ts[:i],a)
    u,v=block(ts[i:],a)
    return x*u,y*v

def trial(a,b,t):
    m=3**a*5**b
    digits=[3**i*5**j for i in range(a+1) for j in range(b+1) if (i,j)!=(a,b)]
    R=sum(digits)
    D=m-R
    f=1
    for z in digits:f |= f<<z
    B=((1<<(R//2+1))-1 & ~f).bit_length()
    first=bisect_right(ps,max(5,(R-2*B+1)//B))
    p=ps[first]
    assert 0<D and 2*B<R and p*B>R-2*B+1
    assert (8*D)**100>3**109
    N=m; S=R+m; i=first
    # Maximal deficient prefix of consecutive prime powers.
    for j in range((len(ps)-first).bit_length()-1,-1,-1):
        if i+(1<<j)>len(ps):continue
        if j>=10 and (1<<j)>4*(D*p//m+1)*20:continue
        x,y=block(ps[i:i+(1<<j)],t)
        if S*y<2*N*x:
            N*=x;S*=y;i+=1<<j
    assert i<len(ps) and i>first
    x,y=block(ps[i:i+1],t)
    assert S*y>2*N*x
    # Largest fresh prime making the next full-power insertion abundant.
    lo=ps[i];hi=S//(2*N-S)+2
    def crosses(q):
        x=q**t
        return S*((q*x-1)//(q-1))>2*N*x
    assert crosses(lo) and not crosses(hi)
    while hi-lo>1:
        q=(hi+lo)//2
        if crosses(q):lo=q
        else:hi=q
    Q=lo-(lo%2==0)
    assert isqrt(Q)<=ps[-1]
    while any(Q%u==0 for u in ps[:bisect_right(ps,isqrt(Q))]):Q-=2
    assert Q>=ps[i]
    x,y=block([Q],t)
    N*=x;S*=y
    E=S-2*N;k=i-first+1
    assert E>=B and S*x<2*N*y
    assert 1+1/Q<1+1/5 # earlier full blocks dominate by geometric saturation
    assert E*m*m<B*D*N
    print((a,b,t),'m',m,'B',B,'D',D,'p',p,'Q',Q,'k',k,'D>100(1+ln k)',D>100*(1+log(k)),
          'lambda','%.6g'%(E*m*m/(B*D*N)),'Ebits',E.bit_length(),'Nbits',N.bit_length(),
          'one_copy_min',S*Q**t*(Q**t-1)<2*N*Q**(t-1)*(Q**(t+1)-1),flush=True)

ps=primes(2500000)
for a,b,t in [(4,2,2),(4,2,4),(4,4,4),(6,6,6)]:
    trial(a,b,t)
