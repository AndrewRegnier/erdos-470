from maprows import build,Path
s=Path('fiveaudit.cpp').read_text().replace('U nodes=0,pairs=0;', 'U nodes=0,pairs=0,span=0;bool omit11;').replace('<<pairs<<" "', '<<pairs<<" "<<span<<" "')
s=s.replace('if(E%gcd(2*M,F)!=0','if((omit11&&F%11==0)||E%gcd(2*M,F)!=0')
s=s.replace('if(E%gcd(2*M,F*a)!=0)','if((omit11&&a%11==0)||E%gcd(2*M,F*a)!=0)')
s=s.replace('cost>b*b*32','cost>b*b*(k==2?N(b/2):N(24))').replace('search({{3,-9}', 'omit11=E==22&&p>11;assert(p>=11&&(E==2||E==22));search({{3,-9}')
s=s.replace('if(b<=primes.back()){','''if(k==2&&b-a>100){
    using W=__uint128_t;
    constexpr W scale=W(1)<<43;
    assert(b<(N(1)<<40));
    auto radius=[](N m,N d){
     N i=m/d,part=((m%d)<<43)/d;
     return W(i.get_ui())*scale+part.get_ui();
    };
    W minR=radius(2*M,d),maxR=radius(2*Low,g)+1;
    U l=a.get_ui()|1,h=b.get_ui();
    span+=h-l+1;
    U cap=d>h?h:d.get_ui();
    auto trial=[&](U p){
     if(scale*p>maxR){
      bool keep=false;
      for(U i=0;i<2;i++){
       W top=maxR*(p-i)/(scale*(p+1-i)-maxR);
       if(top<=p)continue;
       W den=scale*p-minR+(i?scale/(p+1)+1:scale);
       W target=minR*(p-i),tolerance=32*den/min(cap,p);
       if(top>~W(0)/den||target<=top*den||target-top*den<=tolerance){keep=true;break;}
      }
      if(!keep)return;
     }
     add(N(p));
    };
    if(h<=primes.back()){
     for(auto i=lower_bound(primes.begin(),primes.end(),l);i!=primes.end()&&*i<=h;++i)trial(*i);
    }else for(U x=l;x<=h;x+=524288){
     U y=min(h,x+524287);
     vector<unsigned char> c((y-x)/2+1);
     for(U p:primes){
      if(p==2)continue;
      if(p*p>y)break;
      for(U j=max(p*p,((x+p-1)/p|1UL)*p);j<=y;j+=2*p)c[(j-x)/2]=1;
     }
     for(U i=0;i<c.size();i++)if(!c[i])trial(x+2*i);
    }
   }else if(b<=primes.back()){''')
s=s.replace('if(!possible(M*q,S*(q+1),Upp*(q+1),Low*q,q)&&','if((q%3==2||!possible(M*q,S*(q+1),Upp*(q+1),Low*q,q))&&')
s=s.replace('N t=(top-1)/G;', 'N t=(top-1)/G;')
Path('checkfive.cpp').write_text(s)
build('checkfive')
