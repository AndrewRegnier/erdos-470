"""Finite checks of the unequal-difference construction in roughconstant.md.
This is an illustration. No finite trial proves the asymptotic theorem.
"""
from math import prod, isqrt
from itertools import combinations


def prime(n):
    while not all(n % d for d in range(2, isqrt(n)+1)):
        n += 1
    return n


def run(P, count, delta):
    C = 2925
    proper = [d for d in range(1,C) if C % d == 0]
    bits = 1
    for d in proper:
        bits |= bits << d
    T = sum(proper)
    values = [v for v in range(T+1) if bits >> v & 1]
    G = max(y-x for x,y in zip(values,values[1:]))
    R = 1+max(x for x in range(T//2) if not bits >> x & 1)
    W = T-2*R+1
    left = [prime(P+20*i) for i in range(count)]
    right = [prime(x+delta-4*i) for i,x in enumerate(left)]
    bands = left+right
    if len(set(bands)) != 2*count or max(bands)>=2*P:
        return
    t = prod(bands)
    seen = {1}
    for j in range(1,count+1):
        for sel in combinations(range(count),j):
            H = prod(right[i]-left[i] for i in sel)
            if H*G > W:
                return
            plus = minus = 0
            for mask in range(1<<j):
                scale = prod((right if mask>>k&1 else left)[i] for k,i in enumerate(sel))
                assert scale not in seen
                seen.add(scale)
                if (j-bin(mask).count("1"))%2:
                    minus += scale
                else:
                    plus += scale
            assert plus-minus == H
            R += T*minus
            W += T*H
    scales = sorted(prod(s) for j in range(len(bands)) for s in combinations(bands,j))
    i = 0
    repairs = []
    while i < len(scales):
        z = scales[i]
        if z not in seen:
            if W < G*z:
                return
            W += z*T
        if C*z > W:
            if i+1 == len(scales):
                return
            x = scales[i+1]
            if x in seen or x >= 2*z or W < G*x:
                return
            repairs.append((z,x))
            W += T*x
            assert W >= C*z
            W += C*z
            assert W >= C*x
            W += C*x
            i += 2
        else:
            W += C*z
            i += 1
    assert W+2*R-1 == (C+T)*(prod(q+1 for q in bands)-t)
    return bands, len(scales), R, W, repairs


if __name__ == '__main__':
    assert __debug__
    primes, count, radius, width, repairs = run(2500, 6, 1190)
    assert count == 4095 and len(repairs) == 1 and radius < prod(primes)
    print('proper scales', count, 'paired repairs', len(repairs))
    print('radius', radius, 'length', width)
