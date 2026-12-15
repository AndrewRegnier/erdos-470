"""Serial WSL test, standard library only. No external data."""
from math import gcd, log2, prod, isqrt
from bisect import bisect_left
def sieve(n):
    a = bytearray(b'\1') * (n+1)
    a[:2] = b'\0\0'
    for i in range(2,isqrt(n)+1):
        if a[i]:
            a[i*i::i] = bytes((n-i*i)//i+1)
    return [i for i in range(n+1) if a[i]]
def ls(a,p):
    r=pow(a,(p-1)//2,p)
    return -1 if r==p-1 else r
def experiment(P):
    primes=sieve(8*P*P)
    small=primes[1:bisect_left(primes,P)]
    # columns give sign bits and the two bits of an odd unit modulo 8
    def column(q):
        a={1:0,3:1,5:2,7:3}[q%8]
        for r in small:
            a=2*a+(ls(q,r)<0)
        return a
    k=bisect_left(primes,P)
    target=column(-1)
    piv={}
    count=0
    allowed=[]
    for q in primes[k:]:
        if q>=8*P: break
        # use only q+1 supported below P
        if q+1>=2*P and any((q+1)%i==0 and (q+1)//i>=P and (q+1)//i in primes[k:k+4*P] for i in range(2,9)):
            continue
        allowed.append(q)
        a=column(q)
        x=1<<count
        count+=1
        while a:
            b=a.bit_length()-1
            if b not in piv:
                piv[b]=(a,x)
                break
            y,z=piv[b]
            a^=y
            x^=z
        if len(piv)==len(small)+2: break
    sol=0
    while target:
        b=target.bit_length()-1
        if b not in piv: break
        y,z=piv[b]
        target^=y
        sol^=z
    assert not target
    L=prod(q for i,q in enumerate(allowed) if sol>>i&1)
    assert L%8==7 and all(ls(-L,r)==1 for r in small)
    print("mask",P,"rows",len(small)+2,"rank",len(piv),"columns",count,"last",allowed[-1],"selected",sol.bit_count(),"logP_L",round(log2(L)/log2(P),2))
    # gcd-free greedy choices. A prime q cannot divide sigma of earlier selected primes.
    # Choose exponent one first, then two, skipping both if needed.
    V=S=L=1
    linear=squared=0
    for q in primes[k:]:
        if S%q==0: continue
        if gcd(q+1,V)==1: e=1
        elif gcd(q*q+q+1,V)==1: e=2
        else: continue
        U=V*q**e
        T=S*(q+1 if e==1 else q*q+q+1)
        K=L*q if e==1 else L
        if T>2*U:
            for v,s,l in [(V,S,L),(U,T,K)]:
                F=s-2*v
                assert gcd(v,s)==1
                assert l>P**3
                wrong=sum(ls(-2*F,r)==-1 and s%r==0 for r in small)
                hit=sum(s%r==0 for r in small)
                corrected=sum(ls(-2*F*l,r)!=1 and s%r==0 for r in small)
                assert corrected==0
                print("cross",P,("def" if F<0 else "ab"),"last_q",q,"linear",linear+(v==U and e==1),"squared",squared+(v==U and e==2),"F_bits",abs(F).bit_length(),"absF/V",format(abs(F)/v,".5g"),"L_bits",l.bit_length(),"small_receivers",hit,"wrong_signs",wrong,"corrected",corrected)
            return
        V,S,L=U,T,K
        linear+=e==1
        squared+=e==2
    print("no crossing",P,linear,squared,S/V)
for p in (31,61,101,211,307,401): experiment(p)
