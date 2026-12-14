"""Verify the forced Pell-index primes and the complementary rank sum."""
from math import gcd,prod
from fractions import Fraction as F
from flint import fmpz
import sys,json
sys.path.insert(0,'..')
from twin_index_support import log_upper,log_interval
assert __debug__
B=10**7
D=70000
scale=10**10
seeds=(3,5,11,13,17,19,23,31)

def orbit():
    # Separate cycles for twin primality and multiples of seven.
    for mod,period in [(35,16),(13,14)]:
        y=x=1
        for n in range(1,period,2):
            if mod==35:
                assert (3*y-2)%5==0 or (3*y-4)%7==0 or (3*y*y-2*y-2)%7
            if mod==13 and n%7==0: assert (3*y-4)%13==0
            y,x=(5*y+4*x)%mod,(6*y+5*x)%mod
        assert (y,x)==(1,1),(mod,y,x)

def zero(d,r):
    # beta^d via powering a+b*beta with beta²=10 beta−1.
    a,b,c,h=1,0,0,1
    while d:
        if d&1:a,b=(a*c-b*h)%r,(a*h+b*c+10*b*h)%r
        c,h=(c*c-h*h)%r,(2*c*h+10*h*h)%r
        d//=2
    return (a,b)==(1,0)

def forbidden(t):
    if t==7 or fmpz(7).jacobi(t)==-1:return True
    if t<5 or not fmpz(t).is_prime():return False
    z=int(fmpz(7).sqrtmod(t))
    assert (z*z-7)%t==0
    return all(pow(6*(5+2*w),(t-1)//2,t)==t-1 for w in (z,-z))

def certificates():
    data=json.load(open('twinweb.cert'))
    assert set(map(int,data))==set(seeds)
    for p in seeds:
        v=p
        rows=data[str(p)]
        assert len(rows)==199
        for d,r,t in rows:
            assert d>1 and v%d==0 and r>3 and v%r and fmpz(r).is_prime()
            assert zero(d,r) and not zero(d,r*r)
            assert t>1 and (r*r+r+1)%t==0 and forbidden(t)
            v*=r
        assert v>10**534
        print('seed',p,'forced primes',len(rows)+1,'product bits',v.bit_length(),flush=True)

def sieve():
    a=bytearray([1])*(B+1)
    for i in range(2,3163):
        if a[i]:a[i*i::i]=bytes((B-i*i)//i+1)
    return [p for p in range(2,B+1) if a[p]]

def small(ps):
    count=paid=total=0
    mask=7*prod(seeds)
    tests=[t for t in ps[:100] if t%3==1 and forbidden(t)]
    for r in ps:
        if r%12 not in (1,11):continue
        d=r-(1 if r%8 in (1,7) else -1)
        while (v:=gcd(d,2*mask))>1:d//=v
        if d==1 or not zero(d,r):continue
        count+=1
        s=r*r+r+1
        if (fmpz(7).jacobi(s)!=1 or any(s%t==0 for t in tests)) and not zero(d,r*r):
            paid+=1
            if paid>199:continue
        total+=(scale+r-2)//(r-1)
    print('small primes',count,'chargeable',paid,'upper units',total,flush=True)
    return F(total,scale)

def large(ps):
    for u in (1,5,7,11):
        js=[j for j in range(1,13) for e in (-1,1)
            if (2*j*u+e)%12 in (1,11) and ((2*j*u+e)%8 in (1,7))==(e==1)]
        assert js in ([6,7,11,12],[1,5,6,12])
    assert F(63,20)**14<B and F(63,20)**8<2*D-1
    assert F(63,20)**2>5 and (F(63,20)**2-5)**2>24
    cap=F(32,10**6)
    assert (cap-F(4,B))**2>F(5,6)**2*F(4,14*23*B)
    assert F(10,14*B)<cap
    assert (log_upper(D)+2)/(6*(D-1))<cap
    assert 5*log_interval(F(1,3))[0]>F(67,20)
    assert log_interval(F(47,147),3)[0]>F(33,50)
    bases=[p for p in ps[:300] if p not in (2,7)+seeds][:199]
    assert len(bases)==199
    assert prod([p for p in ps[:300] if p not in (2,7)+seeds][:200])>7*10**533
    assert F(3,1)**4>10
    # The only positive local minimum of 5t/6−log(1+t²).
    lo,hi=F(186,100),F(187,100)
    assert 0<5*lo-6 and (5*lo-6)**2<11<(5*hi-6)**2
    assert log_interval(hi**2/(2+hi**2))[1]<F(5,6)*lo
    logs={p:log_upper(p) for p in bases}
    total=prod(F(p,p-1) for p in bases)*(2+sum(logs[p]/(p-1) for p in bases))
    rows=[(1,F(0))]
    for p in bases:
        more=[(d*p,v+logs[p]) for d,v in rows if d*p<=D]
        while more:
            rows+=more
            more=[(d*p,v+logs[p]) for d,v in more if d*p<=D]
    total-=sum((2+v)/d for d,v in rows)
    bound=(len(rows)-1)*cap+F(D,6*(D-1))*total
    print('rank vectors',len(rows)-1,'large upper units',-(-bound.numerator*scale//bound.denominator))
    return bound

if __name__=='__main__':
    orbit()
    certificates()
    ps=sieve()
    bound=small(ps)+large(ps)
    print('total upper units',-(-bound.numerator*scale//bound.denominator))
    assert bound<F(33,50)
