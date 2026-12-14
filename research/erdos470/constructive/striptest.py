"""Test production strip extraction with exact forced hits at block endpoints and interiors."""
from maprows import *
s=Path('curve.cpp').read_text()
s=s[:s.index(' inline void probe')]+''' U forced;bool ok;
 void probe(U X){if(X==forced)ok=true;}
'''+s[s.index(' W value('):]
s=s[:s.index(' void run(U')]+'''};
#include <random>
int main(){
 mt19937_64 rng(470);
 for(U i=0;i<200000;i++){
  U x=(1UL<<(27+rng()%11))+rng()%10000000;
  U L=1+rng()%5000;
  U p=x+(i%3==0?0:i%3==1?L-1:rng()%L);
  U y=p+1+rng()%(p*2);
  // Exact radius p*y/(p+y-1) gives f(p)=y.
  Group g;g.A=W(p)*y*unit/(p+y-1);g.B=g.A+1;
  U ceilB=U((g.B+unit-1)/unit);
  if(W(x-ceilB)*(x-ceilB)*(x-ceilB)<W(L)*L*L*ceilB*ceilB)continue;
  g.forced=p;g.ok=false;g.strip(x,L);assert(g.ok);tests++;
 }
 cout<<"forced hits "<<tests<<endl;
}
'''
Path('striptest.cpp').write_text(s)
build('striptest')
subprocess.run(['/tmp/r7build/striptest'],check=True)
