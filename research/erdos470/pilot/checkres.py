from flint import fmpz
from math import isqrt
def check(e,j,p,k):
    L=720720
    a=k*2
    bad=[]
    for q in range(3,500,2):
        if q==p or not fmpz(q).is_prime() or 2*L%(q-1):continue
        for b in range(1,16):
            mod=q**b
            if 2*L%((q if p%q==1 else q-1)*q**(b-1)):break
            v=(j*((pow(p,a+1,mod*(p-1))-1)//(p-1))-e*p)%mod
            if v:
                if b%2==0:return ('odd',q,b)
                if b>1:
                    S=(q**b-1)//(q-1)
                    for r,t in fmpz(S).factor():
                        r=int(r)
                        if r==p or (2*L)%(r-1):continue
                        if (j*pow(p,a,r)-e*(p-1))%r:return ('sigma',q,b,r)
                break
    return None
if __name__=='__main__':
 for l in open("universalq.log"):
    if not l.startswith('hit'):continue
    e,j,p,c,k,last=map(int,l.split()[1:])
    x=(j*(1 if not k else 1+p+p*p)-e*p)//2
    print(e,j,p,k,isqrt(x),isqrt(x)**2==x,check(e,j,p,k))
