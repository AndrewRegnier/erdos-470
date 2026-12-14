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
 assert(h<(Z(1)<<32)&&E==18);
 const L unit=1UL<<31;
 L A=Z(2*n*unit/d).get_ui(),B=Z((2*V*unit-1)/gap+1).get_ui();
 L lo=l.get_ui(),hi=h.get_ui();
 span+=hi-lo+1;
 vector<L> out;
 bool large=d>=hi;L tol=d>=18*hi?2:19;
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
    // den <= q*unit since A >= unit. Slack <= 19*unit.
    return W(A)*(q-i)<=W(r)*den+tol*unit;
   };
   if(!fit(1)&&!(q%7!=6&&q%13!=12&&q%19!=18&&fit(0)))return;
  }
  out.push_back(q);
 };
 L end=min(hi,80000000UL);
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
