using W=__uint128_t;
L span=0,kept=0;
vector<unsigned> primes;
L upto=1;
void extend(L h){
 if(upto>=h)return;
 if(upto==1){for(L p=2;p<=1000;p++)if(prime(Z(p)))primes.push_back(p);upto=1000;}
 while(upto<h){
  L a=upto+1,b=min({h,upto+2000000,upto*upto});
  vector<char> mark(b-a+1);
  for(L p:primes){
   if(p*p>b)break;
   for(L j=max(p*p,(a+p-1)/p*p);j<=b;j+=p)mark[j-a]=1;
  }
  for(L i=a;i<=b;i++)if(!mark[i-a])primes.push_back(i);
  upto=b;
 }
}
W wide(Z a){assert(a>=0&&a<(Z(1)<<128));return W(Z(a>>64).get_ui())<<64|a.get_ui();}
vector<L> screen(Z n,Z d,Z V,Z gap,Z l,Z h){
 assert(h<(Z(1)<<39));
 const L unit=1UL<<40;
 W A=wide(2*n*unit/d),B=wide((2*V*unit-1)/gap+1);
 L lo=l.get_ui(),hi=h.get_ui();
 span+=hi-lo+1;
 vector<L> out;
 L margin=d>hi?hi:d.get_ui();
 auto check=[&](L q){
  W Q=W(q)*unit;
  if(Q>B){
   auto fit=[&](bool linear){
    W r=B*(linear?q:q-1)/(Q-B+(linear?unit:0));
    if(r<=q)return false;
    W den=Q-A+(linear?unit:(unit+q-1)/q);
    W lhs=A*(linear?q:q-1);
    if(r>~W(0)/den||r*den>=lhs)return true;
    return lhs-r*den<=den*(1+E)/min(margin,q);
   };
   if(!fit(false)&&!(q%3==1&&fit(true)))return;
  }
  out.push_back(q);
 };
 L end=min(hi,100000000UL);
 extend(end);
 for(auto it=lower_bound(primes.begin(),primes.end(),lo);it!=primes.end()&&*it<=end;++it)check(*it);
 for(L x=max(lo|1UL,end+1);x<=hi;x+=2000000){
  L y=min(hi,x+1999999);
  vector<char> mark((y-x)/2+1);
  for(L p:primes){
   if(p==2)continue;
   if(p*p>y)break;
   for(L j=((x+p-1)/p|1UL)*p;j<=y;j+=2*p)mark[(j-x)/2]=1;
  }
  for(L q=x;q<=y;q+=2)if(!mark[(q-x)/2])check(q);
 }
 kept+=out.size();
 return out;
}
