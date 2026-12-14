"""Recheck the rank search using the alternate two-prime inequality."""
import ctypes as ct
import os
import almostbox
from flint import fmpz
assert __debug__
U=ct.c_uint64
screen=ct.CDLL(os.environ['ALTLIB']).screen
screen.argtypes=[U,U,U,U,ct.POINTER(U),ct.c_int]
screen.restype=ct.c_int
def check(lo,hi,n,s,u,v,e):
    assert e==0
    l=((2*v-u)<<63)//v
    h=(((2*n-s)<<63)+n-1)//n
    assert 0<l<=h<2**64
    cap=min(hi-lo+1,100000)
    out=(U*cap)()
    size=screen(lo,hi,l,h,out,cap)
    return [p for p in out[:size] if fmpz(p).is_prime()]
almostbox.candidates=check
for t,kmax in [(1,6),(0,10)]:
    for k in range(1,kmax+1):
        almostbox.search(k,t,3000000)
