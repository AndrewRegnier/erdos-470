"""Independent all-size support traversal at fixed size. No factoring library."""
from math import prod,gcd,isqrt
from sys import argv
from collections import Counter
assert __debug__
L=10**int(argv[1])
flags=bytearray([1])*100001
for j in range(2,isqrt(len(flags))+1):
    if flags[j]:
        flags[j*j::j]=bytes((len(flags)-1-j*j)//j+1)
primes=[j for j in range(3,len(flags)) if flags[j]]
A=primes[:500]
st=Counter()
def test(m,s,allowed,start,R):
    T=(2*m*R+2)//s
    if R%2==0 or gcd(m,R)!=1:return
    if gcd(m*R,s*T)!=1:return
    for i,p in enumerate(primes):
        if p>R:break
        if R%p==0:
            if i<start or i<len(A) and not (allowed>>i)&1:return
            R//=p
            if R%p==0 or T%(p+1):return
            T//=p+1
        if i in (30,100,220,1000,5000) or i==len(primes)-1:
            if R==1:break
            # Fewer than bit_length(R) further primes, each above p.
            b=R.bit_length()
            if p>b and T*(p-b)>R*p:return
            if T<R+1:return
    assert R==1 and T!=1,('unresolved',m,R,T)
def walk(m,s,start,mask):
    st['prefixes']+=1
    if s>=2*m:
        assert s!=2*m+2
        return
    M,S=m,s
    r=0
    rest=mask
    while S<=2*M:
        if not rest:
            z=len(A)
            while S<=2*M:
                M*=primes[z]; S*=primes[z]+1; r+=1; z+=1
                if M>L:return
            break
        j=(rest&-rest).bit_length()-1
        rest&=rest-1
        M*=A[j]; S*=A[j]+1; r+=1
        if M>L:return
    mod=s*2**(r-1)
    if m>1 and mod*m*3>=L:
        st['terminal']+=1
        for R in range((-pow(m,-1,mod))%mod,L//m+1,mod):
            if R*m<M:continue
            st['tested']+=1
            test(m,s,mask,start,R)
        return
    if not mask:raise RuntimeError(('need more primes',m))
    i=(mask&-mask).bit_length()-1
    p=A[i]
    rest=mask&(mask-1)
    walk(m*p,s*(p+1),i+1,rest&legal[i])
    walk(m,s,i+1,rest)
legal=[sum(1<<j for j,q in enumerate(A) if (q+1)%p) for p in A]
walk(1,1,0,(1<<len(A))-1)
print('verified',L,st)
