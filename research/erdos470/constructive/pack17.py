from fuse17 import *
import hashlib
mode=sys.argv[1];root=Path('last17');base=root/(mode+'17')
assert mode in ('p','a')
def emit(inputs):
 global rows,span,index,paths

 for y in divide(inputs,10**8):
  n,d,v,g=stats(y)
  assert d>0 and g>0 and (v*d-n*g)*2*10**6<=d*g and y[0]>2**20
  rows+=1;span+=y[1]-y[0]+1
  paths.append((' '.join(map(str,y))+'\n').encode())
  if span>=70000000000:flush()
def flush():
 global rows,span,index,paths
 if not rows:return
 with (base/str(index)).open('xb') as f:f.writelines(paths)
 print(index,rows,span,file=summary,flush=True);index+=1;rows=span=0;paths=[]
def accepted():
 seen=Counter();width=Counter();ref=[]
 for row in (root/(mode+'17.txt')).open('rb'):
  if row[:1].isdigit():
   t=tuple(map(int,row.split()));assert len(t)==17 and t[1]>=2**23
   j=1+(t[1]>=2**31)+(t[1]>=2**36)
   width[j]+=t[1]-t[0]+1;seen[j]+=1
   if j==3:huge.write(row)
   else:yield t
  elif row.startswith(b'tier '):ref.append(tuple(map(int,row.split()[1:])))
 assert row.startswith(b'complete ') and len(ref)==4
 assert ref[1:]==[(j,seen[j],width[j]) for j in (1,2,3)]
 print(mode,ref)
base.mkdir(exist_ok=True)
rows=span=index=0;paths=[]
with (base/'huge').open('xb') as huge,(base/'summary').open('x') as summary:
 from contextlib import ExitStack
 with ExitStack() as handles:
  buckets=[handles.enter_context((base/f'bin{i}').open('xb+')) for i in range(64)]
  for t in accepted():buckets[(t[11]*33+t[14])%64].write((' '.join(map(str,t))+'\n').encode())
  for bkt in buckets:
   bkt.seek(0);groups={}
   for r in bkt:
    t=tuple(map(int,r.split()));groups.setdefault(key(t),[]).append(t)
   for group in groups.values():emit(group)
   bkt.close();Path(bkt.name).unlink()
 flush()
print('batches',index)
