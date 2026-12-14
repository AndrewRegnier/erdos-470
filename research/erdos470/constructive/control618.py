"""Synthetic exact solutions checking production enclosures at both excesses."""
from pathlib import Path
import subprocess
from math import gcd
from random import Random
from collections import Counter
assert __debug__
root=Path('/tmp/r7build')
head=Path('paircontrols.py').read_text().split("head='''")[1].split("'''")[0]
head+='#include <cmath>\n'
for i,name in enumerate(['small618.hpp','smallcheck618.cpp']):
 s=Path(name).read_text()
 if i==0:
  s=s[s.index(' assert(h<'):s.index(' L end=min')]
  head+='bool small0(Z n,Z d,Z V,Z gap,Z l,Z h,L p){\n'+s+' check(p);return out.size()==1;}\n'
 else:
  s=s[s.index('    using W='):s.index('    if(h<=primes.back()')]
  head+='bool small1(N M,N d,N Low,N g,N a,N b,U p){bool pass=false;auto add=[&](N){pass=true;};\n'+s+' trial(p);return pass;}\n'
head+=Path('check618.cpp').read_text().split('void show')[1].split('void search')[0].split('bool possible')[1].join(['bool possible',''])
for name in ('medmain618','medcheck618','widemain618','widecheck618','bigmain618','bigcheck618'):
 s=Path(name+'.cpp').read_text().split('namespace layer {')[1]
 head+='namespace '+name+' {\nZ m,s,V,g,d;L l,h,candidates,kept,points,blocks;bool pass;void visit(L){pass=true;}\n'
 if not name.startswith('big'):
  head+=s[s.index('void confirm'):s.index('void read()')]
  if name.startswith('wide'):head+=s[s.index('W pack'):s.index('void scan()')]
  end=' for(auto it=lower_bound(table' if 'table.begin()' in s else ' for(L i=l>>7;'
  head+='void scan(L p){\n'+s.split('void scan(){')[1].split(end)[0]+' probe(p);}\n'
  head+='void run(Z n,Z sigma,L q){pass=false;m=V=n;s=sigma;d=g=2*m-s;l=q;h=2*q;scan(q);assert(pass);}\n'
 else:
  head+='void confirm(L){pass=true;}\n'
  src=s[s.index('void confirm'):].split('visit(q);\n}')[1].split('void read()')[0]
  src=src.split('void run()')[0]+'};\n'
  head+=src
  head+='''void run(Z n,Z sigma,L q,int b,L j){
  m=V=n;s=sigma;d=g=2*m-s;l=q;h=2*q;
  Search r;pass=false;L X=q+(b==1);
'''
  if name=='bigmain618':
   head+='''r.lo=l;r.hi=h;r.A=toW(2*m*unit/d);r.B=toW(2*V*unit/g+1);
   r.slack=19+Z(18*h/d).get_ui();r.probe(X);assert(pass);
   L beta=L(r.B/unit)+1;
'''
  else:
   head+='''r.low=radius(2*m,d);r.high=r.low+1;r.slack=20+Z(18*h/d).get_ui();r.consider(X);assert(pass);
   L beta=L(r.high/scale)+1;
'''
  head+='''L k=L(cbrt(double(beta)*beta))+1;
  assert(W(k)*k*k>=W(beta)*beta);
  if(X>beta+2*k){
    L size=min((X-beta)/(k+1),L(9000));
    L x=X-(j%3==0?0:j%3==1?size-1:j%size);
    assert(size*k<=x-beta);
    pass=false;r.'''+('strip' if name=='bigmain618' else 'block')+'''(x,size);assert(pass);++blocks;
  }
 }
'''
 head+='}\n'
head+='''
int main(){
 Z m,s;L q;int b;L tests=0;
 E=18;
 while(cin>>m>>s>>q>>b){
  Z d=2*m-s;assert(d>0);
  if(q<(1UL<<22)){
   assert(small0(m,d,m,d,q,2*q,q)&&small1(m,d,m,d,q,2*q,q));
  }else if(q<(1UL<<30)){
   medmain618::run(m,s,q);medcheck618::run(m,s,q);
  }else if(q<(1UL<<35)){
   widemain618::run(m,s,q);widecheck618::run(m,s,q);
  }else{
   bigmain618::run(m,s,q,b,tests);bigcheck618::run(m,s,q,b,tests);
  }
  tests++;
 }
 cout<<"passed "<<tests<<" strips "<<bigmain618::blocks<<" "<<bigcheck618::blocks/2<<endl;
}
'''
(root/'sectorcontrols.cpp').write_text(head)
subprocess.run(['sh'],input=Path('buildbox.sh').read_text().replace('sevenbox.cpp',str(root/'sectorcontrols.cpp')).replace('/solver','/sectorcontrols').encode(),check=True)
R=Random(718);data=[];counts=Counter()
for _ in range(80000):
 i=R.randrange(4);k=[8,22,30,35,38]
 q=R.randrange(2**k[i]+1,2**k[i+1],2)
 r=q+2*R.choice([1,q,11,R.randrange(1,q*30),q*q])
 b=R.randint(1,5);c=R.randint(1,5);E=R.choice((6,18))
 if b==1 and any((q+1)%p==0 for p in (7,13,19)):continue
 A=2*q**b*r**c;B=((q**(b+1)-1)//(q-1))*((r**(c+1)-1)//(r-1))
 g=gcd(A,B)
 if E%g:continue
 m=(-E//g*pow(A//g,-1,B//g))%(B//g)+B
 s=(m*A+E)//B
 assert B*s==A*m+E and s<2*m
 counts[i,E,min(b,3),min(c,2)]+=1
 data.append(f'{m} {s} {q} {b}\n')
assert len(counts)==48
subprocess.run([root/'sectorcontrols'],input=''.join(data).encode(),check=True)
print('strata',len(counts),'minimum per stratum',min(counts.values()))
