from maprows import *
# Both partitions are independent and cover both targets.
for name in ['main618','check618']:
 audit=name=='check618'
 src=Path('small'+name+'.cpp').read_text()
 src=src[:src.index('int main(')]
 if audit:
  src=src.replace('vector<unsigned> primes;', 'vector<unsigned> smallprimes;').replace('primes.', 'smallprimes.').replace('p:primes','p:smallprimes')
  src+='\nusing Z=N;using L=unsigned long;using W=__uint128_t;\n'
  cb='''Row f;void visit(L q){
  f.emplace_back(N(q),-N(q));search(f);f.pop_back();
 }'''
  push='f.emplace_back(p,j?Z(-w):w);'
 else:
  cb='''Box f;void visit(L q){
   f.push_back({Z(q),Z(q),1});dfs(f);f.pop_back();
  }'''
  push='f.push_back({p,w,j});'
 src+='''
namespace layer {
using U=unsigned long;
L rows=0,width=0,points=0,blocks=0,candidates=0,kept=0;
vector<L> primes;
Z m,s,V,g,d;
L l,h;
'''+cb+'''
void confirm(L q){
 ++candidates;
 Z p=q;
 if(!mpz_probab_prime_p(p.get_mpz_t(),12))return;
 ++kept;
 visit(q);
}
'''
 if audit:
  t=Path('cross618.cpp').read_text()
  src+=t[t.index('constexpr L'):t.index('L count_blocks')]+t[t.index('W radius'):t.index('struct Search')]
  src+='''struct Search{
 L slack;W low,high;
 '''
  src+=t[t.index(' W val('):t.index(' void run(')].replace('visits++','points++').replace('count_blocks++','blocks++').replace('verify(p)','confirm(p)')
  src+='''void run(){
  low=radius(2*m,d);high=radius(2*V,g)+1;
  Z c=20+18*h/d;assert(c<100000);slack=c.get_ui();
  assert(h<(1UL<<39)&&high>=low);
'''
  src+=t[t.index('  L beta='):t.index('int main(')].replace('near++;','').replace('beta+64*b','beta+36*b')
 else:
  t=Path('audit618.cpp').read_text()
  src+='using I=long;\n'+t[t.index('constexpr U unit'):t.index('bool prime(')]
  src+='''struct Search{
 U lo,hi,ceilB,root,slack;
 W A,B;
 '''
  src+=t[t.index(' inline void probe'):t.index(' void run(')].replace('passed++;exact(q);','confirm(q);')
  src+='''void run(){
   lo=l;hi=h;
   Z c=19+18*h/d;assert(c<100000);slack=c.get_ui();
   A=toW(2*m*unit/d);B=toW(2*V*unit/g+1);
   assert(hi<(1UL<<39)&&B>=A);
'''
  src+=t[t.index('ceilB=U('):t.index('int main(')].replace('nearcount++;','').replace('ceilB+128*root','ceilB+48*root')
 src+='''void read(){
  f.clear();m=s=V=1;Z top=1;
  for(int i=0;i<5;i++){
   Z p,w;int j;cin>>p>>w>>j;assert(cin&&p>1&&w>=p&&j>=0&&j<=2);
   '''+push+'''
   Z a=(w*p-1)/(p-1);m*=w;s*=a;
   if(j){top*=p;V*=p-1;}else{top*=a;V*=w;}
  }
  d=2*m-s;g=2*V-top;
  assert(d>0&&g>0&&l<=h);
 }
void execute(){
 E=18;parts=1;part=0;
 vector<bool> c(800000);
 for(L p=3;p<c.size();p+=2)if(!c[p]){
  primes.push_back(p);for(L j=p*p;j<c.size();j+=2*p)c[j]=true;
 }
 '''+('smallprimes.push_back(2);' if audit else '')+'''
 while(cin>>l>>h){
  read();Search x;x.run();++rows;width+=h-l+1;
  if(rows%10==0)cout<<"progress "<<rows<<" "<<width<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 assert(cin.eof());
 cout<<"done "<<rows<<" "<<width<<" "<<blocks<<" "<<points<<" "<<candidates<<" "<<kept<<" "<<nodes<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
}
int main(){layer::execute();}
'''
 dest='big'+name
 Path(dest+'.cpp').write_text(src)
 build(dest)
