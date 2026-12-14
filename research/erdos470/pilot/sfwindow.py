"""Exact squarefree excess-two window, direct proof with no prior support cutoff."""
from collections import Counter
from math import prod,gcd
from sys import argv
from math import isqrt
assert __debug__
N=2000
ps=[p for p in range(3,N,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
forbid=[sum(1<<j for j,q in enumerate(ps) if j>i and (q+1)%p==0) for i,p in enumerate(ps)]
st=Counter()
base=prod(ps)
def search(m,s,mask,k,has3):
    st['nodes']+=1
    if st['nodes']%1000000==0:print(st,flush=True)
    if s>=2*m:
        assert s!=2*m+2,(m,s)
        return
    Rmax=X//m
    M,S=m,s
    bits=mask
    r=0
    lower=N
    while S<=2*M or (has3 and (k+r)%2):
        if bits:
            low=bits&-bits;bits-=low
            p=ps[low.bit_length()-1]
        else:
            p=lower;lower+=1
        M*=p
        if M>X:st['mass']+=1;return
        S*=p+1
        r+=1
    if k:
        B=s<<(r-1)
        if 8*B>=Rmax:
            c=-pow(m,-1,B)%B
            st['mod']+=1
            for R in range(c,Rmax+1,B):
                if R<M//m or not R%2 or gcd(R,m*s)!=1:continue
                h=(2*m*R+2)//s
                if gcd(h,R)!=1 or gcd(h,m)!=1:continue
                if has3 and R%3!=1:continue
                if (R+1)*s>2*m*R+2:continue
                st['factor']+=1
                left=R;hh=h;rr=r
                # Only bases remaining in the sieve mask can be used.
                b=mask if gcd(R,base)>1 else 0
                while b:
                    bit=b&-b;b-=bit
                    q=ps[bit.bit_length()-1]
                    if left%q:continue
                    left//=q;rr-=1
                    if left%q==0 or hh%(q+1):break
                    hh//=q+1
                else:
                    if gcd(left,base)!=1 or left<N**max(rr,0):continue
                    if left>1 and hh<=left:continue
                    if left==1 and hh!=1:continue
                    count=0;z=left
                    while z>=N:z//=N;count+=1
                    if hh*N**count>left*(N+1)**count:continue
                    st['residual']+=1
                    from flint import fmpz
                    fs=fmpz(R).factor()
                    assert prod(int(p)**a for p,a in fs)==R
                    assert all(p.is_prime() for p,a in fs)
                    if len(fs)<r or any(a!=1 for p,a in fs):continue
                    assert s*prod(int(q)+1 for q,a in fs)!=2*m*R+2,(m,R,fs)

            return
    if not mask:raise RuntimeError(('sieve exhausted',m,k,r))
    bit=mask&-mask;i=bit.bit_length()-1;p=ps[i];mask-=bit
    search(m*p,s*(p+1),mask&~forbid[i],k+1,has3 or p==3)
    search(m,s,mask,k,has3)
if __name__=='__main__':
    X=10**int(argv[1])
    search(1,1,(1<<len(ps))-1,0,False)
    print('complete',X,st)
