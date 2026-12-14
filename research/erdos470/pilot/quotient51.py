"""Exact checks for quotient51.md; no external libraries."""
from math import isqrt
assert __debug__
assert all((a*a+2)%5 for a in range(5))
assert 101**2-102*10**2==1
assert 6**2<=77*102//204<7**2
seeds={(x,z) for z in range(1,7) for x in range(-61,62) if x*x-102*z*z==-77}
assert seeds=={(5,1),(-5,1),(29,3),(-29,3)}
print('balanced seeds',sorted(seeds))
assert all((5*x-26)%51 for x in (29,-29))
# Forward signed parametrization
M=3*29*31*51
x,z=-5,1
hits=[]
for i in range(30):
    assert (5*(-1)**i*x-26)%51==0
    q=(5*(-1)**i*x-26)//51
    if (51*q*q+q-1)%31==0:
        hits.append(i)
        print(i,z%3,q%29,(50*z*z*q*q-3)%29)
        assert z%3==0 or (50*z*z*q*q-3)%29==0
    x,z=(101*x+1020*z)%M,(10*x+101*z)%M
assert hits==[7,13,23,29]
# Only x mod 29*31 and z mod 3*29 are needed.
assert (x+5)%(29*31)==0 and (z-1)%(3*29)==0
assert (z-1)%31==0 and (x+5)%3==0
# Independent backward traversal, both seed signs, no parity shortcut.
# q mod 29*31 from inverse of 51. Test x mod 51 separately.
mod=51*29*31
for x0,z0 in sorted(seeds):
    x,z=x0,z0
    for i in range(30):
        if (5*x-26)%51==0:
            q=(5*x-26)*pow(51,-1,29*31)%(29*31)
            assert (51*q*q+q-1)%31 or z%3==0 or (50*z*z*q*q-3)%29==0
        x,z=(101*x-1020*z)%mod,(101*z-10*x)%mod
    assert (x-x0)%mod==0 and (z-z0)%(3*29*31)==0
print('backward checks passed')
assert pow(8*75,18,37)==36 and (74*226)%37**2!=0
for p,k in [(3,6),(29,3),(31,15)]:
    x,z=1,0
    for _ in range(k):x,z=(101*x+1020*z)%p,(10*x+101*z)%p
    assert (x,z)==(1,0)
print('unit periods and quotient 75 passed')
