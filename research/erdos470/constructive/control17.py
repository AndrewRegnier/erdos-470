from pathlib import Path
import subprocess
from math import gcd
from random import Random
from collections import Counter
assert __debug__
root=Path('/tmp/r7build')
head=Path('paircontrols.py').read_text().split("head='''")[1].split("'''")[0]
head+='#include <cmath>\n'
for i,name in enumerate(['fast17.hpp','tinyA17.cpp']):
 s=Path(name).read_text()
 if i==0:
  s=s[s.index(' assert(h<'):s.index(' L end=min')]
  head+='bool small0(Z n,Z d,Z V,Z gap,Z l,Z h,L p){\n'+s+' check(p);return out.size()==1;}\n'
 else:
  s=s[s.index('    using W='):s.index('    if(h<=primes.back()')]
  head+='bool small1(N M,N d,N Low,N g,N a,N b,U p){bool pass=false;auto add=[&](N){pass=true;};\n'+s+' trial(p);return pass;}\n'
s=Path('tinyA17.cpp').read_text()
head+=s[s.index('bool possible'):s.index('void search')]
for name in ('meshP17','meshA17'):
 s=Path(name+'.cpp').read_text().split('namespace layer {')[1]
 head+='namespace '+name+' {\nZ m,s,V,g,d;L l,h,candidates,kept;bool pass;void visit(L){pass=true;}\n'
 head+=s[s.index('void confirm'):s.index('void read()')]
 head+=s[s.index('W pack'):s.index('void scan()')]
 head+='void scan(L p){\n'+s.split('void scan(){')[1].split(' for(L i=l>>7;')[0]+' probe(p);}\n'
 head+='void run(Z n,Z sigma,L q){pass=false;m=V=n;s=sigma;d=g=2*m-s;l=q;h=2*q;scan(q);assert(pass);}\n}\n'
head+='''
int main(){
 Z m,s;L q;int b;L tests=0;
 E=2;
 while(cin>>m>>s>>q>>b){
  Z d=2*m-s;assert(d>0);
  if(q<(1UL<<22)){
   assert(small0(m,d,m,d,q,2*q,q)&&small1(m,d,m,d,q,2*q,q));
  }else{meshP17::run(m,s,q);meshA17::run(m,s,q);}
  tests++;
 }
 cout<<"passed "<<tests<<endl;
}
'''
(root/'test17.cpp').write_text(head)
subprocess.run(['sh'],input=Path('buildbox.sh').read_text().replace('sevenbox.cpp',str(root/'test17.cpp')).replace('/solver','/test17').encode(),check=True)
R=Random(47017);data=[];counts=Counter()
for _ in range(120000):
 i=R.randrange(3);k=[8,22,30,35]
 q=R.randrange(2**k[i]+1,2**k[i+1],2)
 r=q+2*R.choice([1,q,11,R.randrange(1,q*30),q*q])
 b=R.randint(1,6);c=R.randint(1,5);E=2
 H=(q**(b+1)-1)//(q-1)
 if gcd(255,q*H)!=1:continue
 A=2*q**b*r**c;B=H*((r**(c+1)-1)//(r-1))
 g=gcd(A,B)
 if E%g:continue
 m=(-E//g*pow(A//g,-1,B//g))%(B//g)+B
 s=(m*A+E)//B
 assert B*s==A*m+E and s<2*m
 counts[i,min(b,3),min(c,2)]+=1
 data.append(f'{m} {s} {q} {b}\n')
assert len(counts)==18
subprocess.run([root/'test17'],input=''.join(data).encode(),check=True)
print('strata',len(counts),'minimum per stratum',min(counts.values()))
