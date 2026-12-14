"""Rational checks for pellfilter.md. Run after the two C++ sieves."""
from pellthree import F, logbounds, primes, base, tail, lower, gcd
head=(base/'pellfilter.log').read_text().split()
assert head[1:6:2]==['10000000','720720','664579']
assert head[13]=='1000000000000000' and head[17]=='141336'
mass=F(int(head[11]),int(head[13]))+F(int(tail[6]),int(tail[8]))
# Bound logs of 10 and 2.5 by range reduction.
l,u=logbounds(F(2))
s,t=logbounds(F(5,4))
assert 10*(3*l+s)>23 and 16*(3*u+t)+u+t<F(3776,100)
B,C=10**10,25*10**15
a,b=F(50021,100000),F(49979,100000)
assert F(4,840*23)<a-F(1,2)==F(1,2)-b
upper=mass+F(B,B-1)*(a*logbounds(F(3776,2300))[1]+(a-b)/23)
count=(b*C-a*B)/F(3776,100)
assert upper<F(693,1000)<lower and count>330*10**12
print('mass',float(mass),'upper',float(upper),'count lower',int(count))
# Direct comparison of the scalar power test with actual hits.
tests=0
for r in primes(2000)[3:]:
    if pow(-5,(r-1)//2,r)!=1:continue
    x,y=1,0
    orbit=[]
    while True:
        orbit.append((x,y))
        x,y=(5*x+12*y)%r,(2*x+5*y)%r
        if not y:break
    D=len(orbit)
    g=gcd(720720,D)
    hits={i%g for i,(x,y) in enumerate(orbit) if x==y}
    projected=set()
    for i,(x,y) in enumerate(orbit[:g]):
        a0,b0=6*y-x,x-y
        u,v=1,0
        for _ in range(D//g):u,v=(u*a0+6*v*b0)%r,(v*a0+u*b0)%r
        if not v:projected.add(i)
    assert hits==projected
    tests+=1
print('projection comparisons',tests)
def cycle(r):
    x,y=-1,1
    while True:
        yield x,y
        x,y=(5*x+12*y)%r,(2*x+5*y)%r
        if (x,y)==(r-1,1):return
def zeros(r,d,i):
    rows=list(cycle(r))
    assert len(rows)%d==0
    assert all((y==0)==(j%d==i) for j,(_,y) in enumerate(rows))
zeros(7,4,3)
zeros(23**2,253,9)
zeros(47,23,9)
for r in (7,292561):
    rows=list(cycle(r))
    assert len(rows)%2==0
    for i,(x,y) in enumerate(rows):
        q=((-1)**i*x-2)*pow(3,-1,r)%r
        assert (3*q*q+q-1)%r
    print('excluded divisor',r,'period',len(rows))
assert (23**3-1)//22%7==0 and (23**5-1)//22==292561
assert 3*logbounds(F(2))[1]+t<F(2303,1000)
assert 4*(b*C-a*B)>216*10**14*F(2303,1000)
