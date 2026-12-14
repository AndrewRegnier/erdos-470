"""Finite controls for the size partition and almost-perfect rank bounds."""
from math import prod
from collections import Counter
from fractions import Fraction
from flint import fmpz
assert __debug__

# Model the exact sizes as powers of a common base with P equal to base^10.
def partition(parts):
    if parts[0]>=2:return 'single'
    total=0
    for v in parts:
        total+=v
        if total>=2:break
    if total<=3:return 'intermediate'
    assert parts[0]+parts[1]>3 and parts[1]>1
    return 'pair'
def lists(cap,remaining,acc):
    if sum(acc)>=4:
        yield acc
        return
    for x in range(1,min(remaining,cap)+1):
        yield from lists(x,remaining-x,acc+[Fraction(x,4)])
print(Counter(partition(parts) for parts in lists(10,30,[])))

# Direct arithmetic controls for primality, unitary reduction and D=1.
def S(q,a):return sum(q**i for i in range(a+1))
def chi2(q):return pow(2,(q-1)//2,q)
def allowed(q,b):
    s=S(q,2*b)
    return all(chi2(int(r))==1 for r,_ in fmpz(s).factor())
ps=[5,7,11,13,17,19,23,29,31,37,41]
def sat(qs):return prod(Fraction(p,p-1) for p in qs)
assert sat(ps[:6])+Fraction(1,25)<2
for qs in [ps[:5]+[23,29],ps[:6]+[41]]:
    assert sat(qs)+Fraction(1,(5*7*11)**2)<2
for q in [7,11,13,17,19]:
    assert not allowed(q,1)
    print(q,S(q,2),[int(r) for r,_ in fmpz(S(q,2)).factor() if chi2(int(r))!=1])
for r in [23,29,31,37]:
    qs=ps[:6]+[r]
    exps=[2 if r<=29 else 4,4,4,4,4,4,2]
    assert prod(S(q,e) for q,e in zip(qs,exps))>2*prod(q**e for q,e in zip(qs,exps))
assert S(5,2)==31
assert sat(ps[:6]+[37])*Fraction(124,125)+Fraction(1,(5*7*11)**2)<2
print('D=1 seven-prime controls pass')
