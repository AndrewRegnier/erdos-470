"""Finite inputs for the covered-prefix argument with core 3²7²11²13²."""
from itertools import product
from math import prod

def verify():
    ps=(3,7,11,13)
    m=prod(p*p for p in ps)
    ds=sorted(prod(p**a for p,a in zip(ps,es)) for es in product(range(3),repeat=4))
    S=sum(ds)
    T=S-m
    assert m==9018009 and S==2*m-819 and m%819==0
    bits=1
    for d in ds[:-1]:
        bits|=bits<<d
    # Reflection in the total T covers the entire upper half as well.
    raw=bits.to_bytes((T+8)//8,'little')
    holes=[v for v in range(T//2+1) if not (raw[v//8]>>(v%8))&1]
    assert holes==[2,5,6]
    excesses=[]
    for p in ps:
        e=S//(1+p+p*p)*(1+p+p*p+p**3)-2*m*p
        assert 7<=e<=T-7
        excesses.append(e)
    # If 273 distinct remaining primes all exceed the layer width,
    # their spacing modulo six puts their reciprocal sum below 273/X.
    X=2*m//3
    offsets=[3*i-278 for i in range(273)]
    assert min(offsets)==-278 and sum(offsets)>0
    assert sum(x*x for x in offsets)<(X-278)*sum(offsets)
    assert 4*(T-13)>3*m and 272*6*m <819*(m+T-13)
    print('core',m,'deficiency',2*m-S,'holes',holes,'repeat excesses',excesses)
    print('spacing certificate',sum(offsets),sum(x*x for x in offsets),'X>=',X)

if __name__=='__main__':
    verify()
