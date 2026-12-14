"""Offline controls. Use Python 3.10+ with assertions on."""
from hashlib import sha256
from pathlib import Path
from math import isqrt, gcd, prod
assert __debug__
def log(stem):
    text=Path(stem+'.log').read_text()
    digest,name=text.splitlines()[0].split()
    assert sha256(Path(name).read_bytes()).hexdigest()==digest
    assert 'Traceback' not in text
    return text
for stem in ('initial206','metrics206','sweep206','window206','pair206','replay206',
             'floor207','shape207','triple207','short207','replay207'):log(stem)
assert all('interval 827 trials 6726 off 6623 multi 110 half 0' in log(n)
           for n in ('short207','replay207'))
assert 'hits 0' in log('short207') and 'all covered' in log('replay207')
assert 'trials 685765 misses 179180 prim 179039 pmiss 2835' in log('sweep206')
assert 'n 685765 prim 179039' in log('metrics206')
assert 'complete 4778 237' in log('initial206')
s=Path('repair207.log').read_text().splitlines()
assert len(s)==6 and all(x.endswith('[propext, Classical.choice, Quot.sound]') for x in s)
assert 'sorry' not in Path('Repair207.lean').read_text()
def div(n):
    ds=[i for i in range(1,isqrt(n)+1) if n%i==0]
    return ds+[n//d for d in reversed(ds) if d*d!=n]
def test(c,a):
    z=div(c)
    s=sum(z);d=2*c-s;e=s-a*d
    assert d>0 and 0<e and c%a and div(a)==[1,a]
    assert max(t-sum(z[:i]) for i,t in enumerate(z))==d
    assert all(sum(div(t))<2*t for t in div(c*a)[:-1])
    b=1
    for t in z:b|=b<<t
    assert any(b>>y&1 and b>>(e-a*y)&1 for y in range(e//a+1))
    return e,bool((b>>e)&1),s//d
assert test(441,5)==(36,False,5)
assert test(315,97)==(42,True,104)
assert test(497805,3527)==(714,True,3529)
assert test(497805,3529)[0]<3529
assert not test(11385,37)[1]
for j in range(9):
    k=731+189225*j
    m,r=divmod(4*k*k+9281,87)
    assert not r and m%75==0 and m%2
    ps=[3*m-128,3*m+90-2*k,3*m+90+2*k]
    assert gcd(prod(ps),2*189225)==1
    assert (2*m-2)*prod(p+1 for p in ps)-2*m*prod(ps)==2*m-2+4460750
print('records, example primitivity, repairs, polynomial identity and axiom logs passed')
