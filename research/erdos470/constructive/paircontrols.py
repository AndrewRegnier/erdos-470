"""Force exact equalities at all four native predicates, including linear powers."""
from pathlib import Path
from random import Random
from math import gcd
import subprocess
assert __debug__
head='''
#include <gmpxx.h>
#include <cassert>
#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;
using L=unsigned long;
using U=L;
using N=mpz_class;
using Z=N;
using W=__uint128_t;
int E;
L span=0,kept=0;
W wide(Z a){assert(a>=0&&a<(Z(1)<<128));return W(Z(a>>64).get_ui())<<64|a.get_ui();}
'''
for i,name in enumerate(['fastpair.hpp','pair19.hpp','checkfive.cpp','second19.cpp']):
 s=Path(name).read_text()
 if i<2:
  s=s[s.index(' assert(h<'):s.index(' L end=min')]
  head+=f'bool f{i}(Z n,Z d,Z V,Z gap,Z l,Z h,L p){{\n'+s+' check(p);return out.size()==1;}\n'
 else:
  s=s[s.index('    using W='):s.index('    if(h<=primes.back()')]
  head+=f'bool f{i}(N M,N d,N Low,N g,N a,N b,U p){{\n bool pass=false;auto add=[&](N z){{pass=true;}};\n'+s+' trial(p);return pass;}\n'
head+='''
int main(){
 N m,s; L p; long count=0;
 while(cin>>m>>s>>p>>E){
  N d=2*m-s;assert(d>0);
  assert(f0(m,d,m,d,p,2*p,p));
  assert(f2(m,d,m,d,p,2*p,p));
  if(E==2&&p<(1UL<<31)){
   assert(f1(m,d,m,d,p,2*p,p));
   assert(f3(m,d,m,d,p,2*p,p));
  }
  count++;
 }
 cout<<count<<endl;
}
'''
root=Path('/tmp/r7build')
(root/'controls.cpp').write_text(head)
subprocess.run(['sh'],input=Path('buildbox.sh').read_text().replace('sevenbox.cpp',str(root/'controls.cpp')).replace('/solver','/controls').encode(),check=True)
gen=Random(470)
data=[];counts={}
for _ in range(30000):
 q=gen.randrange(51,2**gen.randrange(10,38),2)
 r=q+2*gen.choice([1,11,q,gen.randrange(1,100*q),q**2])
 b=gen.randrange(1,5);c=gen.randrange(1,5)
 if b==1 and (q%3!=1 or q%5==4 or q%19==18):continue
 A=2*q**b*r**c
 B=(q**(b+1)-1)//(q-1)*((r**(c+1)-1)//(r-1))
 g=gcd(A,B)
 E=gen.choice([2,22])
 if E%g:continue
 m=(-E//g*pow(A//g,-1,B//g))%(B//g)+B
 s=(m*A+E)//B
 assert B*s==A*m+E and s<2*m
 key=(min(b,2),min(c,2),E,q<2**31)
 counts[key]=counts.get(key,0)+1
 data.append(f'{m} {s} {q} {E}')
assert len(counts)==16
result=subprocess.run([root/'controls'],input=('\n'.join(data)+'\n').encode(),stdout=subprocess.PIPE,check=True)
assert int(result.stdout)==len(data)
print('passed',len(data),'including',sum(n for (_,_,e,l),n in counts.items() if e==2 and l),'on 19 filters')
print(counts)
