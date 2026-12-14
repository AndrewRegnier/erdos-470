"""Standalone replay of the E=7 row after 3,5,11. No pilot imports."""
from functools import lru_cache
from math import prod,gcd,isqrt
from flint import fmpz
from collections import Counter
assert __debug__
def sieve(limit):
 a=bytearray([1])*(limit+1)
 for q in range(2,isqrt(limit)+1):
  if a[q]:
   for i in range(q*q,limit+1,q):a[i]=0
 return [q for q in range(2,limit+1) if a[q]]
pr=sieve(300000)
def interval(low,high):
 if high>300000**2:
  for p in range(low,high+1):
   if fmpz(p).is_prime():yield p
  return
 for start in range(low,high+1,1000000):
  end=min(start+999999,high)
  arr=bytearray(end-start+1)
  for q in pr:
   if q*q>end:break
   j=max(q*q,(start+q-1)//q*q)
   if j<=end:arr[j-start::q]=bytes([1])*((end-j)//q+1)
  j=arr.find(0)
  while j>=0:
   yield start+j
   j=arr.find(0,j+1)
@lru_cache(None)
def loc(q,a):
 t=(q**(a+1)-1)//(q-1)
 if gcd(t,1155)!=1:return 0
 if fmpz(-14).jacobi(t)!=1:return 0
 if any((a+1)%d==0 and loc(q,d-1)==0 for d in range(3,a,2)):return 0
 if t.bit_length()<=110:
  fs=fmpz(t).factor()
  assert prod(int(p)**k for p,k in fs)==t
  for p,k in fs:
   assert p.is_prime()
   if fmpz(-14).jacobi(p)!=1:return 0
 else:
  for p in pr[5:100]:
   if t%p==0 and pow(-14,(p-1)//2,p)!=1:return 0
 return t
C=Counter()
def dfs(f):
 C['nodes']+=1
 rad=prod(q for q,a in f)
 n=s=A=B=1
 choices=[];new=[]
 for i,(q,a) in enumerate(f):
  if a<0:
   for _ in range(9):
    if gcd(loc(q,-a),rad)==1:break
    a-=2
   A*=q;B*=q-1
   choices.append((q**(1-a),i))
  else:
   if gcd(loc(q,a),rad)>1:return
   A*=loc(q,a);B*=q**a
  new.append((q,a))
  n*=q**abs(a);s*=(q**(abs(a)+1)-1)//(q-1)
 k=7-len(f)
 d=2*n-s
 if d<=0:
  if not k and d==-7:raise RuntimeError(new)
  return
 if A<2*B:
  if k==0:return
  lo=max(new[-1][0]+1,s//d+1)
  hi=1+(k*A-1)//(2*B-A) # telescoping with k factors
  if hi<lo:return
  if k==1 and s*(1+hi+hi**2)>2*n*hi**2+7:return
  if not choices or hi-lo<=({1:5,2:48}.get(k,30000)) or min(choices)[0]>hi**(3 if k==2 else 2):
   if k==2:C['range']+=hi-lo+1
   for q in interval(lo,hi):
    if k==2:
     U=s*(1+q+q*q)
     if U>=2*n*q*q:continue
     J=2*B*(q-1)-A*q
     if J>0:
      r=(2*B*(q-1)-1)//J
      if r<=q or U*(1+r+r*r)>2*n*q*q*r*r+7:continue
    if k==1 and s*(1+q+q*q)>2*n*q*q+7:continue
    dfs(new+[(q,-2)])
   return
 _,i=min(choices)
 q,a=new[i]
 for b in [a-2,-a]:
  child=new.copy();child[i]=(q,b);dfs(child)
for p in (5,11):
 assert all(not loc(p,a) for a in (2,4,6,8))
assert 121*loc(5,10)*loc(11,10)>2*81*55**10
dfs([(3,2),(5,-10),(11,-10)])
print('complete',C)
