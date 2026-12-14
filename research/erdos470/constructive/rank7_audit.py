"""Small independent support and interval checks, plus archived evidence reconciliation.
Run from constructive/ using python-flint and assertions. Does not launch large searches.
"""
from pathlib import Path
import ast, json, os, sys, subprocess, re
from fractions import Fraction as F
from math import prod, isqrt
from itertools import count
from collections import Counter
assert __debug__
base=Path(__file__).resolve().parent
os.chdir(base.parent/'pilot')
sys.path.insert(0,os.getcwd())
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def after(p):return next(q for q in count(p+1) if prime(q))
def sat(ps):return prod(F(q,q-1) for q in ps)
assert sat([5,7,11,19,29,47,53])<2
assert F(4,3)*sat([7,11,19,29,47,53])<2
assert sat([3,13,17,19,29,47,53])<2
assert F(15,8)*sat([71,73,79,83,89])<2
def strata_independent():
 for p in range(11,32):
  if not prime(p):continue
  r=after(max(18,p))
  while True:
   t=after(max(28,r));u=after(max(46,t));v=after(max(52,u))
   z=F(7,4)*sat((p,r,t,u,v))
   if z<=2:break
   def low(q,i):return next(a for a in count(i) if z*(1-F(1,q**(a+1)))>2)
   yield p,r,low(3,2),low(7,1)
   r=after(r)
assert F(7,4)*sat((31,37,41,43,47))<2
def proper(n):
 return sorted({b for d in range(1,isqrt(n)+1) if n%d==0 for b in (d,n//d) if b!=n})
def runs(ds):
 a=[(0,0)]
 for d in reversed(ds):
  b=[]
  for x,y in sorted(a+[(x+d,y+d) for x,y in a]):
   if b and x<=b[-1][1]+1:b[-1]=(b[-1][0],max(y,b[-1][1]))
   else:b.append((x,y))
  a=b
 return a
def gap(a):return max(c-b for (_,b),(c,_) in zip(a,a[1:]))
from sevenbranch_exact import strata
rows=list(strata_independent())
assert len(rows)==49 and rows==list(strata())
widths=[];left={}
for p,r,x,y in rows:
 m=3**min(3,x)*7*p*r
 ds=proper(m);a=runs(ds);s=sum(ds)
 l,h=next((l,h) for l,h in a if 2*l<=s<=2*h)
 assert l+h==s and 1<=l<=min(m,46) and gap(a)<=3 and 4*(h-l+1)>=3*m
 widths.append((F(h-l+1,m),p,r,m,l))
 left[p,r]={i for i in range(1,l) if not any(x<=i<=z for x,z in a)}
 for q in (3,7,p,r):
  c=m
  while c%q==0:c//=q
  sub=proper(c)
  assert 100*q*gap(runs(sub))<=74*c and 100*q*sum(sub)>=26*c
print('49 strata, 196 raises, minimum (W/m,p,r,m,L)',min(widths))
for k in (4,5,6):
 lines=Path(f'sevenbranch_D{k}.log').read_text().splitlines()
 assert len(lines)==49
 for (p,r,x,y),line in zip(rows,lines):
  a,b,c=line.split(maxsplit=2)
  assert (int(a),int(b))==(p,r)
 assert ast.literal_eval(c)['nodes']=={4:204,5:4941,6:27272}[k]
last=[tuple(map(int,r.split())) for r in Path('sevenlast.log').read_text().splitlines()]
assert len(last)==98 and {(p,r,e) for p,r,e,n in last}=={(p,r,e) for p,r in left for e in (-2,-3)}
assert [sum(n for p,r,e,n in last if e==d) for d in (-2,-3)]==[463746,101950]
for name in ('odd','even','norm2','even2'):
 for line in Path(f'sevenbranch_{name}.log').read_text().splitlines():
  if not line.endswith(' complete'):continue
  m=re.match(r'^(\d+) (\d+) (\(.*?\)|\d+) ',line)
  p,r=map(int,m.groups()[:2]);e=ast.literal_eval(m[3])
  for h in ([e] if isinstance(e,int) else e):left[p,r].remove(h)
for (p,r),es in left.items():
 if p==13:es.discard(36)
assert sum(map(len,left.values()))==44 and sum(map(bool,left.values()))==15
for f in sorted(Path('.').glob('sevennew*.log')):
 for line in f.read_text().splitlines():
  if line.endswith(' complete'):
   p,r,e=map(int,line.split()[:3])
   left[p,r].remove(e)
seven={(7,p,r,e) for (p,r),es in left.items() for e in es}
assert seven=={(7,p,r,e) for p,r in [(11,19),(11,23),(13,19),(13,23),(17,19)] for e in [2,6]}|{(7,11,29,6),(7,13,19,18)}
data=json.loads(Path('auditfive.json').read_text())
records=[r for a in data.values() for r in a]
assert records==[ast.literal_eval(r) for r in Path('auditfive.log').read_text().splitlines()]
assert len(records)==64 and not any(r['hits'] for r in records)
assert {(r['rank'],r['deficiency']) for r in data['even_deficits']}=={(k,d) for k in range(3,7) for d in range(1,5*(7-k)+1)}
assert {(r['rank'],r['deficiency']) for r in data['odd_deficits']}=={(k,d) for k in range(3,6) for d in (6,12,18)}
assert {(r['rank'],r['deficiency']) for r in data['odd_excess']}=={(k,-36) for k in range(3,8)}
print('64 deficit/excess records, boxes',sum(r['counts']['boxes'] for r in records))
for f in ('night/check_deficits.py','night/audit_sector.py','auditfive_seeds.py','reconcile470.py','sevennewaudit.py'):
 out=subprocess.check_output([sys.executable,'-B',f],text=True)
 print(f,'OK',out.splitlines()[-1][:60])
five={(5,p,e) for p,k,e in json.loads(Path('rank7-manifest.json').read_text())['remaining'] if k==7}
assert len(five)==16
assert any(r.startswith('31 22 ') and r.endswith(' 7703284 complete') for r in Path('fivefresh22.log').read_text().splitlines())
five.remove((5,31,22))
print('before constructive/seven.md',len(five),len(seven))
five.remove((5,11,7)) # external independent11.py input
assert five=={(5,p,2) for p in [11,13,17,19,23,29,31]}|{(5,p,22) for p in [11,23,29]}|{(5,p,e) for p in [17,19] for e in [7,11]}
print('after independent11 input',len(five|seven),sorted(five|seven))
print('accounting passed')
