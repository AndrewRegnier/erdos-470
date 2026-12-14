from pathlib import Path
from math import prod,gcd
from ast import literal_eval
from collections import Counter
assert __debug__
def log(name): return Path('phase2',name+'.log').read_text().splitlines()
def counts(line):return Counter(literal_eval(line.split('Counter(')[1][:-1]))
for i,E in enumerate((6,18,2)):
 def rows(lines):return [list(map(int,s.split())) for s in lines if s[0].isdigit()]
 allrows=rows(log(f'tr-{E}'))
 checks=0
 for w,l,h,*v in allrows:
  assert h-l+1==w and len(v)==15
  n=prod(v[1::3]);F=prod((p*x-1)//(p-1) for p,x,j in zip(v[::3],v[1::3],v[2::3]) if not j)
  for p,x,j in zip(v[::3],v[1::3],v[2::3]):
   e=0
   while x%p==0:x//=p;e+=1
   assert x==1 and e and j in (0,1,2)
   if j==2:
    assert e%2==0 and E%gcd(2*n,F*(p+1))
    checks+=1
 print(E,'even progressions verified',checks)
 left=rows(Path('phase2',f'leftlinear-{E}').read_text().splitlines())
 a=log('linearwide')[i];assert a.startswith(str(E)+' ')
 c=counts(a)
 assert not Counter(map(tuple,left))-Counter(map(tuple,allrows))
 assert c['open']==len(left) and c['left']==sum(r[0] for r in left)
 assert c['closed']+len(left)==len(allrows) and c['left']+c['span']==sum(r[0] for r in allrows)
 b=counts(next(s for s in log('rest') if s.startswith(f'result {E} ')))
 def match(b,rs):assert b['covered']==len(rs) and b['positions']==sum(r[0] for r in rs)
 def num(r):return sum(bool(j) for j in r[5::3])
 match(b,[r for r in left if E!=2 or not num(r)])
 if E==2:
  assert all(num(r) in (0,3,4,5) for r in left)
  a=log('linear3')[-1];assert a.startswith('complete ')
  match(counts(a),[r for r in left if num(r)==3])
  wide=[r for r in left if num(r)>=4]
  assert len(wide)==72
  acc=0
  for i,r in enumerate(wide[:-1]):
   acc+=r[0]
   assert list(map(int,log('wide71')[i].split()[:2]))==[r[0],acc]
  assert [r for r in wide if num(r)==5 and r[-3]==65539]==[wide[-1]]
  assert log('lastlinear')[0].startswith(f'complete {wide[-1][0]} ')
 print(E,'linear pairs excluded',len(allrows),sum(r[0] for r in allrows))
