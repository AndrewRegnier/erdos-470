from fractions import Fraction as F
from math import prod
from collections import Counter
from pathlib import Path
def entry(r):
 l,h,*v=map(int,r.split())
 f=list(zip(v[::3],v[1::3],v[2::3]))
 n=prod(v[1::3]);s=prod((p*w-1)//(p-1) for p,w,j in f)
 V=prod(p-1 if j else w for p,w,j in f);U=prod(p if j else (p*w-1)//(p-1) for p,w,j in f)
 d=2*n-s;g=2*V-U
 return (F(2*n,d),F(2*V,g),l,h,d,r.strip())
def strata(rows,eps):
 batches=[]
 for a,b,l,h,d,r in sorted(rows):
  if not batches or max(b,batches[-1][1])-batches[-1][0]>eps:
   batches.append([a,b,l,h,d,[r]])
  else:
   A,B,L,H,D,rs=batches[-1];rs.append(r)
   batches[-1]=[A,max(B,b),min(l,L),max(h,H),min(d,D),rs]
 return sorted(batches,key=lambda t:t[2],reverse=True)
if __name__=='__main__':
 import sys
 for name in sys.argv[1:]:
  rows=[entry(r) for r in open(name) if int(r.split()[1])>=2**36]
  for D in (10**16,10**12,10**10,10**9,10**8,10**7,10**6,10**4,10**2):
   b=strata(rows,F(1,D));w=sum(h-l+1 for _,_,l,h,_,_ in b)
   print(name,D,len(b),w,max(len(r) for *_,r in b),round(sum(float(a)**(2/3) for a,*_ in b)/1e9,3))
