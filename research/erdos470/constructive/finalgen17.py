from maprows import *
for mode in ['P','A']:
 t=Path('speed'+mode+'17.cpp').read_text()
 h=Path('pole17.hpp').read_text().replace('inline void precise','''#include "child17.hpp"
inline void precise''').replace(' ++exactsent;', ''' bool ok=false;
 for(const auto& c:children)if(child_possible(X,c)){ok=true;break;}
 if(!ok)return;
 ++exactsent;''')
 t=t.replace('#include "pole17.hpp"',('#define REPLAY17\n' if mode=='A' else '')+h)
 t=t.replace('  Search x;x.run();','''  auto f0=f;Z m0=m,s0=s,g0=g,d0=d,V0=V;L l0=l,h0=h;
  L count;cin>>count;assert(cin&&count&&count<=428);children.clear();
  for(L i=0;i<count;i++){
   cin>>l>>h;read();assert(l>=l0&&h<=h0);
   assert(m*d0>=m0*d&&V*g0<=V0*g&&d>=d0);
   prepare();children.push_back({l,h,fineTop,fineDiff});
  }
  f=f0;m=m0;s=s0;g=g0;d=d0;V=V0;l=l0;h=h0;
  Search x;x.run();''')

 # Child slack uses the parent lower bound on deficiency after q insertion. For linear q, D>=d0 when q>beta.
 t=t.replace('W j=W(double(a)/double(b));','W j=W(double(a)/double(b));')
 t=t.replace('return j*mod+k;', 'assert(k*b<=rem&&(k+1)*b>rem);return j*mod+k;')
 dest='final'+mode+'17'
 Path(dest+'.cpp').write_text(t);build(dest)
