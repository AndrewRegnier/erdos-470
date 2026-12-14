"""All seven nonempty saturation subsets. Necessary conditions only."""
from bounded2 import *
def reduce(t,z,mask,l,h,vmax):
 x=t**z;X=(t*x-1)//(t-1)
 # lower and upper bounds for powers. v^c divides S X sigma(q^b)+2(v-1). See fourrows.md for the size bound.
 survived=0
 qlo=[l**b for b in range(24)]
 Q=[(h**(b+1)-1)//(h-1) for b in range(24)]
 R=[(vmax**(b+1)-1)//(vmax-1) for b in range(24)]
 SX=S*X
 while mask:
  flag=mask&-mask;mask-=flag
  b,c=divmod(flag.bit_length()-1,23);b+=1;c+=1
  y=qlo[b];w=qlo[c];Y=Q[b];Z=R[c]
  if w>SX*Y-2 or y>SX*Z-2 or x>S*Y*Z-2:continue
  # For two saturated primes i,j, Delta divisible by 8.
  # Error from E=2 is <=2, hence one summand >=3.
  if 3*y>SX*vmax and 3*w>SX*h:continue
  if 3*x>S*Y*vmax and 3*w>S*Y*t:continue
  if 3*x>S*Z*h and 3*y>S*Z*t:continue
  # Three saturated primes: Delta divisible by 16, one summand >=4.
  if 4*x>S*h*vmax and 4*y>S*t*vmax and 4*w>S*t*h:continue
  survived|=flag
 return survived
if __name__=='__main__':
 defs={}
 for width,t,a,j in data():
  lo,hi,vmax,A,B=bounds(t,a,j)
  for z in range(a,A+1,j or 100):
   assert (t,z) not in defs
   defs[t,z]=(lo,hi,vmax,a,width)
 live=set();hist=[0]*4
 with open('finals/filtered2','w') as out:
  for line in open('finals/patterns2'):
   t,z,mask=line.split();t=int(t);z=int(z);mask=int(mask,16)
   l,h,vmax,a,width=defs[t,z]
   livebits=reduce(t,z,mask,l,h,vmax)
   hist[0]+=mask.bit_count();hist[1]+=livebits.bit_count()
   if livebits:
    print(t,z,hex(livebits),file=out)
    if (t,a) not in live:
     live.add((t,a));hist[2]+=width;hist[3]+=1
 print(hist)
