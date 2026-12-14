"""Generate tests including exact (n,s) pairs whose minimum extension hits E.
The n,s need not arise as integer/divisor sum pairs. Extract both C++ predicates
verbatim so the test checks integer widths and inequalities in the actual code.
"""
from pathlib import Path
from random import Random
from math import gcd
from subprocess import run
assert __debug__
r=Random(470)
s=Path('sevenbox.cpp').read_text()
a=s[s.index('   W Q='):s.index('   out.push_back')].replace('return;', 'return false;')
s=Path('replaybox.cpp').read_text()
b=s[s.index('     if(p*F>upper)'):s.index('     add(N(p))')].replace('continue;', 'return false;')
source = '''
#include <iostream>
#include <cassert>
using namespace std;
using W=__uint128_t;
using Wide=W;
using L=unsigned long;
using U=L;
bool first(W A,W B,L q,int E,W unit){
''' + a + '''
 return true;
}
bool second(W lower,W upper,L p){
 constexpr W F=W(1)<<42;
''' + b + '''
 return true;
}
int main(){
 L x,y,z,t,q,bits,e;
 while(cin>>x>>y>>z>>t>>q>>bits>>e){
  assert(first((W(x)<<64)+y,(W(z)<<64)+t,q,e,W(1)<<bits));
  cin>>x>>y>>z>>t;
  assert(second((W(x)<<64)+y,(W(z)<<64)+t,q));
 }
}
'''
root=Path('/tmp/r7build')
(root/'probe.cpp').write_text(source)
run(['clang++','-O3','-std=c++17',root/'probe.cpp','-o',root/'probe'],check=True)
data=[]
for i in range(30000):
    q=r.randrange(2**r.randrange(6,39),2**39,2)+1
    p=q+2*r.choice((1,2,3,q,r.randrange(1,q),r.randrange(1,q**2),q**3))
    e=r.choice((7,11))
    j=2*q*q*p*p
    h=(q*q+q+1)*(p*p+p+1)
    if gcd(j,h)!=1:continue
    n=-e*pow(j,-1,h)%h+h
    s=(j*n+e)//h
    d=2*n-s
    assert s*h-j*n==e and d>0
    bits=((2*n-1)//d+1).bit_length()
    if bits>39:continue
    def split(a):return divmod(a,1<<64)
    x=(2*n<<bits)//d
    y=(2*n<<42)//d
    data.append(' '.join(map(str,(*split(x),*split(x+1),q,bits,e,*split(y),*split(y+1)))))
run([root/'probe'],input=('\n'.join(data)+'\n').encode(),check=True)
print(len(data),'synthetic exact equalities survived both compiled filters')
