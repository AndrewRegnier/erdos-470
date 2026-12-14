"""Timing experiment only. Split every flexible earlier power for a certified target radius width."""
from pathlib import Path
from itertools import product
from math import prod
import subprocess,sys
D=int(sys.argv[1]);stride=int(sys.argv[2])
def sample():
 for line in Path('phase2/tr-2.log').read_text().splitlines():
  if not line[0].isdigit():continue
  w,l,h,*z=map(int,line.split());f=list(zip(z[::3],z[1::3],z[2::3]))
  top=prod(p if j else (p*x-1)//(p-1) for p,x,j in f)
  V=prod(p-1 if j else x for p,x,j in f)
  a=2*V;b=2*V-top;k=sum(j>0 for _,_,j in f)
  powers=[]
  for p,x,j in f:
   group=[]
   while j and b*b*x*p<k*a*(a-b)*D:
    group.append((p,x,0));x*=p**j
   group.append((p,x,j));powers.append(group)
  for r in product(*powers):
   n=prod(x for p,x,j in r);s=prod((p*x-1)//(p-1) for p,x,j in r)
   U=prod(p if j else (p*x-1)//(p-1) for p,x,j in r)
   v=prod(p-1 if j else x for p,x,j in r)
   d=2*n-s;g=2*v-U
   assert d>0 and g>0 and 0<=(2*v*d-2*n*g)*D<=d*g
   L=max(l,s//d+1);H=min(h,1+(2*U-1)//g)
   if L>H:continue
   A=2*n*(1<<32)//d;B=2*v*(1<<32)//g+1
   yield L,H,A>>32,A%(1<<32),B>>32,B%(1<<32),3+2*H//d
rows=list(sample())
print('target',D,'rows',len(rows),'span',sum(r[1]-r[0]+1 for r in rows),flush=True)
buf=''.join(' '.join(map(str,r))+'\n' for r in rows).encode()
for name in ['pairedtiming','forecastbigcheck618']:
 subprocess.run(['/tmp/r7build/'+name,str(stride)],input=buf,check=True)
