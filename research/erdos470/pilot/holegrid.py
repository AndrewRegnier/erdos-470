"""Exact finite controls for missing sums in A+rC."""
from itertools import product
from random import Random
assert __debug__

def verify(T,V,r,A,C):
    a=T+1-A.bit_count()
    c=V+1-C.bit_count()
    k=max(1,(T+1)//r)
    classes=[list(range(j,V+1,k)) for j in range(k)]
    grid=set(min(classes,key=lambda g:sum(1 for i in g if not (C>>i)&1)))|{0,V}
    intact=actual=0
    for i in grid:
        intact|=((1<<(T+1))-1)<<(r*i)
        if (C>>i)&1:actual|=A<<(r*i)
    gap=V*max(0,r-T-1)
    assert T+r*V+1-intact.bit_count()<=gap
    loss=T+r*V+1-actual.bit_count()
    assert k*(loss-gap)<=(V+3*k)*a+(T+1)*c
    assert (loss-gap)*(T+1)<=(2*r*V+3*(T+1))*a+2*r*c*(T+1)

def sets(t):
    return [(1<<t)|1|(i<<1) for i in range(1<<(t-1))]
n=0
for t,v in product(range(1,8),repeat=2):
    for a,c,r in product(sets(t),sets(v),range(1,11)):
        verify(t,v,r,a,c)
        n+=1
print('exhaustive endpoint sets',n)
rng=Random(470)
for i in range(2000):
    t,v,r=[rng.randrange(1,301) for _ in range(3)]
    def sample(j):return rng.getrandbits(j)|1|(1<<j)
    verify(t,v,r,sample(t),sample(v))
print('random endpoint sets',i+1)
