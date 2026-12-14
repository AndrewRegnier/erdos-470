"""Exact finite controls for the rough-size and terminal-prime argument."""
from math import gcd,prod
from collections import Counter
from linearrough import primes
assert __debug__
costs={}
for a in range(15):
    if gcd(a,15)!=1:continue
    # A rough odd square is a unit square mod 15.
    for e in range(2,16,2):
        s=sum(a**i for i in range(e+1))
        if gcd(s,15)==1:
            costs[a]=e
            break
assert all(gcd(2*x*x-1,15)==1 for x in range(15) if gcd(x,15)==1)
assert Counter(costs.values())=={2:4,4:3,6:1}
print('residue costs',costs)
# L^8 = 2^4 4^3 6, A = 2^(5577/10000)
assert prod(costs.values())**1250 > 2**15577
assert 2**15577 * 1000**10000 < 2944**10000
assert prod(costs.values())*1000**8>2944**8
print("2A < 2.944 < L")
counts=Counter()
for m in range(301,1001,4):
    for D in range(2,21):
        s=2*m-D
        for q in primes(D+25,s//D+30):
            for power in (1,2):
                if power==2 and D*q<=s:continue
                E=s-D*q if power==1 else s-q*(D*q-s)
                if E<=0:continue
                if power==2:assert D!=2 and q*D<2*m
                R=12
                def fits(t):return R<=t<=m-D-R or m+R<=t<=s-R
                if E<R:counts['small']+=1
                elif fits(E):counts['direct']+=1
                else:
                    assert fits(E-q),(m,D,q,power,E)
                    counts['shift',power]+=1
print(counts)
