from maprows import *
for mode in ('P','A'):
 audit=mode=='A'
 t=Path('mesh'+mode+'17.cpp').read_text()
 s=t[:t.index('const L* bits;')]+t[t.index('W pack('):t.index('void scan()')]+'\n#include "pole17.hpp"\n'
 f=Path('big'+('check' if audit else 'main')+'618.cpp').read_text()
 if audit:
  z=f[f.index('constexpr L scale'):f.index('void read()')].replace('<<44','<<34').replace('<<39','<<47').replace('20+18*h/d','3+2*h/d').replace('b=100000000','b=3000000000').replace('10000','60000')
  z=z.replace('if(p<l||p>h)return;','if(!admissible(X))return;').replace('confirm(p);','precise(X);').replace('beta+36*b','beta+24*b')
  z=z.replace('L from=l|1;','L from=(l|1)+seed*262144;').replace('from+=262144','from+=262144*segment').replace('L q=from+2*k;','L q=from+2*k;nearcount++;')
  z=z.replace('  for(L x=cutoff;', '  nearsecs+=clock()/double(CLOCKS_PER_SEC)-started;\n  for(L x=cutoff;').replace('block(x,n);x+=n;', 'block(x,n);x+=n*stride;')
 else:
  z='using I=long;\n'+f[f.index('constexpr U unit'):f.index('void read()')].replace('<<42','<<34').replace('<<39','<<47').replace('19+18*h/d','3+2*h/d').replace('ceilB+48*root','ceilB+24*root').replace('L<10000','L<60000')
  z=z[:z.index('  if(q<lo')]+'''  if(!admissible(X))return;
'''+z[z.index('  W Q=W(X)'):]
  z=z.replace('unit>>(63-__builtin_clzl(q))','unit/q+1').replace('1UL<<44','1UL<<46').replace('confirm(q);','precise(X);')
  z=z.replace('U l=lo|1;','U l=(lo|1)+seed*1048576;').replace('l+=1048576','l+=1048576*segment').replace('U q=l+2*i;','U q=l+2*i;nearcount++;')
  z=z.replace('  for(U x=cut;', '  nearsecs+=clock()/double(CLOCKS_PER_SEC)-started;\n  for(U x=cut;').replace('strip(x,L);x+=L;', 'strip(x,L);x+=L*stride;')
 z=z.replace('void run(){','void run(){double started=clock()/double(CLOCKS_PER_SEC);prepare();')
 s+=z+'''
void execute(){
 E=2;parts=1;part=0;
 '''+('::primes.push_back(2);' if audit else '')+'''
 vector<bool> mark(12000000);
 for(L p=3;p<mark.size();p+=2)if(!mark[p]){
  primes.push_back(p);for(L j=p*p;j<mark.size();j+=2*p)mark[j]=true;
 }
 double start=clock()/double(CLOCKS_PER_SEC);
 while(cin>>l>>h){
  read();assert(l>10000000000UL&&h<(1UL<<47)-2);
  Search x;x.run();++rows;width+=h-l+1;
 }
 assert(cin.eof()&&rows);
 cout<<((stride==1&&segment==1)?"done":"sample")<<" "<<rows<<" "<<width<<" "<<blocks<<" "<<points<<" "<<nearcount<<" "<<exactsent<<" "<<exactprime<<" "<<kept<<" "<<nodes<<" "<<nearsecs<<" "<<clock()/double(CLOCKS_PER_SEC)-start<<endl;
}
}
int main(int argc,char**argv){if(argc>1){assert(argc==4);layer::stride=stoul(argv[1]);layer::segment=stoul(argv[2]);layer::seed=stoul(argv[3]);assert(layer::stride&&layer::seed<layer::segment);}layer::execute();}
'''
 dest='far'+mode+'17';Path(dest+'.cpp').write_text(s);build(dest)
