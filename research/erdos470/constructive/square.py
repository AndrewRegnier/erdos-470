"""Exact inverse-index search for 2 sigma(t)=3(t+1), t a 7-rough square."""
from math import prod,gcd
from functools import lru_cache
from feasibility import ps
import sys
@lru_cache(None)
def allowed(p,a):
 S=(p**(a+1)-1)//(p-1)
 if S%9==0 or S%4!=(3 if S%3==0 else 1):return False
 return all(S%q for q in ps[2:100] if q%4==3)
def run(k):
 nodes=0;hits=[];maxp=0;maxa=0
 def visit(f,i,n,s,U,V):
  nonlocal nodes,maxp,maxa
  nodes+=1
  left=k-len(f)
  if 2*s>3*(n+1):return
  if not left:
   if 2*s*U<=3*n*V:return
   if V!=1:raise RuntimeError(('unresolved',f))
   if 2*s==3*(n+1):hits.append((f,n))
   return
  while True:
   assert i+left<=len(ps)
   P=ps[i:i+left]
   if 2*s*U*prod(P)<=3*n*V*prod(q-1 for q in P):return
   p=ps[i];i+=1
   if V==1 and s%p==0:continue
   maxp=max(p,maxp)
   for a in range(2,24,2):
    m=p**a;T=(m*p-1)//(p-1)
    if 2*s*T>3*(n*m+1):break
    maxa=max(a,maxa)
    if a==22:
     visit(f+((p,a),),i,n*m,s*T,U*m*p,V*T*(p-1))
    elif allowed(p,a) and gcd(n,T)==1 and (V!=1 or (s*T)%9):
     visit(f+((p,a),),i,n*m,s*T,U,V)
 visit((),3,1,1,1,1)
 print(k,nodes,maxp,maxa,hits)
if __name__=='__main__':run(int(sys.argv[1]))
