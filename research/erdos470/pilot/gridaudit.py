"""Independent integer replay of complete rows of the conditional grid."""
from massgrid import U,build,f
from bisect import bisect_left
from random import Random
from math import prod
from fractions import Fraction as F
import sys
def ceil(a,b):return -(-a//b)
def audit(res,K,n):
    g,T=build(res,K)
    N=len(g)
    ii=[bisect_left(f.ps,x) for x in g]
    mass=[ceil((f.reach[r]-f.reach[l])*U,f.UNIT) for l,r in zip(ii,ii[1:])]
    mu=[ceil(f.mu[i]*U,f.UNIT) for i in ii]
    def value(k,h,j):return T[(k*N+h)*N+j]
    def look(budget,den,num,j):
        if num<=0:return U
        q=bisect_left(g,ceil(den,num))
        if q==N:return U
        return value(max(0,budget.bit_length()-1),q,j)
    seed=Random(470)
    rows=checks=0
    for k in range(K+1):
        for h in sorted(set([0,N-1]+seed.sample(range(N),min(N,n)))):
            rows+=1
            # Compute individual bin charges, then a backwards minimum.
            z=g[h]
            low=1 if h==0 else g[h-1]
            ans=0
            for j in reversed(range(N)):
                a=g[j]
                cap=U
                for b in range(24):
                    d=U*(a-b*z)
                    if d<=0:break
                    cap=min(cap,ceil(cap*mu[j]*a*z,d))
                if j==N-1:
                    ans=cap
                else:
                    b=g[j+1]-1
                    if mass[j] and b>min(low-1,2**k):
                        part=mass[j]
                        if k==0:ans=U
                        else:
                            e=1
                            while part>1:
                                budget=(2**k)//(b**e)
                                top,bot=(a*z,a+1-z) if e==1 else ((a-1)*z,a-z)
                                c=look(budget,top,bot,j)
                                if c==U:break
                                ans+=ceil(part*c,U)
                                part=ceil(part,a)
                                e+=1
                            ans+=part
                    ans=min(ans,cap)
                assert value(k,h,j)==max(ans,value(k,h-1,j) if h else 0)
                checks+=1
    print('rows',rows,'cells',checks)
if __name__=='__main__':
    audit(8,12,1000)
    audit(96,69,12)
