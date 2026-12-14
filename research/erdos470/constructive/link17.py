from fuse17 import *
from collections import defaultdict
def contains(x,r):
 return x[0]<=r[0] and x[1]>=r[1] and key(r)==key(x) and all((x[i]==r[i] and x[i+1]==r[i+1]) or (x[i]<=r[i] and x[i+1]==1) for i in range(3,17,3))
def text(x):return ' '.join(map(str,x))
def unite(k,D):
 rows=[tuple(map(int,r.split())) for r in Path('last17',k+'17','huge').read_text().splitlines()]
 cover=[tuple(map(int,r.split())) for r in Path(f'last17/huge{k}{D}').read_text().splitlines()]
 groups=defaultdict(list)
 for r in rows:
  parent=next((x for x in cover if contains(x,r)),None);assert parent
  groups[parent].append(r)
 assert sum(map(len,groups.values()))==len(rows)==428
 path=Path(f'last17/united{k}{D}')
 with path.open('w') as f:
  for x,items in groups.items():
   n,d,v,g=stats(x);assert d>0 and g>0 and 2*(v*d-n*g)*D<=g*d
   assert x[0]>10**10 and x[1]<2**47-2 and (2*v<<52)//g+1<2**98
   print(text(x),len(items),*(text(t) for t in items),file=f)
 print(k,D,len(groups),max(map(len,groups.values())))
if __name__=='__main__':
 for k in 'ap':
  for D in (10**6,10**7,10**8):unite(k,D)
