"""Exact finite cover search on squarefree divisors. Arguments: threshold in hundredths, cutoff."""
from math import isqrt
from bisect import bisect_right
from sys import argv
from time import process_time
import resource
resource.setrlimit(resource.RLIMIT_AS,(192*1024**2,192*1024**2))
resource.setrlimit(resource.RLIMIT_CPU,(15,16))
limit=int(argv[1]);end=int(argv[2])
flags=bytearray([1])*end
for i in range(2,isqrt(end-1)+1):
 if flags[i]:flags[i*i:end:i]=bytes((end-1-i*i)//i+1)
ps=[i for i in range(3,end,2) if flags[i]]
unit=10**15
tail=[unit]*(len(ps)+1)
for i in range(len(ps)-1,-1,-1):
 p=ps[i];tail[i]=(tail[i+1]*p+p-2)//(p-1)
def window(ds):
 # Lower half of a symmetric full interval among the digits processed so far.
 mass=sum(ds);need=mass;good=[]
 for w in reversed(ds):
  good.append(need)
  mass-=w;need=min(need,mass+1-w)
 b=1
 for w,a in zip(ds,reversed(good)):
  mass+=w
  if mass>250000:return None
  b|=b<<w
  if a>=2:
   l=((~b)&((1<<(mass//2+1))-1)).bit_length()
   if 0<2*l<=a and 4*l<=mass:return l
 return None
visits=prunes=0
def go(i,m,s,den,ds,L,path):
 global visits,prunes
 visits+=1
 if visits%200000==0:print(visits,prunes,path,process_time(),flush=True)
 if visits>=2000000:raise RuntimeError('cap')
 if L!=None:
  if s-2*m>=L and m>=L:return
  # Before the first nonfitting prime the saturation is bounded
  # by the covered radical's index times pi^2/8.
  j=max(i,bisect_right(ps,(s-m)//L-2))
  if (s-m)*path[-1]>=m and m>=L and 100*(2*m+L)*1234*tail[j]<limit*m*1000*unit:
   prunes+=1;return
 if m*100>=limit*den:raise RuntimeError(path)
 while i<len(ps) and 100*m*tail[i]>=limit*den*unit:
  p=ps[i];i+=1
  M=m*p;S=s*(p+1)
  if L!=None and (s-m)-2*L>=L*p and p*(s-m)>=m:
   new=L;dd=None
  else:
   if len(path)>=14:raise RuntimeError(path+[p])
   if ds==None:
    ds=[1]
    for q in path:ds+= [x*q for x in ds]
   dd=sorted(ds+[x*p for x in ds])
   new=window(dd[:-1]) if len(dd)>=16 else None
  go(i,M,S,den*(p-1),dd,new,path+[p])
go(0,1,1,1,[1],None,[])
print('done',visits,prunes,process_time())
