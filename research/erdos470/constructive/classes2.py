from bounded2 import *
assert __debug__
# bit (b-1)*23+c-1 for the ordered exponent pair b,c
def bit(b,c):return 1<<((b-1)*23+c-1)
pairs=[(b,c,bit(b,c)) for b in range(1,24) for c in range(1,24)]
def images(p,m,geometric):
 v=[set() for _ in range(24)]
 for q in range(1,m):
  if q%p==0:continue
  x=y=1
  for b in range(1,24):
   x=x*q%m;y=(y+x)%m
   if not geometric:v[b].add(x)
   elif y%p:v[b].add(y)
 mask=[0]*m
 for b,c,flag in pairs:
  if c<b:continue
  for z in {x*y%m for x in v[b] for y in v[c]}:mask[z]|=flag|bit(c,b)
 return mask
def masks():
 # Units mod odd prime powers are cyclic.
 fixed={}
 for p,m in [(5,625),(41,41),(181,181),(30941,30941)]:
  assert S%(2*m)==0
  phi=m//p*(p-1)
  table={}
  for b,c,flag in pairs:
   z=phi//gcd(b,c,phi)
   table[z]=table.get(z,0)|flag
  fixed[m]=table
 assert S%2048==0
 two=images(2,1024,False)
 geom={m:images(p,m,True) for p,m in [(3,81),(7,49),(13,169),(19,361)]}
 assert all(M%m==0 for m in geom)
 return fixed,two,geom
def solve():
 fixed,two,geom=masks()
 hist=[0]*6;boxes=0;positions=0;surviving=0
 with open('finals/patterns2','w') as out:
  for w,t,a,j in data():
   l,h,vmax,A,B=bounds(t,a,j)
   assert B<=23 and A<=32
   allmask=sum(flag for b,c,flag in pairs if b<=B and c<=B)
   live=0
   for z in range(a,A+1,j or 100):
    mask=allmask
    hist[0]+=mask.bit_count()
    m=M*t**z;s=S*((t**(z+1)-1)//(t-1))
    if gcd(m,s)>1:continue
    hist[1]+=mask.bit_count()
    mask&=two[-pow(m,-1,1024)%1024]
    hist[2]+=mask.bit_count()
    for r,tab in fixed.items():
     target=-pow(m,-1,r)%r
     mask&=sum(bits for k,bits in tab.items() if pow(target,k,r)==1)
    hist[3]+=mask.bit_count()
    for r,tab in geom.items():mask&=tab[2*pow(s,-1,r)%r]
    hist[4]+=mask.bit_count()
    mask&=~bit(1,1) # sum2.py
    hist[5]+=mask.bit_count()
    if mask:
     live+=mask.bit_count()
     print(t,z,hex(mask),file=out)
   boxes+=1;positions+=w
   if live:surviving+=w
 print('boxes',boxes,'positions',positions,'surviving span',surviving,'counts',hist)
if __name__=='__main__':solve()
