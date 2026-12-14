"""Counterexample search for simultaneous small-excess floors. No primality library."""
from math import prod,isqrt
def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))
def sigma(p,a):
    return (p**(a+1)-1)//(p-1)
def check(fs):
    C=prod(p**a for p,a in fs)
    S=prod(sigma(p,a) for p,a in fs)
    if 2*C<=S:return
    q=S//(2*C-S)
    if q<=max(p for p,a in fs) or not prime(q):return
    f=fs+[(q,1)]
    N=C*q; T=S*(q+1); E=T-2*N
    if not 0<E<q:return
    for p,a in f:
        c=N//p**a; s=T//sigma(p,a)
        if not (p+2)*E<2*c:return
        assert 2*(N//p)>s*sigma(p,a-1)
        assert (s if a==1 else 2*c)//(2*c-s)==p
    assert all(prime(p) for p,a in f)
    ds=[i for i in range(1,E+1) if N%i==0]
    hits={0:[]}
    for i in ds:
        for j,l in list(hits.items()):
            if i+j<=E:hits[i+j]=l+[i]
        if E in hits:break
    print(N,f,E,q,hits.get(E))
    if E not in hits:raise RuntimeError(f)
    found.append(N)
found=[]
ps=[p for p in range(7,250) if prime(p)]
for a in range(1,9):
    for b in range(1,6):
        for i,p in enumerate(ps):
            for j in range(i+1,len(ps)):
                for c in range(1,4):
                    check([(3,a),(5,b),(p,c),(ps[j],1)])
                    if len(found)>=8:quit()
print(len(found))
