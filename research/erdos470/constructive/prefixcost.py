"""Bound the work for uniform tightening of saturated radii, without claiming exclusions."""
from pathlib import Path
from math import prod
from collections import Counter
data=[]
for r in Path('phase2/tr-2.log').read_text().splitlines():
 if not r[0].isdigit():continue
 w,l,h,*v=map(int,r.split());f=list(zip(v[::3],v[1::3],v[2::3]))
 U=prod(p if j else (p*x-1)//(p-1) for p,x,j in f)
 V=prod(p-1 if j else x for p,x,j in f)
 a=2*V;b=2*V-U
 assert b>0 and w==h-l+1
 data.append((w,a,b,[(p,x,j) for p,x,j in f if j]))
assert len(data)==12461
for D in [1,10**3,10**5,10**7,10**9,2**32]:
 c=Counter();worst=0
 for w,a,b,openp in data:
  count=1
  for p,x,j in openp:
   terms=1
   while b*b*x*p < len(openp)*a*(a-b)*D:
    x*=p**j;terms+=1
   count*=terms
  c['leaves']+=count;c['span']+=w*count;worst=max(worst,count)
  if count==1:c['unchanged']+=w
 print(D,c['leaves'],c['span'],c['unchanged'],worst)
