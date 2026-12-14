from math import prod,gcd
from maprows import *
from flint import fmpz
assert __debug__
M=3**9*7**3*13**6*19**2
S=prod((p**(a+1)-1)//(p-1) for p,a in [(3,9),(7,3),(13,6),(19,2)])
t=1251247
assert fmpz(t).is_prime()
A=B=0
for a in range(1,6):
 n=M*t**a;s=S*((t**(a+1)-1)//(t-1))
 if a<5 and 18%gcd(n,s):
  print('local',a,gcd(n,s));continue
 U,V=(S*t,M*(t-1)) if a==5 else (s,n)
 g=2*V-U;l=(s//(2*n-s)+1)|1;h=1+(2*U-1)//g
 assert g>0 and t<l<=h<2**39
 R=0
 for q in range(l,2*V//g+1,2):
  if fmpz(q).is_prime():
   assert s*(q*q+q+1)>=2*n*q*q and 2*V*q>U*(q+1)
   R=max(R,(2*V*q-1)//(2*V*q-U*(q+1)))
 q=max(l,2*V//g+1)
 R=max(R,(2*V*(q-1)-1)//(g*q-2*V))
 K=(24*S+18*R)*t*h*R
 for _ in range(2):K=K*K//t
 def bound(p):
  z=0
  while p**(z+2)<=K:z+=1
  return z
 A=max(A,bound(t));B=max(B,bound(l))
 print(a,l,h,R,bound(t),bound(l))
print('caps',A,B,flush=True)
s=Path('euclid.cpp').read_text().replace('146952546135759UL',str(M)+'UL').replace('293904846080000UL',str(S)+'UL')
s=s.replace('if(gcd(M*w,s)==1)','if(18%gcd(M*w,s)==0)').replace('if(H%3==0)continue;','').replace('||(!(X&1)&&p%3!=1)','')
s=s.replace('b<=23',f'b<={B}').replace('c<=23',f'c<={B}').replace('slack=4+Z(2*h/d)','slack=20+Z(18*h/d)')
s=s.replace('assert(sigma-2<=D*q||(sigma-2)%D!=0);','for(int e:{6,18})assert(sigma-e<=D*q||(sigma-e)%D!=0);').replace('(sigma-2)%v!=0','((sigma-6)%v!=0&&(sigma-18)%v!=0)').replace('assert(diff!=2);','assert(diff!=6&&diff!=18);')
s=s.replace('assert(n&&n<=10000);','assert(n&&n<=10000);').replace('530000','800000').replace('<<38','<<39')
s=s.replace('for(int i=1;i<=4;i++)s.run(i,i);\n  s.run(5,32);',f'int i;cin>>i;assert(t==1251247&&i>=1&&i<=5);s.run(i,i==5?{A}:i);')
Path('cross618.cpp').write_text(s)
build('cross618')
def run(a):
 with Path('phase2',f'cross-{a}.log').open('x') as f:subprocess.run(['/tmp/r7build/cross618'],input=f'{t} {a}\n'.encode(),stdout=f,check=True)
with ThreadPoolExecutor(4) as pool:list(pool.map(run,[1,3,4,5]))
