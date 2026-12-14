"""Verify the example independently with just the Python standard library."""
from math import gcd, isqrt, prod
from pathlib import Path
import json
assert __debug__
def exponent(z,p):
    assert z>0
    a=0
    while not z%p:z//=p;a+=1
    return a
def prime(n):
    if n<=10**6:
        return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
    # An order modulo every prime divisor contains the full 3-part of n-1.
    t=n-1
    while t%3==0:t//=3
    assert ((n-1)//t)**2>n
    for a in range(2,50):
        v=pow(a,(n-1)//3,n)
        if v**3%n==1 and gcd(v-1,n)==1:return True
    return False
row,=json.loads(Path(__file__).with_name('moving470.json').read_text())
f=row['primes']
assert len(f)==74 and f==sorted(set(f)) and f[0]==3
assert all(prime(p) for p in f)
assert all((q+1)%p for p in f for q in f)
n=prod(f);s=prod(p+1 for p in f);e=s-2*n
assert n.bit_length()==7889 and e.bit_length()==5219 and e>2 and e<<2669<n
assert all(prod(q+1 for q in f if p!=q)<2*(n//p) for p in f)
A=prod(f[:56]);S=prod(q+1 for q in f[:56])
K=row['modulus']
assert (A.bit_length(),S.bit_length(),K.bit_length())==(468,469,925)
assert K%S==0 and K%(10**len(f))==0 and (e-2)%K==0
assert [exponent(e-2,p) for p in (2,3,5)]==[358,1,114]
assert [exponent(s,p) for p in (2,3,5)]==[160,0,21]==[exponent(2*n+2,p) for p in (2,3,5)]
print('Verified 74 primes, every cross-divisibility, every maximal deletion, 925-bit modulus and valuations.')
# Classify the actual excess using proper divisor intervals, independently of CRT.
ds=[1]
for p in f[:5]:
    ds += [p*d for d in ds]
m=prod(f[:5]);ds.remove(m)
t=sum(ds);bits=1
for d in ds:bits|=bits<<d
assert t==369253 and ((~bits)&((1<<(t//2+1))-1)).bit_length()==50
for p in f[5:]:
    assert t-99>=50*p and (p+1)*t-99>=m
    t,m=(p+1)*t+m,m*p
assert m==n and t==s-n and 50<=e<=t-50
print('The actual excess is represented. The control is pseudoperfect.')
