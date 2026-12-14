"""Historical node counts matched to fresh case keys. No search launched."""
import ast, re, json
from pathlib import Path
from collections import defaultdict
from replay import keys,here
root=here.parent.parent/'pilot'
cost={}
def put(k,n):
    assert k in keys and k not in cost,(k,n)
    cost[k]=n
def lines(name):return (root/(name+'.log')).read_text().splitlines()
for r in json.loads((root/'auditfive.json').read_text())['even_deficits']:
    put(('def5',r['rank'],0,0,-r['deficiency']),r['counts']['boxes'])
for name in ('fiveeven2','five_extend','fivesquare','fivebound','fiveverify','five36','five11','five11check'):
    for line in lines(name):
        a=line.split()
        if a[1]!='7' or 'pass' not in a:continue
        n=int(a[4] if name=='fiveeven2' else re.search("'nodes': ([0-9]+)",line)[1] if name=='five_extend' else a[3])
        for e in a[2].split(','):put(('pos5',7,int(a[0]),0,int(e)),n)
for line in lines('fivefresh22'):
    if line.endswith(' complete'):
        p,e,t,n,_=line.split();put(('fresh22',7,int(p),0,int(e)),int(n))
for name in ('odd','even','norm2','even2'):
    for line in lines('sevenbranch_'+name):
        if line.endswith(' complete'):
            p,r,targets=re.match(r'^(\d+) (\d+) (\(.*?\)|\d+) ',line).groups()
            t=ast.literal_eval(targets)
            for e in (t if isinstance(t,tuple) else [t]):
                put(('signed7',7,int(p),int(r),e),int(re.search("'nodes': ([0-9]+)",line)[1]))
for path in sorted(root.glob('sevennew*.log')):
    for line in path.read_text().splitlines():
        if line.endswith(' complete'):
            p,r,e=map(int,line.split()[:3])
            put(('new7',7,p,r,e),int(re.search("'nodes': ([0-9]+)",line)[1] if 'nodes' in line else line.split()[4]))
assert set(keys)-set(cost)=={('signed7',7,13,31,36)},set(keys)-set(cost)
put(('signed7',7,13,31,36),1) # arithmetic exclusion in old argument
rates={}
for line in (here/'smoke.log').read_text().splitlines()[1:]:
    lane=line.split()[0];rates[lane]=float(line.split()[-1])/int(re.search("'nodes': ([0-9]+)",line)[1])
def estimate(factor):
    slots=[0.]*12;total=0
    for t in sorted((n*rates[k[0]]*factor for k,n in cost.items()),reverse=True):
        slots[slots.index(min(slots))]+=t;total+=t
    return round(total/3600,3),round(max(slots)/3600,3)
for lane in sorted(rates):
    ns=[n for k,n in cost.items() if k[0]==lane]
    print(lane,len(ns),sum(ns),round(rates[lane]*1e6,2),'us/node', round(sum(ns)*rates[lane],1),'cpu seconds')
for f in (1,3,10):print('work factor',f,'hours serial and 12 slots',estimate(f))
