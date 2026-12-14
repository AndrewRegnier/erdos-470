"""Reconcile the bounded rank-seven extension. No full search is launched."""
from pathlib import Path
from subprocess import check_output
import ast,hashlib,json,sys
from fivecost36 import cases
assert __debug__
def run(script):
    return check_output([sys.executable,'-B',script],text=True).strip()
def read(stem):
    for line in Path(stem+'.log').read_text().splitlines():
        assert line.startswith('complete ')
        head,c=line[9:].split(' Counter(')
        assert c.endswith(')')
        yield head,ast.literal_eval(c[:-1])
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
for p,h in json.loads(Path('rank36-manifest.json').read_text()).items():assert digest(p)==h,p
L=10**36
targets={(11,19):[2,6],(11,23):[2,6],(11,29):[6],(13,19):[2,6,18],(13,23):[2,6],(17,19):[2,6]}
previous={}
for line in run('sevennewaudit.py').splitlines()[:-1]:
    p,r,es=line.split(maxsplit=2)
    previous[int(p),int(r)]=ast.literal_eval(es)
assert targets==previous
assert cases=={11:(2,7,22),13:(2,),17:(2,7,11),19:(2,7,11),23:(2,22),29:(2,22),31:(2,)}
[(head,c)]=read('size18')
assert int(head)==L and c['rows']==826037
rows=c['rows']
seen=set()
for h,c in read('sizeseven'):
    l,p,r=map(int,h.split())
    assert l==L and 0<c['two']<=c['rows'] and (p,r) not in seen
    seen.add((p,r));rows+=c['rows']
assert seen==targets.keys()
for stem,l in [('squaresize36',L),('squaresize',10**60)]:
    seen=set();total=0
    for h,c in read(stem):
        p,e,b=map(int,h.split())
        assert b==l and c[4]>0 and (p,e) not in seen
        seen.add((p,e));total+=c.get(1,0)
    assert seen=={(p,e) for p in cases for e in cases[p] if e%2}
    print(stem,'six-prime visits',total)
seen=set()
for h,c in read('fast36'):
    p,l,es=h.split(maxsplit=2);p=int(p)
    assert int(l)==L and p not in seen and c['native']>0 and c['factored']>0
    assert ast.literal_eval(es)==[e for e in cases[p] if not e%2]
    seen.add(p);rows+=c['rows']
assert seen==cases.keys()
print('Five-prime rows across even-target runs',rows)
for script in ['size18audit.py','testsize18.py','nativeaudit.py']:print(run(script))
assert run('sevenkernel.py')==Path('sevenkernel.log').read_text().strip()
print('Rank-seven saved cases reconciled.')
