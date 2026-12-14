"""Uniform exponent bounds in every large E=2 pair box on the dominant core."""
from jump2 import *
from itertools import combinations
from functools import lru_cache
def bounds(t,a,j):
 n=M*t**a;s=S*((t**(a+1)-1)//(t-1))
 U,V=(S*t,M*(t-1)) if j else (s,n)
 g=2*V-U
 lo=(s//(2*n-s)+1)|1
 hi=1+(2*U-1)//g
 assert t<lo<=hi
 vmax=0
 for q in range(lo,2*V//g+1,2):
  if not fmpz(q).is_prime():continue
  assert 2*n*q*q<=s*(q*q+q+1)
  D=2*V*q-U*(q+1)
  assert D>0
  vmax=max(vmax,(2*V*q-1)//D)
 q=max(lo,2*V//g+1)
 vmax=max(vmax,(2*V*(q-1)-1)//(g*q-2*V))
 # K bounds min of remaining powers times their own prime, after removing
 # a product of fixed powers P multipliers.
 assert vmax<=(t*lo)**2
 K=(6*S+2)*t*hi*vmax
 L=K
 for i in range(2):L=L*L//t
 def cap(p):
  j=0;y=p
  while y*p<=L:j+=1;y*=p
  return j
 return lo,hi,vmax,cap(t),cap(lo)
if __name__=='__main__':
 W=0;maxima=[0]*5
 for w,t,a,j in data():
  z=bounds(t,a,j);maxima=list(map(max,maxima,z))
  W+=w
  print(t,a,j,w,*z)
 print('total',W,*maxima)
