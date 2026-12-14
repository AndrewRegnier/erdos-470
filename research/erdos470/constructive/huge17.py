from fuse17 import *
from fractions import Fraction
from functools import reduce
def build(k,D):
 src=Path('last17',k+'17','huge')
 rows=sorted((tuple(map(int,r.split())) for r in src.read_text().splitlines()),key=key)
 assert len(rows)==428
 out=[]
 for _,items in groupby(rows,key):
  for z in divide(list(items),D):
   n,d,V,g=stats(z)
   assert 2*(V*d-n*g)*D<=d*g
   out.append(z)
 for r in rows:
  assert any(x[0]<=r[0] and x[1]>=r[1] and key(r)==key(x) and all((x[i]==r[i] and x[i+1]==r[i+1]) or (x[i]<=r[i] and x[i+1]==1) for i in range(3,17,3)) for x in out)
 path=Path('last17',f'huge{k}{D}')
 path.write_text(''.join(' '.join(map(str,x))+'\n' for x in out))
 print(k,D,len(out),sum(x[1]-x[0]+1 for x in out),flush=True)
if __name__=='__main__':
 for k in 'ap':
  for D in (10**6,10**7,10**8,10**9,10**10):build(k,D)
