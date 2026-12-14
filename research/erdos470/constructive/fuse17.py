"""Group identical ordered prime bases and close radii into enclosing exponent boxes."""
from pathlib import Path
from math import prod
from collections import Counter
from itertools import groupby
import sys
def key(r):
 return r[2::3]
def stats(f):
 n=prod(f[3::3]);s=1;U=V=1
 for p,x,j in zip(f[2::3],f[3::3],f[4::3]):
  a=(p*x-1)//(p-1);s*=a
  U*=p if j else a;V*=p-1 if j else x
 return n,2*n-s,V,2*V-U
def enc(x,y):
 assert key(x)==key(y)
 z=list(x);z[0]=min(x[0],y[0]);z[1]=max(x[1],y[1])
 for i in range(3,17,3):
  if x[i:i+2]!=y[i:i+2]:
   z[i]=min(x[i],y[i]);z[i+1]=1
 return tuple(z)
def divide(rows,D):
 def sortkey(x):
  n,d,v,g=stats(x);return ((n<<70)//d,(v<<70)//g)
 rows.sort(key=sortkey)
 z=None
 for x in rows:
  if z:
   y=enc(x,z);n,d,v,g=stats(y)
   if d>0 and g>0 and 2*(v*d-n*g)*D<=g*d:
    z=y;continue
   yield z
  z=x
 if z:yield z
if __name__=='__main__':
 f=sys.argv[1];limits=list(map(int,sys.argv[2:]))
 stacks={};freq=Counter()
 for line in open(f,'rb'):
  if not line[:1].isdigit():continue
  x=tuple(map(int,line.split()))
  if len(x)!=17 or x[1]<2**29:continue
  stacks.setdefault(key(x),[]).append(x)
 for D in limits:
  c=Counter()
  for k,rows in stacks.items():
   for x in divide(rows,D):
    c['boxes']+=1;c['span']+=x[1]-x[0]+1
    if x[1]>=2**36:c['huge']+=x[1]-x[0]+1
    else:c['mesh']+=x[1]-x[0]+1
    if k[-1]==65537:c['ferm']+=x[1]-x[0]+1
  print(D,c,flush=True)
