"""Exact seed certificates and small independent tests of the two-neighbor lift."""
from math import gcd
def data(n):
 ds=[1]
 x=n
 for p in range(3,1+int(n**.5),2):
  if p*p>x:break
  if x%p:continue
  w=[1]
  while x%p==0:x//=p;w.append(w[-1]*p)
  ds=[v*y for v in ds for y in w]
 if x>1:ds+= [x*v for v in ds]
 ds.sort()
 assert ds[-1]==n
 return ds[:-1]
def seed(n):
 ds=data(n);R=sum(ds);S=n+R;D=n-R;h=gcd(2*n,S)
 t=G=0
 for v in ds:G=max(G,v-t);t+=v
 for L in range(1,1+h//2):
  b=1;t=0;ready=False
  for v in ds:
   if ready and t>20000 and v<=t-2*L+1:t+=v;continue
   if t>20000:break
   b|=b<<v;t+=v
   if t>=2*L:
    mask=(1<<(t-2*L+1))-1
    ready=(b>>L)&mask==mask
  if ready and t==R:return S,D,h,G,L
def exact(n):
 b=1
 for d in data(n):b|=b<<d
 return b
def check():
 count=0
 for n in range(3,1000,2):
  ds=data(n);R=sum(ds);S=n+R;D=n-R
  if D<=0:continue
  b=exact(n);X=[i for i in range(R+1) if b>>i&1]
  G=max(y-x for x,y in zip(X,X[1:]))
  for L in range(1,1+min(R//2,30)):
   mask=(1<<(R-2*L+1))-1
   if b>>L&mask!=mask:continue
   for p in [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73]:
    if n%p==0 or p<=D+2*L or p*(G+1)>S-2*L+1 or p*R<S:continue
    total=S+p*R
    mask2=(1<<(total-2*L+1))-1
    assert (exact(n*p)>>L)&mask2==mask2
    count+=1
   break
 print('two-neighbor tests',count)
if __name__=='__main__':
 for n in [1155,815634435,61875,200542191175557]:
  S,D,h,G,L=seed(n)
  assert D>0 and S%4==0 and 2*L<=h and 2*G+2<=h and S>=10*(G+1)*(D+2*L)
  print(n,S,D,h,G,L,"k up to",h-1 if D>h else h-G-2)
 check()

def escape():
 from math import prod
 P=[1163,1171,1181,1187]
 assert all(data(p)==[1] for p in P)
 N=1155*prod(P)
 E=2304*prod(p+1 for p in P)-2*N
 assert E>0 and min(P)>1155 and sum(data(1155))==1149
 witness=[1909137579431,632001692245,627684003485,270857868105,
          90285956035,1641562837,539711095,535141145,231304755,
          49064645,9812929,456995,274197,24591,11,1]
 assert sum(witness)==E and len(set(witness))==len(witness)
 assert all(N%d==0 and d<N for d in witness)
 print('persistent hole 1150, pseudoperfect',N,E)
if __name__=='__main__':
 escape()
 B=200542191175557
 S,D,h,G,L=seed(B)
 assert h>=100000 and G<=3 and 100*L<=h and B>=100*h and 100*D<=2*B
 assert sum(gcd(i,210)==1 for i in range(210))==48
 print('unrestricted tail cap',h//2,'critical jump cap',h)

def repair_replay():
 from feasibility import ps
 from itertools import product
 B=1155
 S,D,h,G,L=seed(B)
 ds=data(B)
 checked=0
 for p in ps:
  if 4*p<=S-2*L+1:continue
  if p>S-B-2*L+1:break
  for q in ps:
   if q<=p:continue
   if q*10>11*B:break
   if S*p*q<=2*B*(p-1)*(q-1):continue
   for a,b in product((1,2,5),(1,3,4)):
    total=S-B
    def insert(w):
     nonlocal total
     assert w<=total-2*L+1
     total+=w
    for v in (p,B,q):insert(v)
    for r in (p,q):
     for w in ds[1:]:insert(w*r)
    for r in (p,q):insert(B*r)
    for j in range(2,a+b+1):
     scales=sorted(p**i*q**(j-i) for i in range(max(0,j-b),min(a,j)+1))
     for z in scales:
      for w in ds:insert(z*w)
     if j<a+b:
      for z in scales:insert(B*z)
    assert total==S*((p**(a+1)-1)//(p-1))*((q**(b+1)-1)//(q-1))-B*p**a*q**b
    checked+=1
 print('two-prime power insertions',checked)
if __name__=='__main__':repair_replay()
