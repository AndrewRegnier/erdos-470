"""Reconcile saved search partitions. This checks bookkeeping, not proofs."""
from fiveeven import starts
from sevenbranch_exact import strata
from pathlib import Path
import json,hashlib,re,sys
assert __debug__
expected=set()
for p,holes in starts():
    for k in range(3,8):
        for rem in (1,0,2):
            ts=tuple(e for e in holes if (e%2==1 if rem==1 else e%4==rem))
            if ts:expected.add((p,k,ts))
seen=set();remaining=set();nodes=0
for line in Path('fiveeven2.log').read_text().splitlines():
    p,k,ts,status,n,z=line.split()
    key=(int(p),int(k),tuple(map(int,ts.split(','))))
    assert key in expected-seen and status in ('pass','open') and int(z)==0
    seen.add(key)
    if status=='pass':nodes+=int(n)
    else:remaining.update((key[0],key[1],t) for t in key[2])
assert seen==expected and len(seen)==195
for line in Path('five_extend.log').read_text().splitlines():
    p,k,ts,status,*_=line.split()
    assert status=='pass'
    for t in ts.split(','):remaining.remove((int(p),int(k),int(t)))
    nodes+=int(re.search("'nodes': ([0-9]+)",line)[1])
assert all(p<37 for p,k,e in remaining)
logs=['fivesquare','fivebound','fiveverify','five36','five11','five11check']
for name in logs:
    for line in Path(name+'.log').read_text().splitlines():
        p,k,t,n,status,*_=line.split()
        assert status in ('pass','open')
        if status=='pass':
            remaining.remove((int(p),int(k),int(t)))
            nodes+=int(n)
assert Path('five36check.log').read_text().strip()=="(Counter({'nodes': 12959}), 'pass')"
rows=[tuple(map(int,l.split())) for l in Path('sevenlast.log').read_text().splitlines()]
assert len(rows)==98 and {(p,r,t) for p,r,t,n in rows}=={(p,r,t) for p,r,x,y in strata() for t in (-2,-3)}
print('rank 6 deficiencies',sum(n for p,r,t,n in rows))
print('successful 5 boxes',nodes)
for k in (6,7):
    for p in sorted({p for p,r,t in remaining if r==k}):print(p,k,sorted(t for z,r,t in remaining if z==p and r==k))
assert not any(k<6 for p,k,t in remaining)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files=[Path(name+'.log') for name in logs+['fiveeven2','five_extend','five36check','sevenlast']]+[Path(name+'.py') for name in ('fiveeven','five_extend','fivesquare','fivebound','five36','five36check','five11','sevenlast','sevenbranch_exact','auditfive','night/support_probe')]
obj={'remaining':[list(t) for t in sorted(remaining)],'completed_box_visits':nodes,'sha256_at_reconciliation':{str(p):digest(p) for p in files}}
if '--save' in sys.argv:Path('rank7-manifest.json').write_text(json.dumps(obj,indent=2)+'\n')
else:assert obj==json.loads(Path('rank7-manifest.json').read_text())
