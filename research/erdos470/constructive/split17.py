from pathlib import Path
from collections import Counter
import sys,hashlib
k=sys.argv[1]
assert k in ['a','p']
dst=Path('last17',k+'17')
dst.mkdir(exist_ok=True)
with (dst/'huge').open('xb') as huge,(dst/'summary').open('x') as summary:
 count=Counter();span=Counter();ref=[];n=i=w=0;lo=1<<60;buf=[]
 def write():
  global i,n,w,buf
  with (dst/str(i)).open('xb') as f:f.writelines(buf)
  print(i,n,w,flush=True,file=summary)
  i+=1;w=n=0;buf=[]
 for r in open('last17/'+k+'17.txt','rb'):
  if r.startswith(b'tier '):
   _,j,c,s=r.split();ref.append((int(j),int(c),int(s)))
  if r[:1].isdigit():
   a,b,rest=r.split(b' ',2);a=int(a);b=int(b)
   assert a<=b and b>=2**23 and len(rest.split())==15
   t=1+(b>=2**31)+(b>=2**36)
   count[t]+=1;span[t]+=b-a+1;lo=min(lo,a)
   if t==3:huge.write(r)
   else:
    buf.append(r);n+=1;w+=b-a+1
    if w>=120000000000:write()
 if buf:write()
 assert r.startswith(b'complete') and len(ref)==4
 for j in range(1,4):assert ref[j]==(j,count[j],span[j])
 print(k,ref,'min',lo,'batches',i)
