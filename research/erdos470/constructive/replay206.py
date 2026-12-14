"""Second exact replay. Integer units, descending supports, different cutoff."""
import math,itertools
assert __debug__
L=160
sieve=set(range(3,L,2))
for i in range(3,L,2):
    if i in sieve:sieve.difference_update(range(i*i,L,2*i))
def powers(p,B):
    a=[1]
    while a[-1]*p<=B:a.append(a[-1]*p)
    return a
def small(p):
    primes=sorted(r for r in sieve if r<p)
    for xs in itertools.product(*(powers(r,p-1) for r in primes)):
        V=math.prod(xs)
        S=math.prod((r*x-1)//(r-1) for r,x in zip(primes,xs))
        if V>1 and S>2*V-2:continue
        T=sum(V//d for d in range(1,p,2) if V%d==0)
        if (p-2)*T<=(2*p-8)*V or (p+1)*(S-T)>=2*V-T:continue
        for q in itertools.count(p+2,2):
            den=(p*q)**2
            num=(2*p*q-2)*(p-1)*(q-1)
            if p*T*den<=(num*(p+1)-2*den)*V:break
            if p*(S-T)*den>=(2*den-num)*V:continue
            if all(q%d for d in range(3,math.isqrt(q)+1,2)):yield p,q,V
rows=sorted(row for p in sieve if p<43 for row in small(p))
print(rows,flush=True)
assert len(rows)==8 and max(q for p,q,V in rows)<L
def replay(p,q):
    c=0
    P=powers(p,L);Q=powers(q,L)
    units=math.lcm(*range(1,L+1))
    choices=sorted(sieve-{p,q},reverse=True)
    for X,Y in itertools.product(P[1:],Q[1:]):
        for x,y in itertools.product(powers(p,X)[1:],powers(q,Y)[1:]):
            F=x*y; M=X*Y
            low=(p*X-1)*(q*Y-1)
            high=(p*X-(X!=P[-1]))*(q*Y-(Y!=Q[-1]))
            den=M*(p-1)*(q-1)
            if low>=2*den:continue
            B=units*(M//F)
            C=sum(d for d in range(1,L+1) if F%d==0)
            # Enumerate ratios j/F from divisors j of the actual clipped p,q part.
            D=[a*b for a in powers(p,X) for b in powers(q,Y)]
            cost={t:sum(B*F//(d*t) for d in D if d*t>F) for t in range(1,L+1,2) if math.gcd(t,p*q)==1}
            # d|M and t|units so division is exact.
            stack=[(1,0)]
            while stack:
                U,start=stack.pop()
                c+=1
                T=[d for d in range(1,L+1,2) if U%d==0]
                S=sum(B//d for d in T)
                W=sum(cost[d] for d in T)
                if S*low>=2*den*B or W>=B:continue
                assert (S*C+B-W)*high*F<=(2*F*B-2*(B-W))*den*C,(X,Y,x,y,U)
                for j in range(start,len(choices)):
                    z=choices[j]
                    for t in powers(z,L)[1:]:
                        if W+cost[t]>=B:break
                        stack.append((U*t,j+1))
    return c
for p,q,V in rows:print(p,q,replay(p,q),flush=True)
