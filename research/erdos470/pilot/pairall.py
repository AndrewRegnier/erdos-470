from ctypes import CDLL,c_uint64 as U,c_int,POINTER
from pathlib import Path
import os
sieve=CDLL(os.environ['PAIRLIB']).candidates
sieve.argtypes=[U]*8+[POINTER(U),c_int]
sieve.restype=c_int
S=1<<48
def candidates(lo,hi,n,s,u,v,e):
    A=2*n*S//(2*n-s)
    B=(2*v*S-1)//(2*v-u)+1
    if max(hi,B//S)>=2**36 or hi-lo>=200000000:raise OverflowError(('range',lo,hi))
    cap=min(hi-lo+1,500000)
    out=(U*cap)()
    h=0 if e%2 else min(2*n//(e*hi),2**60)
    if not e%2 and not h:raise OverflowError("small core")
    k=sieve(lo,hi,*divmod(A,S),*divmod(B,S),e,h,out,cap)
    if k<0:raise OverflowError(('capacity',lo,hi))
    return out[:k]
