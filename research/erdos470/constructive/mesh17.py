from maprows import *
for mode in ('P','A'):
 audit=mode=='A'
 core=Path('tiny'+mode+'17.cpp').read_text().split('int main(')[0].replace('if(k==2&&','if(k==2&&')
 core='#include <sys/mman.h>\n#include <fcntl.h>\n#include <unistd.h>\n'+core
 if audit:core+='../'.replace('../','\nusing Z=N;using L=unsigned long;using W=__uint128_t;\n')
 t=Path('wide'+('check' if audit else 'main')+'618.cpp').read_text()
 t=t[t.index('namespace layer {'):].replace('E=18','E=2').replace('smallprimes.push_back(2);','::primes.push_back(2);').replace('2+18*h/d','2+2*h/d').replace('D*r+18','D*r+2').replace('D*r)>18','D*r)>2')
 t=t.replace('h<(1UL<<36)&&l>(1UL<<30)','h<(1UL<<36)&&l>(1UL<<20)').replace('unit=1UL<<27','unit=1UL<<27').replace('fine=1UL<<44','fine=1UL<<52').replace('i?1UL:unit','i?(unit/q+1):unit')
 t=t.replace('if(!fit(1)&&!fit(0))','if(!fit(1)&&(q%3!=1||!fit(0)))')
 if not audit:
  t=t.replace('Z S=s*H,D=2*m*x-S;', 'if(e<3&&(H%3==0||H%5==0||H%17==0))continue;Z S=s*H,D=2*m*x-S;')
  t=t[:t.index('   for(L i=0;i<2;i++){')]+'''
   // b=1, b=2, b>=3 with separate radius corrections
   W x=W(q)*fine;
   W sq=W(q)*q;
   for(L i=1;i<=3;i++){
    if((i==1&&q%3!=1)||(i==2&&q%3==1))continue;
    W dc=i==1?fine:i==2?(a-fine)/sq:0;
    W lc=i==1?fine:i==2?(b-fine+sq-1)/sq:fine/sq+1;
    L z=i==1?q:q-1;
    W y=b*z/(x-b+dc);
    if(y<=q)continue;
    W lower=x-a+lc;
    if(y>(~W(0)-tol*fine)/lower||y*lower+tol*fine>=a*z){confirm(q);return;}
   }
''' + t[t.index('  }else confirm(q);'):]
 else:
  t=t.replace('if(possible(m*p,s*(p+1),t*(p+1),V*p,p)','if((q%3==1&&possible(m*p,s*(p+1),t*(p+1),V*p,p))').replace('||possible(m*w,s*(w+p+1),t*(w+p+1),V*w,p)','||(q%3!=1&&possible(m*w,s*(w+p+1),t*(w+p+1),V*w,p))')
 t=t.replace('if(rows%10000==0)','if(rows%100000==0)')
 name='mesh'+mode+'17'
 Path(name+'.cpp').write_text(core+t)
 build(name)
