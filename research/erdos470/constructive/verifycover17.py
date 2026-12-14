"""Independent inclusion audit. No dependence on merge order or grouping algorithm."""
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter, defaultdict
from bisect import bisect_right
from functools import lru_cache
from contextlib import ExitStack
from hashlib import sha256
assert __debug__
root=Path('last17')
@lru_cache(maxsize=300000)
def exponent(p,w):
 a=0
 while w>1:
  w,r=divmod(w,p)
  assert not r
  a+=1
 assert w==1 and a
 return a
def parse(t):
 assert len(t)==17 and 0<t[0]<=t[1] and t[2:9:3]==(3,5,17) and 17<t[11]<t[14]
 assert all(j in (0,1,2) for j in t[4::3])
 return t[:2]+tuple((exponent(p,w),j) for p,w,j in zip(t[2::3],t[3::3],t[4::3]))
def covers(a,b):
 if a[0]>b[0] or a[1]<b[1]:return False
 for (e,s),(f,t) in zip(a[2:],b[2:]):
  if not s:
   if e!=f or t:return False
  elif f<e or (f-e)%s or t%s:return False
 return True
def radius(t,D=10**8):
 m=s=u=v=1
 for p,w,j in zip(t[2::3],t[3::3],t[4::3]):
  a=(p*w-1)//(p-1)
  m*=w;s*=a;u*=p if j else a;v*=p-1 if j else w
 d=2*m-s;g=2*v-u
 assert min(d,g)>0 and 0<=2*D*(u*m-s*v)<=d*g
def read(r):return tuple(map(int,r.split()))
def check(mode,tmp):
 base=root/(mode+'17')
 with ExitStack() as stack:
  buckets=[[stack.enter_context((tmp/f'{i}-{j}').open('wb+')) for j in range(32)] for i in range(2)]
  huge=[];ref=[];n=Counter();w=Counter()
  for r in (root/(mode+'17.txt')).open('rb'):
   if r[:1].isdigit():
    t=read(r);assert len(t)==17 and t[1]>=2**23
    j=1+(t[1]>=2**31)+(t[1]>=2**36)
    n[j]+=1;w[j]+=t[1]-t[0]+1
    if j==3:huge.append(t)
    else:buckets[0][(t[14]//2)%32].write(r)
   elif r.startswith(b'tier '):ref.append(read(r[5:]))
  assert r.startswith(b'complete E 2 ' if mode=='p' else b'complete 328427929 ') and len(ref)==4 and ref[1:]==[(j,n[j],w[j]) for j in range(1,4)]
  assert huge==list(map(read,(base/'huge').read_bytes().splitlines()))
  grouped=[];width=0
  for i,r in enumerate((root/('united'+mode+'100000000')).read_bytes().splitlines()):
   t=read(r);p=t[:17];a=parse(p);radius(p)
   assert 1<=t[17]<=12 and len(t)==18+17*t[17]
   width+=p[1]-p[0]+1
   for k in range(18,len(t),17):
    b=t[k:k+17];assert p[2::3]==b[2::3] and covers(a,parse(b))
    grouped.append(b)
  assert Counter(grouped)==Counter(huge) and i+1==311
  print(mode,'huge',i+1,width,len(huge),flush=True)
  batches=total=span=0
  for r in (base/'summary').read_bytes().splitlines():
   i,c,h=read(r);assert i==batches
   z=count=0
   for line in (base/str(i)).read_bytes().splitlines(keepends=True):
    t=read(line);radius(t,10**6);assert 2**20<t[0]<=t[1]<2**36
    buckets[1][(t[14]//2)%32].write(line)
    z+=t[1]-t[0]+1;count+=1
   assert (count,z)==(c,h)
   batches+=1;total+=c;span+=h
  checked=0
  for src,dst in zip(*buckets):
   dst.seek(0);src.seek(0);groups=defaultdict(list)
   for line in dst:
    t=read(line);groups[t[2::3]].append(parse(t))
   index={}
   for key,arr in groups.items():
    arr.sort();hi=[];mx=0
    for box in arr:
     mx=max(mx,box[1]);hi.append(mx)
    index[key]=([a[0] for a in arr],hi,arr)
   for line in src:
    t=read(line);b=parse(t);lo,hi,arr=index[t[2::3]]
    k=bisect_right(lo,b[0])-1
    while k>=0 and hi[k]>=b[1]:
     if covers(arr[k],b):break
     k-=1
    else:raise ValueError(t)
    checked+=1
  assert checked==n[1]+n[2]
  print(mode,'medium',batches,total,span,'verified',checked,ref,flush=True)
for mode in 'pa':
 with TemporaryDirectory() as tmp:check(mode,Path(tmp))
print('complete')
