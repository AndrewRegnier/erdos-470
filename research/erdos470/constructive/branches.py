"""Support map and exact terminal equation controls. Run using python-flint."""
from collections import Counter
from math import gcd,prod
from flint import fmpz
from terminal import terminal
assert __debug__
five={11:(2,7,22),13:(2,),17:(2,7,11),19:(2,7,11),23:(2,22),29:(2,22),31:(2,)}
seven={(11,19):(2,6),(11,23):(2,6),(11,29):(6,),(13,19):(2,6,18),(13,23):(2,6),(17,19):(2,6)}
rows=[((3,5,p),e) for p,es in five.items() for e in es]+[((3,7,p,r),e) for (p,r),es in seven.items() for e in es]
assert len(rows)==27
def permitted(d,support):
 for p in support:
  while d%p==0:d//=p
 return d==1
for support,e in rows:
 if support[-1]<e:
  assert support==(3,5,11) and e==22
  # Inserting any fourth prime <=22 would already give abundance.
  assert 13*31*12*23>2*9*25*11*22
 digits=[d for d in range(1,e+1) if permitted(d,support)]
 bits=1
 for d in digits:bits|=bits<<d
 assert not bits>>e&1,(support,e,digits)
 closed=support==(3,5,11) and e==7
 print(*support,'E',e,'digits',digits,'closed' if closed else 'open')
print('remaining',Counter(e for s,e in rows if (s,e)!=((3,5,11),7)))
for q in (5,11):
 for a in range(2,10,2):
  S=(q**(a+1)-1)//(q-1)
  assert gcd(S,3*5*7*11)>1 or any(pow(-14,(int(p)-1)//2,int(p))!=1 for p,_ in fmpz(S).factor())
assert 121*((5**11-1)//4)*((11**11-1)//10)>2*81*55**10
# Synthetic prefix checks, forcing genuine linear and higher prime-power endpoints.
cnt=Counter()
for u in [7,11,13,17]:
 for v in [19,23,29]:
  for i in range(1,5):
   for j in range(1,5):
    x=u**i;y=v**j
    U=(u*x-1)//(u-1);V=(v*y-1)//(v-1)
    for e in [2,7,18]:
     den=2*x*y
     g=gcd(U*V,den)
     if e%g:continue
     s=(e//g)*pow(U*V//g,-1,den//g)%(den//g)+den
     m=(s*U*V-e)//den
     if m%u==0 or 2*m*x<=s*U or 2*m*y<=s*V:continue
     assert s<2*m and 2*m*x*y+e==s*U*V
     hit=terminal(m,s,e,u,Counter())
     assert hit is not None
     a,b,c=hit
     assert s*((a*u-1)//(u-1))*((c*b-1)//(b-1))==2*m*a*c+e
     cnt[j]+=1
print('synthetic terminal controls by last exponent',cnt)
