"""Exact examples of paired odd deficient and primitive abundant controls."""
from math import isqrt, lcm, log, gcd
from flint import fmpz
import sys,json
assert __debug__
def after(n):
    p=n+1+n%2
    while not fmpz(p).is_probable_prime():p+=2
    assert fmpz(p).is_prime()
    return p
def make(count):
    c,d=495,54;rows=[]
    for i in range(count):
        x=2*c//d
        shift=int(fmpz(x**263).root(500))
        p=after(x+shift)
        if p>=2*x-1:p=after(x+1)
        d=d*(p+1)-2*c;c*=p
        y=2*c//d
        L=isqrt(y*y//d)
        a=after(y-2*L);b=after(y+L)
        rows.append([p,a,b])
    print(json.dumps(rows))
def width(ds):
    s=g=0
    for t in ds:g=max(g,t-s);s+=t
    return g
# Find a witness by greedy division into a scaled and an unscaled layer.
def subset(layers,E):
    if len(layers)==1:
        ans={0:[]}
        for t in layers[0][:-1]:
            ans.update({s+t:a+[t] for s,a in ans.items()})
        return ans[E]
    ds=layers[-2];p=layers[-1][-1]//ds[-1]
    r=sum(ds[:-1]);a=[]
    if E>(p+1)*r-23:E-=ds[-1];a.append(ds[-1])
    for t in reversed(ds[:-1]):
        if E-p*t>=23:E-=p*t;a.append(p*t)
    assert 23<=E<=r-23
    return a+subset(layers[:-1],E)
def replay(rows):
    layers=[[i for i in range(1,496) if 495%i==0]]
    powers=[9,5,11]
    for i,(p,A,B) in enumerate(rows):
        ds=layers[-1]
        assert p>max(powers) and fmpz(p).is_prime()
        assert 2*p<=sum(ds[:-1])-45
        powers.append(p)
        ds=sorted(ds+[p*t for t in ds]);layers.append(ds)
        c=ds[-1];d=2*c-sum(ds)
        assert width(ds)==d and width(ds[:-1])==2
        if A<=p or (2*c-(A+1)*d)<23 or (2*c-(A+1)*d)>c-d-23 or B<=A:continue
        for a in (A,B):
            assert fmpz(a).is_prime()
            N=c*a
            divs=sorted(ds+[a*t for t in ds])
            E=sum(divs)-2*N
            assert width(divs[:-1])==2
            if a==B:
                assert E<0 and width(divs)==-E
                continue
            for q in powers+[a]:
                assert E<sum(t for t in divs if gcd(t,q)==1)
            s=sum(divs);r=1
            for k in divs:
                v=N//k;s-=v;r=lcm(r,k)
                if v>s-E:break
            assert r==N and k>=a
            witness=subset(layers,E)
            assert sum(witness)==E and len(witness)==len(set(witness)) and all(t<N and N%t==0 for t in witness)
            print(i,N.bit_length(),k.bit_length(),round(log(N)/log(k),6),len(witness),E*1000//isqrt(N),flush=True)
if sys.argv[1]=='make':make(int(sys.argv[2]))
else:replay(json.load(open(sys.argv[1])))
