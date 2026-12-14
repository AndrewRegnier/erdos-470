"""Lightweight record and arithmetic checks, not reruns of the WSL searches."""
from hashlib import sha256
from pathlib import Path
from math import prod
assert __debug__
def read(stem):
    rows=Path(stem+'.log').read_text().splitlines()
    digest,name=rows[0].split()
    assert name==stem+'.py' and sha256(Path(name).read_bytes()).hexdigest()==digest
    assert not any('Traceback' in row for row in rows)
    return rows[1:rows.index('')] if '' in rows else rows[1:]
m=read('model205')
assert m.pop()=='complete' and len(m)==8
assert sum(int(row.split()[3]) for row in m)==140752
near=read('near205')
assert near.pop()=='complete'
assert [sum(int(row.split()[i]) for row in near) for i in (2,3)]==[1112,2313704]
assert all(float(row.split()[-1])>0 for row in near)
assert read('verify205')==['seed windows 4','synthetic interval schedules 4000, cluster expansions 4000']
for p,a,l in [(3,2,13),(3,4,11),(3,8,13),(5,2,31),(5,4,11)]:
    assert sum(p**i for i in range(a+1))%l==0 and pow(6,(l-1)//2,l)==l-1
for a in (6,10):
    s=sum(3**i for i in range(a+1))
    assert s%8==5 and s%3==1
assert 3**12*5**6==8303765625
# Explicit reachable set independent of bit shifts in verify205.
for n in (495,1125,2025):
    d=[t for t in range(1,n) if n%t==0]
    S={0}
    for t in d:S.update([v+t for v in S])
    assert max(y-x for x,y in zip(sorted(S),sorted(S)[1:]))==2
    if n==1125:assert 36 not in S and sum(d)%3==0
    if n==2025:assert set(range(23,1704))<=S and set(range(0,23,3))<=S
print('205 records, residue obstructions and seed sumsets passed')
