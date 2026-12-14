from pathlib import Path
import hashlib
for src in ('main618','check618'):
 out=[open(f'sector/{src}.{k}','xb') for k in ('med','big')]
 n=[0]*3;span=[0]*3
 with open('sector/'+src+'.txt','rb') as f:
  for r in f:
   if r[0:1].isdigit():
    l,h,rest=r.split(b' ',2);l=int(l);h=int(h)
    i=(h>=2**23)+(h>=2**31)
    n[i]+=1;span[i]+=h-l+1
    if i:out[i-1].write(r)
   else:last=r
 assert last.startswith(b'complete')
 for x in out:x.close()
 print(src,n,span,flush=True)
