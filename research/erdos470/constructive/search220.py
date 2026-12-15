"""Run 220. Check exact generalized minimal-floor candidates and controls."""
from bisect import bisect_right
from math import prod,isqrt
from time import process_time
import sys
assert __debug__
L=500000
arr=bytearray([1])*L
for x in range(2,isqrt(L)+1):
    if arr[x]:arr[x*x::x]=bytes((L-1-x*x)//x+1)
ps=[x for x in range(3,L,2) if arr[x]]
def prime(n):
    if n%2==0 or n<3:return False
    if n<L:return arr[n]
    for t in ps:
        if t*t>n:return True
        if n%t==0:return False
    raise RuntimeError('primality')
def gap(f):
    from itertools import accumulate
    A,B=[1],[1]
    for p,e in sorted(f,key=lambda t:-t[1]):
        if len(A)>len(B):A,B=B,A
        A.extend([x*p**i for x in A for i in range(1,e+1)])
    if len(A)>len(B):A,B=B,A
    assert len(B)<2000000
    A.sort();B.sort()
    S=list(accumulate(B,initial=0))
    V=A[-1]*B[-1]
    D=2*V-sum(A)*S[-1]
    P=f[0][0]
    G=P-1
    # All proper digits through P are covered with max gap P-1.
    mass=P+1;limit=V//P
    while mass+G<limit:
        T=mass+G
        current=0
        for x in A:
            if x>T:break
            current+=x*S[bisect_right(B,T//x)]
        if current==mass:
            y=min(x*B[j] for x in A if (j:=bisect_right(B,T//x))<len(B))
            G=y-mass
            current+=y
        assert current>mass
        mass=current
    if len(A)*len(B)<5000:
        u=g=0
        for x in sorted(x*y for x in A for y in B)[:-1]:
            g=max(g,x-u);u+=x
        assert g==G and D==V-u
    return G,D
def run(P,digits,sq):
    U=10**digits;start=process_time()
    base=bisect_right(ps,P)
    best=(0,1)
    floors=nodes=viol=second=0
    def rec(c,s,i,fs):
        nonlocal nodes,floors,viol,second,best
        nodes+=1
        d=2*c-s
        assert d>0
        Q,w=divmod(2*c,d)
        if w and Q>fs[-1][0] and c*Q<=U and prime(Q):
            V=c;h=d;e=0
            while V*Q<=U:
                V*=Q;e+=1
                h=Q*h-s
                if h<=0:break
                f=fs+[(Q,e)]
                if Q**(e+1)*h<2*V:
                    floors+=1
                    G,D=gap(f)
                    assert D==h
                    if G*best[1]>D*best[0]:best=(G,D,V,f)
                    if G*(P-1)>D:
                        viol+=1
                        print('candidate',V,D,G,f)
                    if G*(P-2)>D:second+=1
                if sq:break
        for j in range(i,len(ps)):
            x=ps[j]
            if c*x*x>=U:break
            # Upper bound for all future C by packing primes without repeats.
            y=c;num=s;den=c
            for k in range(j,len(ps)-1):
                p,q=ps[k],ps[k+1]
                y*=p
                if y*q>U:return
                if sq:num*=p+1;den*=p
                else:num*=p;den*=p-1
                if num*q>2*den*(q-1):break
            else:raise RuntimeError('packing')
            a=0;power=S=1
            while c*power*x*x<U:
                a+=1;power*=x;S+=power
                if 2*c*power<=s*S:break
                rec(c*power,s*S,j+1,fs+[(x,a)])
                if sq:break
        else:assert c*L*L>=U
    a=0;power=S=1
    while power*P*P<U:
        a+=1;power*=P;S+=power
        rec(power,S,base,[(P,a)])
        if sq:break
    print(P,digits,'sf' if sq else 'all','nodes',nodes,'floors',floors,'over',viol,second,'best',best,'cpu',round(process_time()-start,4),flush=True)
for arg in sys.argv[1:]:
    P,digits=map(int,arg.split(':'))
    assert prime(P)
    Q=1000003
    assert prime(Q)
    for t in [P+2,Q]:
        if prime(t):
            print('control',P,t,'G,D',gap([(P,1),(t,1)]))
    for sq in ([True] if digits<0 else [True,False]):
        a=b=1
        for i,t in enumerate(ps[bisect_right(ps,P)-1:],1):
            if 2<=i and a*t>2*b*(t-1):
                print('first possible rank',P,'sf' if sq else 'all',i,flush=True)
                break
            if sq:a*=t+1;b*=t
            else:a*=t;b*=t-1
        run(P,abs(digits),sq)
