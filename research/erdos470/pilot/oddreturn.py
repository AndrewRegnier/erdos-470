"""Parity-restricted version of returntree with local square tests."""
from pathlib import Path
import sys
from math import gcd
from functools import lru_cache

@lru_cache(50000)
def testers(m):
    a=[]
    k=3
    while k*k<=m and k<150:
        if m%k==0:
            a.append(k)
            while not m%k:m//=k
        k+=2
    if m>1 and k*k>m:a.append(m)
    return a

def square(rad,m):
    if gcd(rad,m)>1:return False
    if m%8==0 and rad%8!=1:return False
    while m%2==0:m//=2
    return all(pow(rad,(p-1)//2,p)==1 for p in testers(m))

src=Path(__file__).with_name('returntree.py').read_text()
def replace(x,y):
    global src
    assert src.count(x)==1
    src=src.replace(x,y)
replace('x*=p','x*=p*p')
replace('((p,p*x),)','((p,p*p*x),)')
replace('if b%p:', '''if b%p and gcd(p+1,rad)==1 and (left>1 or
                        (square(rad*p,b*(p+1)*prod(q+1 for q,_ in box)))):''')
replace('from math import gcd','from math import gcd,prod')
exec(compile(src,'oddreturn-derived','exec'))
