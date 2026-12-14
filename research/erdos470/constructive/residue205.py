"""Counterexample tests for multiples of three on proper gap-two lists."""
from math import isqrt
def div(n):
    d=[u for u in range(1,isqrt(n)+1) if n%u==0]
    return d+[n//u for u in d[::-1] if u*u<n]
count=0
for n in range(225,2000000,450):
    ds=div(n)[:-1]
    s=0
    for t in ds:
        if t>s+2:break
        s+=t
    else:
        if s%3:continue
        count+=1
        b=1
        for t in ds:b|=b<<t
        holes=((1<<(s+3))-1)//7&~b
        if holes:
            print(n,(holes&-holes).bit_length()-1,ds,flush=True)
            if count>=5:break
print(count)
