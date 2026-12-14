"""Exact squarefree controls. Exact trial division or Pocklington for every base."""
from math import gcd,prod,isqrt
from flint import fmpz
import json
assert __debug__
def val(n,p):
    assert n>0
    k=0
    while n%p==0:n//=p;k+=1
    return k
def cert(p):
    if p<1000000:return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
    if not fmpz(p).is_probable_prime():return False
    assert 3**val(p-1,3)>isqrt(p)
    return any(pow(a,p-1,p)==1 and gcd(pow(a,(p-1)//3,p)-1,p)==1 for a in range(2,50))
def control(mult):
    m,s=3,4
    f=[3]
    def add(p):
        nonlocal m,s
        assert p>f[-1] and p%3==1 and cert(p) and gcd(p+1,m)==1
        m*=p;s*=p+1;f.append(p)
    for p in range(7,2000,6):
        if not cert(p) or gcd(p+1,m)!=1:continue
        if s*(p+1)>=2*m*p:break
        add(p)
    A,S=m,s
    for _ in range(25):
        d=2*m-s
        assert d>0
        P=s//d
        k=len(f)-1
        step=6
        while step//2<=2*isqrt(P):step*=3
        if k%2==0:
            # Enforce the 2,5 parts of sigma and the whole
            # initial sigma with extra precision at 2 and 5.
            mod=S*(2*5)**(mult*k)
            for ell in (2,5):
                mod*=ell**(val(s,ell)+val(m-1,ell)+2)
            r=(s//2-1)*pow(m-s//2,-1,mod)%mod
            r+=mod*((1-r)*pow(mod,-1,step//2)%(step//2))
            stride=mod*(step//2)
            x=P-(P-r)%stride
            tries=0
            while x>max(P*9//10,f[-1]) and tries<200000:
                tries+=1
                if gcd(x+1,m)==1 and cert(x) and s-d*x>2:
                    add(x)
                    E=s-2*m
                    assert gcd(m,s)==1 and (E-2)%(2*mod)==0 and E>2
                    assert all(s*p<2*m*(p+1) for p in f)
                    assert prod(f)==m and prod(p+1 for p in f)==s
                    assert all(val(2*(m+1),ell)==val(s,ell) for ell in (2,3,5))
                    assert s%S==0 and (m+1)%(S//2)==0
                    assert E*x<2*m
                    return dict(mult=mult,omega=len(f),bits=m.bit_length(),
                        initial_bits=A.bit_length(),initial_sigma_bits=S.bit_length(),
                        modulus_bits=(2*mod).bit_length(),v2=val(s,2),v5=val(s,5),
                        accuracy=[val(E-2,p) for p in (2,3,5)],
                        excess_bits=E.bit_length(),relative_below_two_to_minus=(m//E).bit_length()-1,
                        primes=f,modulus=2*mod)
                x-=stride
        p=P+1+(-P)%step
        while gcd(p+1,m)!=1 or not cert(p):p+=step
        add(p)
    raise ArithmeticError('No control')
if __name__=='__main__':
    data=[control(i) for i in (1,)]
    print(json.dumps(data,indent=2))
