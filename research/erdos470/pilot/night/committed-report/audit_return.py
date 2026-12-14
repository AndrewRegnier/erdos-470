"""Independent FLINT audit of firstreturn and exact p^2 q extension."""
from flint import fmpz
from math import gcd,isqrt,prod
from pathlib import Path
import json
assert __debug__
m=11394858467363990592595753006788175282779291
facts=[(int(p),e) for p,e in fmpz(m).factor()]
assert len(facts)==12 and prod(p**e for p,e in facts)==m
s=int(fmpz(m).divisor_sigma(1))
h=gcd(s,2*m)
a,b=2*m//h,s//h
d=a-b
P=b//d+1
if P%2==0:P+=1
assert d>1 and d*(P-1)>b and d*(P-2)<=b
# F_j = [p^j (d(p-1)-b)+b]/(p-1) > d for j>=1
cert=json.loads((Path(__file__).resolve().parent.parent/'firstreturn.json').read_text())['counts']
assert all(int(cert[key])==v for key,v in dict(minimum_new_primes=h//2+5,minimum_first_prefix=m*P**3,minimum_fresh_prime=P,conditional_cap=9*h//10,conditional_excess_power=88*(h//2+2)).items())
assert m*P**3-h>10**88 and 998*m*P**3>1000*10**88 and 2*(m*P**3-1)>h*h
# Verify the proper divisor seed independently, using an exact bitset through 4096.
ds=[1]
for p,e in facts:ds=[u*p**i for i in range(e+1) for u in ds]
ds.sort()
assert ds.pop()==m and sum(ds)==s-m
bits=1
total=gap=0
for x in ds:
    gap=max(gap,x-total)
    if total<4096:
        bits|=bits<<x
        if total+x>=4096:
            size=total+x-37
            assert (bits>>19)&((1<<size)-1)==(1<<size)-1
    else:assert x<=total-37
    total+=x
assert gap==3
for p,e in facts:
    assert 19<=int(fmpz(m*p).divisor_sigma(1))-2*m*p<=total-19
def divisors(N,fs):
    assert prod(p**e for p,e in fs)==N and all(fmpz(p).is_prime() for p,e in fs)
    ds=[1]
    for p,e in fs:ds=[t*p**i for t in ds for i in range(e+1)]
    assert len(set(ds))==len(ds)
    return ds
K=a*b+d
D=divisors(K,[(int(p),e) for p,e in fmpz(K).factor()])
assert len(D)==int(cert['pair_divisors'])==32
assert not any((z+b)%d==0 and (K//z+b)%d==0 for z in D if z<=isqrt(K))
# For u=p^2 q the denominator F=dp^2-bp-b must divide the resultant below.
C=a*b
N=d*((C+d)**2+b*C)
fs=[3,1127167,15962168407,17015398171,304363651777,2288141614632129103935911,3714877318555734630011854096939]
divs=divisors(N,[(p,1) for p in fs])
assert len(divs)==128
for z in divs:
    delta=b*b+4*d*(b+z)
    r=isqrt(delta)
    if r*r==delta and (r+b)%(2*d)==0:
        p=(r+b)//(2*d)
        assert p<P or (b*(p*p+p+1)+1)%z
print('PASS',len(ds),'proper divisors,',len(D),'pair factors,',len(divs),'quadratic factors', 'h=',h)
