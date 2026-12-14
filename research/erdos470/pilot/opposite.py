"""Replay the opposite-root obstruction. No external dependencies."""
from collections import Counter
from math import gcd, isqrt
from uniformorder import orders, primes, sf


def predicted(j, f, k, h):
    # Eligible for a simultaneous square, including parity in the original equation.
    return j%2 and (k-(2 if f%2 else 1))%(2*h)==0


def paired():
    rs=primes(5000)
    count=Counter()
    top=0
    for h in range(3,40,2):
        witnesses=[]
        for r in rs:
            if (r-1)%h: continue
            nonsquares=set(range(r))-{i*i%r for i in range(r)}
            witnesses.append((r,list(orders(r,h)),nonsquares))
            if len(witnesses)==6: break
        for j in range(1,8):
            for f in range(1,8):
                if gcd(j,f)>1: continue
                for k in range(2,2*h+2):
                    if (j*k-f)%2!=1: continue
                    if predicted(j,f,k,h):
                        count['exceptional residue']+=1
                        continue
                    for r,roots,ns in witnesses:
                        if any((j*sum(b**i for i in range(k))-f*b)%r in ns
                               for z in roots for b in (z,-z)):
                            count['witnessed']+=1
                            top=max(top,r)
                            break
                    else: raise AssertionError((j,f,k,h))
    print(count,'max tester',top)


def decompositions():
    limit=1000000
    sigma=[0]*(limit+1)
    for i in range(1,limit+1,2):
        for n in range(i,limit+1,2*i): sigma[n]+=i
    count=Counter()
    for n in range(3,limit+1,2):
        e=sigma[n]-2*n
        if e<=0: continue
        u=n
        while u>1:
            p=next((q for q in range(3,isqrt(u)+1,2) if u%q==0),u)
            a=0
            while u%p==0:
                u//=p
                a+=1
            P=p**a
            m=n//P
            G=(P*p-1)//(p-1)
            j,rem=divmod(2*m+e*p,G)
            assert rem==0
            g=gcd(j,e)
            if sf(2*sf(m)*g)!=1: continue
            J,F=j//g,e//g
            assert g%2==0 and (2*m)%g==0
            assert sf(2*m//g)==1 and 2*m//g==J*G-F*p
            assert (J*(a+1)-F)%2==1
            if a==1:
                if J==F:
                    assert J==1 and sigma[m]==2*m
                else:
                    assert (2*m//g-J)//(J-F)==p
                if J<F:
                    assert p<J
                    count['negative slope']+=1
                count['a=1']+=1
            else:
                count['a>1']+=1
                if J%2==0: count['even J with a>1']+=1
    print(count)


if __name__=='__main__':
    paired()
    decompositions()
