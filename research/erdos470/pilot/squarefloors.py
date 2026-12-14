"""Finite local obstructions for the surviving square branches."""
from math import gcd,prod
from flint import fmpz
def allowed(q,a,e,p):
    s=(q**(a+1)-1)//(q-1)
    if gcd(s,15*p*e)>1:return False
    return all(pow(-2*e,(int(l)-1)//2,int(l))==1 for l,_ in fmpz(s).factor())
if __name__=='__main__':
    assert __debug__
    for p,e in [(11,7),(17,7),(19,7),(17,11),(19,11)]:
        print(p,e,[(q,next(a for a in range(2,50,2) if allowed(q,a,e,p))) for q in (3,5,p)])
        print('3 possible below 16:',[a for a in range(2,16,2) if allowed(3,a,e,p)])
    m=9*55**10
    s=13*((5**11-1)//4)*((11**11-1)//10)
    assert s*121>2*m*81 # a stronger check below for 3^4
    assert s*121>2*m*9*13
    assert s//(2*m-s)==142
    print('p=11 lower bound',m*prod(q*q for q in (149,151,157,163)))
