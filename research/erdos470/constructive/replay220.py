"""Replay all floor candidates through rank seven. Use prefix spacing at rank eight."""
from math import prod,isqrt,gcd
from bisect import bisect_right
from time import process_time
from collections import Counter
from hashlib import sha256
assert __debug__
L=2_000_000
s=bytearray(b'\x01')*(L+1)
s[:2]=b'\0\0'
for i in range(2,isqrt(L)+1):
    if s[i]:s[i*i:L+1:i]=bytes((L-i*i)//i+1)
primes=[i for i in range(3,L,2) if s[i]]
def prime(q):
    if q<L:return s[q]
    if q%2==0:return False
    for t in primes:
        if t*t>q:return True
        if q%t==0:return False
    raise RuntimeError('primality table exhausted')
def gap(fs):
    digits=[1]
    for t in fs: digits.extend([t*v for v in digits])
    total=0; g=1
    for v in sorted(digits)[:-1]:
        g=max(g,v-total)
        total+=v
    return g,total
def visit(n,j,d,fs):
    global best
    census['nodes']+=1
    a=2*n-d
    if j==1:
        q,rem=divmod(a,d)
        q+=1
        if not rem or q<=fs[-1] or q%2==0:return
        census['tested']+=1
        if not prime(q):return
        f=fs+[q]; v=prod(f); D=2*v-prod(t+1 for t in f)
        assert D>0 and q*q*D<2*v
        g,R=gap(f)
        assert R+D==v
        census['floors']+=1
        if 20*g>9*D:census['near']+=1
        if 2*g>D:raise AssertionError((v,f,g,D))
        if g*best[1]>D*best[0]:best=(g,D,v)
        digest.update(f'{v} {g} {D}\n'.encode())
        return
    start=max(a//d,fs[-1] if fs else 1)
    if rank>=8 and j==2:
        w=(a+2*n)//d
        if w<=start:return
        g,R=gap(fs)
        assert R+d==n
        h=gcd(d,2*n)
        if h>=2*g and w<=R and g*w<=a and R*(g+1)>=g*n:
            census['closed']+=1
            census['saved_bound']+=w-start
            return
        census['open']+=1
        census['residual_bound']+=w-start
    # I(prefix)*(1+1/p)^(j-1) > 2-2/(p+2)
    i=bisect_right(primes,start)
    while i<len(primes):
        p=primes[i]
        if a*(p+1)**(j-1)*(p+2)<=2*n*p**(j-1)*(p+1):return
        visit(n*p,j-1,d*p-a,fs+[p])
        i+=1
    y=max(L,start+1)
    assert a*(y+1)**(j-1)*(y+2)<=2*n*y**(j-1)*(y+1)
for rank in range(4,9):
    census=Counter()
    best=(0,1)
    digest=sha256()
    start_cpu=process_time()
    visit(1,rank,1,[])
    print(rank,dict(census),'best_direct',best,'sha256',digest.hexdigest(),'cpu',round(process_time()-start_cpu,4),flush=True)
