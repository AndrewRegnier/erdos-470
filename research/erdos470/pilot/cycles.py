"""Force very large exponent gaps with independent prime periods."""
from flint import fmpz
from math import prod,isqrt,gcd
from functools import cache
import sys
L=720720
@cache
def moduli(t):
    return [1+d*t for d in divisors if (d*t)%2==0 and fmpz(1+d*t).is_prime()]
divisors=[d for d in range(1,L+1) if L%d==0]
def forced(p,e,j,a,t):
    # a is an exponent, not a half-exponent. Actual exponent = a + L*h.
    alive=list(range(1,t))
    for r in moduli(t):
        if p%r in (0,1):continue
        step=pow(p,L,r)
        if step==1:continue
        inv=pow(p-1,-1,r)
        u=2*j*pow(p,a+1,r)*inv%r
        v=-2*(j*inv+e*p)%r
        alive=[h for h in alive if pow((u*pow(step,h,r)+v)%r,(r-1)//2,r)!=r-1]
        if not alive:return True
    return False
def hits():
    seen=set()
    for l in open('universalq.log'):
        kind,*z=l.split()
        if kind=='row':
            e,j,*counts=map(int,z)
            assert len(counts)==9 and sum(counts)==664578-sum(j%p==0 and fmpz(p).is_prime() for p in range(3,102,2))
            assert counts[-1]==sum(row[:2]==(e,j) for row in data)
            seen.add((e,j))
        else:
            e,j,p,c,k,last=map(int,z)
            if last==388080:
                assert (e,j,p,k,c)==(11,73,5,0,2)
                r=2003
                assert fmpz(r).is_prime() and (2*L)%(r-1)==0
                z=2*(j*(pow(p,2*last+1,r)-1)*pow(p-1,-1,r)-e*p)
                assert pow(z,(r-1)//2,r)==r-1
                last=k;c=1
            assert k in (0,1) and c<=2 and last in (k,k+L//2)
            assert c==1+(last!=k)
            a=2*k
            m=(j*((p**(a+1)-1)//(p-1))-e*p)//2
            assert m>0 and isqrt(m)**2==m
            if a:
                assert prod((int(q)**(b+1)-1)//(int(q)-1) for q,b in fmpz(m).factor())!=j*p**a-e*(p-1)
            data.append((e,j,p,a))
    assert seen=={(e,j) for e in (7,11) for j in range(1,102,2)}
    return data
data=[]
if __name__=='__main__':
    assert __debug__
    ts=[t for t in range(17,int(sys.argv[1])+1,2) if fmpz(t).is_prime() and L%t]
    for e,j,p,a in hits():
        good=[t for t in ts if forced(p,e,j,a,t)]
        B=L*prod(good)
        print(e,j,p,a,len(good),len(str(B))-1,B,flush=True)
