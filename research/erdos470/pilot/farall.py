"""Exact combinatorial checks of farall.md, no Lean dependencies."""
from collections import Counter
from math import comb
assert __debug__
def low(n): return n&-n
def mul(a,b):
    z=0
    while b:
        if b&1:z^=a
        a<<=1
        b>>=1
    return z
def rem(a,b):
    while a and a.bit_length()>=b.bit_length():
        a^=b<<(a.bit_length()-b.bit_length())
    return a

def parts(n,start=1,g=1,es=()):
    if not n:yield g,es
    for e in range(start,n+1):
        yield from parts(n-e,e,mul(g,(2<<e)-1),es+(e,))

def check(limit):
    counts=Counter()
    for h in range(3,limit+1):
        for q,es in parts(h):
            for odd in [0,1]:
                if len(es)<5-2*odd:continue
                t=h+odd
                g=mul(q,1+2*odd)
                f=g^(1<<t)
                counts['patterns']+=1
                if rem((1<<t)+1,f): continue
                a=f.bit_length()-1
                b=t-a
                assert t%b==0 and mul(g,1+(1<<b))==(1<<(t+b))+1
                if b<2+odd or b>h:continue
                counts['reciprocal']+=1
                if b==t:
                    assert not odd
                    H=low(t)
                    assert H>=4,(es,H,t)
                    counts['linear']+=1
                    continue
                T=t+b
                H=low(T)
                u=T//H
                assert H>=4
                if u==1:
                    assert b+1-odd<H//2
                    counts['power']+=1
                else:
                    assert sum(low(e+1) for e in es if (e+1)%u==0)+(low(b) if b%u==0 else 0)==H
                    if (u-1)*H//2<=b+1-odd:
                        if (u,H,b)==(3,4,3):counts["small"]+=1;continue
                        assert u==3 and not odd and es==(2,)*H and b==H and H>=8,(es,H,u,b,odd)
                        counts['squares']+=1
                    else:counts['roots']+=1
    print(dict(counts))
check(36)
for H in (8,16,32,64,128,256,512):
    # Phi^H modulo four, top two perturbation coefficients and middle obstruction
    q=[1]
    for _ in range(H):
        q=[sum(q[max(i-2,0):i+1])%4 for i in range(len(q)+2)]
    assert q[2*H-1]==q[2*H-2]==0 and q[3*H//2]==2
    for a in (0,1):
        for c in (0,1):
            assert comb(H,H//2)%4==2
            assert (comb(H,H//2)+2*c*comb(H+1,H//2))%4==2
print('boundary square and binomial checks passed')

# Independent local check by expanding geometric sums directly modulo four.
tests=0
for q in (2,4,8,16,32,64):
    for u in (1,3,5,7,9):
        # coefficient ring Z/4 for u=1, otherwise quotient by 1+...+z^(u-1)
        # represent z as a cyclic shift, then test equality of all coefficients
        for k in (1,3):
            for shift in (0,2):
                p=[[0]*u for _ in range(q)]
                for _ in range(q*u):
                    for j in reversed(range(q)):
                        row=p[j]
                        p[j]=[(k*row[i-1]+shift*row[i]+(k*p[j-1][i] if j else int(i==0)))%4 for i in range(u)]
                for j,row in enumerate(p[:q-(u==1)]):
                    modulus=4 if j<q//2-(u==1) else 2
                    assert all((v-(row[0] if u>1 else 0))%modulus==0 for v in row)
                    tests+=1
print('local expansion tests',tests)
