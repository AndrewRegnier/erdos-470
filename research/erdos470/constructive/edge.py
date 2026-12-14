from math import gcd,prod
from flint import fmpz
assert __debug__
def solve(f,q,depth=0):
 n=s=U=V=F=1;choices=[]
 for i,(p,x,j) in enumerate(f):
  y=(x*p-1)//(p-1)
  n*=x;s*=y
  if j:U*=p;V*=p-1;choices.append((x*p,i))
  else:U*=y;V*=x;F*=y
 if gcd(n,F)>1 or s>=2*n:return []
 if 2*V>U:
  return [(depth,(2*V-1)//(2*V-U),f)]
 assert choices
 _,i=min(choices)
 p,x,j=f[i]
 return solve(f[:i]+[(p,x,0)]+f[i+1:],q,depth+1)+solve(f[:i]+[(p,x*p**j,j)]+f[i+1:],q,depth+1)
for line in open('phase2/exceptions-2'):
 w,l,h,*v=map(int,line.split());f=list(zip(v[::3],v[1::3],v[2::3]))
 U=prod(p if j else (p*x-1)//(p-1) for p,x,j in f);V=prod(p-1 if j else x for p,x,j in f)
 for q in range(l|1,2*V//(2*V-U)+1,2):
  if fmpz(q).is_prime():
   z=solve(f+[(q,q,1)],q);print(q,len(z),max((d for d,_,_ in z),default=0),max((r for _,r,_ in z),default=0))
