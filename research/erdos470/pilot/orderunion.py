"""Finite controls for the union over all exponent residues."""
from math import isqrt
from itertools import product

def primes(n):
    return [r for r in range(2,n+1) if all(r%d for d in range(2,isqrt(r)+1))]

def orders(h,r):
    for b in range(2,r):
        if pow(b,h,r)==1:
            yield b

def replay():
    testers = primes(20000)
    for e,j in product((2,3,5,6),(1,3)):
        for h in (7,11,13,17,19,23):
            first = [None]*h
            for r in testers:
                if (r-1)%h: continue
                for b in orders(h,r):
                    g = 0
                    for k in range(h):
                        if first[k] is None and pow(2*(j*g-e*b),(r-1)//2,r)==r-1:
                            assert (2*(j*sum(b**i for i in range(k+h))-e*b))%r not in {
                                x*x%r for x in range(r)}
                            first[k] = (r,b)
                        g = (g*b+1)%r
                if all(first): break
            assert all(first)
            print(e,j,h,max(r for r,b in first))
if __name__ == '__main__':
    replay()
