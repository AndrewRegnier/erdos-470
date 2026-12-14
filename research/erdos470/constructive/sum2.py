from jump2 import *
from math import isqrt
assert __debug__
count=steps=0
def pair(t,a):
 global count,steps
 m=M*t**a;s=S*((t**(a+1)-1)//(t-1));d=2*m-s
 assert d>0
 if gcd(m,s)>1 or s%3!=2:return
 count+=1
 assert gcd(s,d)==2
 # d qv = s(q+v+1) - 2. Cut near the pole, then enumerate sums.
 h=d//2
 base=(pow(s//2,-1,h)-1)%h
 q=max(t+1,s//d+1)
 limit=1+(2*s-1)//d
 stop=min(limit+1,q+isqrt((s//d+1)**2//h)+1)
 for x in range(q,stop):
  steps+=1
  assert (s*(x+1)-2)%(d*x-s)!=0
 if stop>limit:return
 vmax=(s*(stop+1)-2)//(d*stop-s)
 for T in range(base,vmax+limit+1,h):
  steps+=1
  prodqr=(s*(T+1)-2)//d
  disc=T*T-4*prodqr
  assert disc<0 or isqrt(disc)**2!=disc
def solve():
 ll=ee=overlap=both=0
 for w,t,a,j in data():
  for b in range(a,cap(t),j or 100):pair(t,b)
  ll+=w
  if not even(t,a,j):ee+=w
 print('linear covered',ll,'nonlocal tests',count,'trials',steps,'both even excluded',ee)
if __name__=='__main__':solve()
