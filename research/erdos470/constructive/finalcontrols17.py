from pathlib import Path
from maprows import build
import subprocess
assert __debug__
for mode in ['P','A']:
 t=Path('final'+mode+'17.cpp').read_text()
 t=t[:t.index(' ++exactsent;')].replace('inline void precise','L forced;bool found;inline void precise')+' if(X==forced)found=true;\n}\n'+t[t.index('\n}',t.index(' ++exactsent;'))+2:]
 t=t[:t.index('void execute()')]+'''
void controls(){
 L total=0,probes=0,chords=0;
 L q,w;int e;Z v,y;
 while(cin>>q>>v>>e>>m>>s){
  l=q;h=2*q;V=m;d=g=2*m-s;assert(d>0);
  forced=e==1?q+1:q;
  prepare();children={{l,h,fineTop,fineDiff}};
  assert(admissible(forced));
  found=false;precise(forced);assert(found);
  Search r;
  L beta;
  '''+('''r.lo=l;r.hi=h;r.A=toW(2*m*unit/d);r.B=toW(2*m*unit/d+1);
   r.slack=3+Z(2*h/d).get_ui();
   found=false;r.probe(forced);assert(found);
   beta=L(r.B/unit)+1;
''' if mode=='P' else '''r.low=radius(2*m,d);r.high=r.low+1;r.slack=3+Z(2*h/d).get_ui();
   found=false;r.consider(forced);assert(found);
   beta=L(r.high/scale)+1;
''')+'''
   L b=L(cbrt(double(beta)*beta))+1;
   assert(W(b)*b*b>=W(beta)*beta);
   if(forced>=beta+b*2){
    L size=min((forced-beta)*2/(b+2),89000UL);
    L x=forced-(total%3==0?0:total%3==1?size-1:total%size);
    assert(size*b<=2*(x-beta));
    found=false;r.'''+('strip' if mode=='P' else 'block')+'''(x,size);assert(found);chords++;
   }
   total++;
 }
 cout<<"passed "<<total<<" inside "<<chords<<endl;
}
}
int main(){layer::controls();}
'''
 dest='testfinal'+mode+'17'
 Path(dest+'.cpp').write_text(t);build(dest)
from math import gcd
from random import Random
R=Random(470171);data=[]
for _ in range(180000):
 q=R.randrange(2**35+1,2**46,2)
 r=q+2*R.choice([1,11,R.randrange(1,q*80),q,q*q,2*q])
 e=R.randrange(1,6);c=R.randrange(1,5)
 if gcd(q,3*5*7*11*13*17)>1:continue
 if e==2 and q%3==1:continue
 if e==1 and (q%3!=1 or (q+1)%5==0 or (q+1)%17==0):continue
 A=2*q**e*r**c;B=((q**(e+1)-1)//(q-1))*((r**(c+1)-1)//(r-1));g=gcd(A,B)
 if 2%g:continue
 m=(-2//g*pow(A//g,-1,B//g))%(B//g)+B;s=(m*A+2)//B
 assert B*s==A*m+2
 data.append(f'{q} {r} {e} {m} {s}\n')
for mode in ('P','A'):
 subprocess.run(['/tmp/r7build/testfinal'+mode+'17'],input=''.join(data).encode(),check=True)
