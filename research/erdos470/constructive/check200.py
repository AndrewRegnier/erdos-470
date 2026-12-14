"""Offline validation of saved searches, plus small independent exact controls."""
import hashlib, itertools, math
from pathlib import Path
from fractions import Fraction as F
import json, ast
assert __debug__
root=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def records(src,*paths):
    rows={}
    for path in paths:
        lines=(root/path).read_text().splitlines()
        assert lines[0]==sha(root/src)+'  '+src
        for line in lines[1:]:
            if not line.strip() or line.startswith(('real','user','sys')) or 'elapsed' in line or 'inputs+' in line: continue
            assert line.startswith('K 100000 H '),line
            parts=line.split()
            h=int(parts[3])
            assert h not in rows
            bins=tuple(map(int,parts[parts.index('bins')+1:]))
            assert len(bins)==h+1
            if 'checked' in parts: assert sum(bins)==int(parts[parts.index('checked')+1])
            rows[h]=(int(parts[parts.index('eligible')+1]),bins)
    assert set(rows)=={5,6,7}
    return rows
a=records('hunt200.cpp','hunt200.log','hunt7-200.log')
assert a==records('audit200.cpp','audit200.log')
for h,(count,bins) in sorted(a.items()):print(h,count,sum(bins),bins)
for name in ('pair_all200','replay_pair200'):
    log=(root/(name+'.log')).read_text().splitlines()
    assert log[0]==sha(root/(name+'.py'))+'  '+name+'.py'
    assert 'Traceback' not in str(log)
    pairs=ast.literal_eval(log[1].removeprefix('small primes '))
    assert pairs==[(3,5,1),(3,7,1),(3,11,1),(3,13,1),(3,17,1),(5,7,3),(5,11,3)]
    rows=[list(map(int,line.split())) for line in log[2:9]]
    assert [(p,q) for p,q,c in rows if c>0]==[(p,q) for p,q,v in pairs]
    print(name,sum(c for p,q,c in rows),'visits')
u=root/'upstream7'
lines=(u/'inventory.txt').read_text().splitlines()
meta=ast.literal_eval(lines[0])
assert len(lines)==352 and sha(u/'solver.py')==meta['solver'] and sha(u/'replay.py')==meta['driver']
meta['python']='3.14.4'
nodes=cpu=0
seen=set()
for i,line in enumerate(lines[1:]):
    j,l,*t=line.split()
    key=(l,*map(int,t[:4]))
    assert key not in seen and int(j)==i
    seen.add(key)
    x=json.loads((u/'desktop195'/f'{i}.json').read_bytes())
    assert tuple(x['key'])==key and x['meta']==meta
    status,c,elapsed=x['result']
    assert status=='complete' and elapsed>0 and c['nodes']>0
    nodes+=c['nodes'];cpu+=elapsed
assert nodes==161048259
print(len(seen),'standard records',nodes,'nodes',cpu,'cpu seconds')
# Exercise the reciprocal argument on arbitrary (also even) sets of prime powers.
# Use the running maximum to manufacture exact first weak thresholds.
def divisors(powers):
    return sorted(math.prod(d) for d in itertools.product(*[[p**i for i in range(e+1)] for p,e in powers]))
tests=ties=0
for exps in itertools.product(range(4),range(4),range(3),range(3),range(2)):
    f=list(zip([2,3,5,7,11],exps))
    ds=divisors(f); t=F(0); prev=0
    for k in ds:
        t+=F(1,k); M=t+F(1,k)
        if M<=prev:continue
        prev=M
        R=math.lcm(*(d for d in ds if d<=k))
        D=[d for d in ds if R%d==0]
        S=sum(R//d for d in D)
        if S>R*M:continue
        for b in D:
            if not 1<b<=k:continue
            outside=sum(R//d for d in D if d>k and d%b)
            W=sum(R//d for d in D if d>k and d%b==0)
            smaller=sum(R//d for d in D if (R//b)%d==0)
            assert b*outside<=S-smaller
            assert b*W>=b*(R//k)-R*M+smaller
            ties+=b*outside==S-smaller
            tests+=1
print(tests,'exact reciprocal comparisons',ties,'tight')
