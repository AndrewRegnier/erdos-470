"""All odd divisor patterns below a reciprocal cutoff, exact arithmetic."""
from math import lcm,isqrt
import sys
assert __debug__
K=int(sys.argv[1])
M=lcm(*range(1,K+1,2))
pr=[p for p in range(3,K+1,2) if all(p%i for i in range(3,isqrt(p)+1,2))]
tail=[0]*(len(pr)+1)
for i in reversed(range(len(pr))):
    p=pr[i]
    tail[i]=tail[i+1]+M//p
count=0
best=(M,1,1)
def visit(i,n,s,ds):
    global count,best
    count+=1
    tot=0
    for k in ds:
        t=M//k
        if k>1 and 2*M-tot-2*t<best[0]:
            best=2*M-tot-2*t,n,k
            assert best[0]>0,best
        tot+=t
    for j in range(i,len(pr)):
        p=pr[j]
        # For k>=p, added divisors have at least one remaining prime factor.
        if tot+2*tail[j]+M//p<2*M:break
        if p<=K:
            # Every new cofactor exceeds or equals p. Its contribution
            # uses only old divisors up to K/p.
            subtotal=sum(M//d for d in ds if d*p<=K)
            if (tot+M//p)*s+subtotal*(2*n-s)<2*M*s:break
        P=B=1
        new=ds.copy()
        while P*p<=K:
            P*=p
            B+=P
            if s*B>=2*n*P:break
            new+= [d*P for d in ds if d*P<=K]
            new.sort()
            visit(j+1,n*P,s*B,new)
visit(0,1,1,[1])
print(K,count,best[1:],best[0]/M)
