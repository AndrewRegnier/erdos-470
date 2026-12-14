from collections import Counter
from pathlib import Path
for k in ('p','a'):
 counts=Counter();freq=Counter();bins=Counter();spans=Counter()
 for line in open('last17/'+k+'17.txt','rb'):
  if not line[0:1].isdigit():continue
  z=line.split()
  if len(z)!=17 or not line.endswith(b'\n'):continue
  a,b=map(int,z[:2]);p,t=int(z[11]),int(z[14]);w=b-a+1
  counts[p,t]+=w;freq[p,t]+=1
  bins[b.bit_length()]+=1;spans[b.bit_length()]+=w
 print(k,counts.most_common(7),[(a,bins[a],int(spans[a]/1e9)) for a in sorted(bins)])
