"""Independent rounded-up branch replay, no prime-tail bound or LCM."""
from math import isqrt
import sys
assert __debug__
K=int(sys.argv[1])
sieve=bytearray([1])*(K+1)
for j in range(2,isqrt(K)+1):
    if sieve[j]:sieve[j*j::j]=bytes((K-j*j)//j+1)
primes=[i for i in range(3,K+1,2) if sieve[i]]
scale=10**24
ceil=[0]+[(scale+i-1)//i for i in range(1,K+1)]
stack=[(0,1,1,[1])]
visited=0
while stack:
    i,n,s,ds=stack.pop()
    visited+=1
    total=0
    for v in ds:
        total+=ceil[v]
        if v>1:assert total+ceil[v]<2*scale,(n,v)
    j=len(ds)
    prefix=total
    for idx in range(i,len(primes)):
        p=primes[idx]
        while ds[j-1]>K//p:
            j-=1
            prefix-=ceil[ds[j]]
        if total+ceil[p]+(prefix*(2*n-s)+s-1)//s<2*scale:break
        if s*(p+1)>=2*n*p:continue
        power=p
        layers=[1]
        while power<=K and s*(power*p-1)<2*n*power*(p-1):
            layers.append(power)
            divs=sorted(d*f for f in layers for d in ds if d*f<=K)
            stack.append((idx+1,n*power,s*((power*p-1)//(p-1)),divs))
            power*=p
print(K,visited,'rounded controls passed')
