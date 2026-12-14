from ctypes import CDLL,c_uint64 as U,c_int,POINTER
from pathlib import Path
import os
sieve=CDLL(os.environ['PAIRLIB']).candidates
sieve.argtypes=[U]*7+[POINTER(U),c_int]
sieve.restype=c_int
S=1<<48
def candidates(lo,hi,n,s,u,v,e):
    A=2*n*S//(2*n-s)
    B=(2*v*S-1)//(2*v-u)+1
    if max(hi,B//S)>=2**36 or hi-lo>=200000000:raise OverflowError(('range',lo,hi))
    cap=min(hi-lo+1,500000)
    out=(U*cap)()
    k=sieve(lo,hi,*divmod(A,S),*divmod(B,S),e,out,cap)
    if k<0:raise OverflowError(('capacity',lo,hi))
    return out[:k]
