"""Offline evidence checks. Does not repeat the C++ traversals."""
from pathlib import Path
from hashlib import sha256
from math import isqrt
from ast import literal_eval
assert __debug__
def log(name):
    data=Path(name+'.log').read_text().splitlines()
    for line in data:
        a=line.split()
        if a and len(a[0])==64:
            assert sha256(Path(a[1]).read_bytes()).hexdigest()==a[0]
    assert not any('FAIL' in line or 'Traceback' in line for line in data)
    return data
def primes(n):
    return [t for t in range(3,n+1,2) if all(t%i for i in range(2,isqrt(t)+1))]
cases=[(p,q,1 if p==3 else 3) for p,end in [(3,29),(5,19)] for q in primes(end) if q>p]
assert literal_eval(log('triple203')[1].split(' ',1)[1])==cases
expected={(p,q,r) for p,q,_ in cases for r in [0]+[t for t in primes(200) if t>q]}
for name in ['tower203','replay203']:
    rows=[list(map(int,s.replace('None','0').split())) for s in log(name) if s.startswith(('3 ','5 '))]
    assert len(rows)==len(expected)==529 and {tuple(x[:3]) for x in rows}==expected
    assert all(len(x)==6 and (x[2] or x[4]==200) for x in rows)
    print(name,len(rows),'cases',sum(x[4]>200 for x in rows),'refined')
for name in ['parallel203','split203','tie203','tie203large','audit203']:
    lines=log(name)
    flags=[s for s in lines if s.startswith('FLAG')]
    assert flags==(['FLAG 1']*3 if name=='split203' else [])
    assert all(s.endswith('flags '+str(int(name=='split203'))) for s in lines if s.startswith('K '))
    if name in ('parallel203','split203'):
        print(next(s for s in lines if s.startswith('K 55000 ')))
assert 'complete limit 1000000000000 survived 1909521474 hits 0' in log('smallcore203')
for name in ['cores202','replay202']:
    assert [s.split()[:2] for s in log(name) if s.startswith('D')]==[['D4','5'],['D5','9']]
print('core logs checked')
