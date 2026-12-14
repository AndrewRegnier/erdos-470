"""Finite replay of the persistent-hole obstruction and the block coloring."""
from math import prod,gcd
from feasibility import ps
def replay(B,S,C,primes):
 t=1;s=1
 for q in primes:
  assert q in ps and q>2*B and gcd(q,B*t*s*S)==1 and gcd(q+1,t)==1
  assert S*s<2*B*t
  t*=q;s*=q+1
 N=B*t;E=S*s-2*N
 assert E>0 and (E-2*B)%C==0 and gcd(t,S*s)==1
 for p in [p for p in ps if p<=B and B%p==0]:
  a=B;w=1
  while a%p==0:a//=p;w=w*p+1
  assert S*s//w*((w-1)//p)<2*(N//p)
 print('N',N,'E',E,'hole',2*B,'mod',C,'last',primes[-1])
def construct(B,S,C):
 F=[];t=s=1
 for q in ps:
  if q<=2*B or (q-(-1 if not F else 1))%C or gcd(t,q+1)>1:continue
  F.append(q);t*=q;s*=q+1
  if S*s>2*B*t:break
 replay(B,S,C,F)
def block(X):
 # A prime below X² cannot have two distinct earlier block primes dividing q+1.
 A=[[],[]];color={}
 for q in ps:
  if q<X:continue
  if q>=X*X:break
  f=[p for p in color if (q+1)%p==0]
  assert len(f)<=1
  c=1-color[f[0]] if f else 0
  A[c].append(q);color[q]=c
 for a in A:
  t=prod(a);assert gcd(t,prod(q+1 for q in a))==1
 print('block',X,list(map(len,A)))
if __name__=='__main__':
 for C in [4,8,12,24]:
  construct(315,624,C)
 block(100)
