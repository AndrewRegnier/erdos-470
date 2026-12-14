from maprows import Path,build
s=Path('fastfive.cpp').read_text()
s=s.replace('#include "fastpair.hpp"','#include "pair19.hpp"\nunsigned part,parts;L ticket=0;')
s=s.replace('vector<L> list;', 'if(k==2&&ticket++%parts!=part)return;\n   vector<L> list;')
s=s.replace('assert(argc==4);','assert(argc==6);part=stoul(argv[4]);parts=stoul(argv[5]);assert(part<parts);')
s=s.replace('stats("complete");','cout<<"partition "<<part<<" "<<parts<<" "<<ticket<<endl;stats("complete");')
s=s.replace('if(lo<=hi&&next(lo-1)<=hi)', 'if(lo<=hi&&(hi-lo>32||next(lo-1)<=hi))')
s=s.replace('if(lo<=hi&&S+hi*(S-D*hi)<=E&&next(lo-1)<=hi)', 'if(lo<=hi&&S+hi*(S-D*hi)<=E&&(hi-lo>32||next(lo-1)<=hi))')
h=Path("fastpair.hpp").read_text()
a=h.index(' assert(h<')
b=h.index('  out.push_back(q);')
h=h[:a]+''' assert(h<(Z(1)<<32)&&E==2);
 const L unit=1UL<<31;
 L A=Z(2*n*unit/d).get_ui(),B=Z((2*V*unit-1)/gap+1).get_ui();
 L lo=l.get_ui(),hi=h.get_ui();
 span+=hi-lo+1;
 vector<L> out;
 bool large=d>=hi;
 auto check=[&](L q){
  L Q=q*unit;
  if(Q>B&&large){
   auto fit=[&](L i){
    L denominator=Q-B+(i?0:unit);
    // The floating point operation only proposes an integer upper bound.
    double guess=double(B)*double(q-i)/double(denominator);
    if(!(guess>=0&&guess<0x1p62))return true;
    L r=L(guess);
    if(W(r+1)*denominator<=W(B)*(q-i))return true;
    if(r<=q)return false;
    L correction=i?(unit>>(63-__builtin_clzl(q))):unit;
    L den=Q-A+correction;
    // den <= q*unit since A >= unit. Slack <= 3*unit.
    return W(A)*(q-i)<=W(r)*den+3*unit;
   };
   if(!fit(1)&&!(q%3==1&&q%5!=4&&q%19!=18&&fit(0)))return;
  }
'''+h[b:]
h=h.replace('min(hi,100000000UL)','min(hi,1050000000UL)')
Path('pair19.hpp').write_text(h)
Path('nineteen.cpp').write_text(s)
t=Path('checkfive.cpp').read_text().replace('int E;', 'int E;unsigned part,parts;unsigned long ticket=0;')
t=t.replace('auto add=[&](N q){','if(k==2&&ticket++%parts!=part)return;\n   auto add=[&](N q){')
t=t.replace('assert(argc==4);','assert(argc==6);part=stoul(argv[4]);parts=stoul(argv[5]);assert(part<parts);')
t=t.replace('show("complete");','cout<<"partition "<<part<<" "<<parts<<" "<<ticket<<endl;show("complete");')
t=t.replace('if(k==2&&b-a>100){','if(k==2&&b-a>100){')
t=t.replace('constexpr W scale=W(1)<<43;', 'constexpr W scale=W(1)<<32;').replace('rem<<43','rem<<32').replace('((m%d)<<43)','((m%d)<<32)').replace('assert(b<(N(1)<<40));','assert(b<(N(1)<<32)&&E==2);')
a=t.index('       W top=')
b=t.index('      }\n      if(!keep)',a)
t=t[:a]+'''       W numerator=maxR*(p-i),divisor=scale*(p+1-i)-maxR;
       if(divisor>~U(0)||maxR>~U(0)){keep=true;break;}
       double estimate=double(U(maxR))/double(U(divisor))*double(p-i);
       if(!(estimate>=0&&estimate<0x1p61)){keep=true;break;}
       W top=U(estimate);
       if((top+1)*divisor<=numerator){keep=true;break;}
       if(top<=p)continue;
       W den=scale*p-minR+(i?U(scale)/(p+1)+1:scale);
       W target=minR*(p-i),tolerance=cap>=p?3*scale:3*den/cap;
       if(target<=top*den+tolerance){keep=true;break;}
''' +t[b:]
t=t.replace('vector<U> primes;', 'vector<unsigned> primes;').replace('20000001','520000001')
Path('second19.cpp').write_text(t)
for name in ['nineteen','second19']:build(name)
