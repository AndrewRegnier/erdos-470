#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
// Independent traversal, no parity-stride change, no determinant shortcut.
#include <gmpxx.h>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cassert>
#include <ctime>
using namespace std;
int E;unsigned part,parts;unsigned long ticket=0;
using N=mpz_class;
using Row=vector<pair<N,N>>; // negative power = that magnitude or higher
using U=unsigned long;
U nodes=0,pairs=0,span=0;bool omit11;
vector<unsigned> primes;
void show(const char* tag){cout<<tag<<" "<<nodes<<" "<<pairs<<" "<<span<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;}
bool possible(N m,N s,N top,N bot,N p){
 N D=2*m-s,G=2*bot-top;
 if(D<=0)return false;
 if(G<=0)return true;
 N t=(top-1)/G;
 if(t>p&&s-t*D<=E)return true;
 ++t;
 return t>p&&D*t>s&&s+t*(s-D*t)<=E;
}
void search(Row f){
 if(++nodes%10000000==0)show("running");
 N M=1,S=1,F=1,Upp=1,Low=1;
 int k=7-f.size(),idx=-1;
 N cost;
 for(int i=f.size()-1;i>=0;i--){
  auto [p,x]=f[i];
  N w=abs(x),a=(p*w-1)/(p-1);
  M*=w;S*=a;
  if(x<0){
   Upp*=p;Low*=p-1;
   if(idx<0||p*w<cost){cost=p*w;idx=i;}
  }else{F*=a;Upp*=a;Low*=w;}
 }
 N d=2*M-S,g=2*Low-Upp;
 if(d<=0){assert(k||d!=-E);return;}
 if((omit11&&F%11==0)||E%gcd(2*M,F)!=0||(!k&&g>=0))return;
 if(idx>=0){
  auto &[p,x]=f[idx];
  N a=(1+p*x)/(1-p);
  if((omit11&&a%11==0)||E%gcd(2*M,F*a)!=0){x*=p;search(f);return;}
 }
 if(k&&g>0){
  N a=k==1?N((S-E+d-1)/d):N(S/d+1),b=(2*k*Low-1)/g;
  a=max(a,N(f.back().first+2));
  if(a>b)return;
  if(idx<0||b-a<(k==1?9:800)||cost>b*b*(k==2?N(b/2):N(24))){
   if(k==2&&b>=8388608)return;
   if(k==2&&ticket++%parts!=part)return;
   auto add=[&](N q){
    if(k==2){
     ++pairs;
     if((q%3==2||!possible(M*q,S*(q+1),Upp*(q+1),Low*q,q))&&
        !possible(M*q*q,S*(q*q+q+1),Upp*(q*q+q+1),Low*q*q,q)&&
        !possible(M*q*q*q,S*(q*q+1)*(q+1),Upp*q,Low*(q-1),q))return;
    }
    f.emplace_back(q,-q);search(f);f.pop_back();
   };
   if(k==2&&b-a>100){
    using W=__uint128_t;
    constexpr W scale=W(1)<<32;
    assert(b<(N(1)<<32)&&E==2);
    auto radius=[](N m,N d){
     N i=m/d,part=((m%d)<<32)/d;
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
       W numerator=maxR*(p-i),divisor=scale*(p+1-i)-maxR;
       if(divisor>~U(0)||maxR>~U(0)){keep=true;break;}
       double estimate=double(U(maxR))/double(U(divisor))*double(p-i);
       if(!(estimate>=0&&estimate<0x1p61)){keep=true;break;}
       W top=U(estimate);
       if((top+1)*divisor<=numerator){keep=true;break;}
       if(top<=p)continue;
       W den=scale*p-minR+(i?U(scale)/(p+1)+1:scale);
       W target=minR*(p-i),tolerance=cap>=p?3*scale:3*den/cap;
       if(target<=top*den+tolerance){keep=true;break;}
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
   }else if(b<=primes.back()){
    auto start=lower_bound(primes.begin(),primes.end(),a.get_ui());
    for(auto it=start;it!=primes.end()&&*it<=b;++it)add(N(*it));
   }else{
    for(N q=a;q<=b;q++)if(mpz_probab_prime_p(q.get_mpz_t(),15))add(q);
   }
   return;
  }
 }
 assert(idx>=0);
 auto &[p,x]=f[idx];
 x=-x;search(f);x*=-p;search(f);
}

using Z=N;using L=unsigned long;using W=__uint128_t;
namespace layer {
using U=unsigned long;
L rows=0,width=0,points=0,blocks=0,candidates=0,kept=0;
vector<L> primes;
Z m,s,V,g,d;
L l,h;
Row f;void visit(L q){
  f.emplace_back(N(q),-N(q));search(f);f.pop_back();
 }

// Refine the repeated class into two and at least three near the pole.
void confirm(L q){
 ++candidates;

 Z p=q,w=p*p,t=2*V-g;
 if((q%3==1&&possible(m*p,s*(p+1),t*(p+1),V*p,p))
  ||(q%3!=1&&possible(m*w,s*(w+p+1),t*(w+p+1),V*w,p))
  ||possible(m*w*p,s*(w*p+w+p+1),t*p,V*(p-1),p)){
   kept++;visit(q);
 }
}
void read(){
  f.clear();m=s=V=1;Z top=1;
  for(int i=0;i<5;i++){
   Z p,w;int j;cin>>p>>w>>j;assert(cin&&p>1&&w>=p&&j>=0&&j<=2);
   f.emplace_back(p,j?Z(-w):w);
   Z a=(w*p-1)/(p-1);m*=w;s*=a;
   if(j){top*=p;V*=p-1;}else{top*=a;V*=w;}
  }
  d=2*m-s;g=2*V-top;
  assert(d>0&&g>0&&l<=h);
 }
const L* bits;
void sieve(){
 int fd=open("/tmp/r7build/sieve36",O_RDONLY);assert(fd>=0);
 assert(lseek(fd,0,SEEK_END)==(1UL<<32));
 bits=static_cast<const L*>(mmap(nullptr,1UL<<32,PROT_READ,MAP_SHARED,fd,0));
 assert(bits!=MAP_FAILED);close(fd);
}
W pack(Z x){
 assert(x>=0&&x<(Z(1)<<128));
 return (W(Z(x>>64).get_ui())<<64)|x.get_ui();
}
void scan(){
 constexpr L unit=1UL<<27;
 assert(h<(1UL<<36)&&l>(1UL<<20));
 L A=Z(2*m*unit/d).get_ui(),B=Z(2*V*unit/g+1).get_ui();
 Z c=2+2*h/d;
 assert(A<=B&&B<(1UL<<63)&&c<100000);
 L tol=c.get_ui();
 constexpr L fine=1UL<<52;
 W a=pack(2*m*fine/d),b=pack(2*V*fine/g+1);
 auto probe=[&](L q){
  L Q=q*unit;
  if(Q>B){
   auto fit=[&](L i){
    L den=Q-B+(i?0:unit);
    double y=double(B)*double(q-i)/double(den);
    if(y>=0x1p62)return true;
    L r=L(y);
    if(W(r+1)*den<=W(B)*(q-i))return true;
    if(r<=q)return false;
    L lower=Q-A+(i?unit/q+1:unit);
    return W(r)*lower+tol*unit>=W(A)*(q-i);
   };
   if(!fit(1)&&(q%3!=1||!fit(0)))return;
  }

  if(W(q)*fine>b){
   for(L i=0;i<2;i++){
    W y=(b*(q-i))/(W(q+1-i)*fine-b);
    if(y<=q)continue;
    W lower=W(q)*fine-a+(i?fine/q+1:fine);
    if(y>(~W(0)-tol*fine)/lower||y*lower+tol*fine>=a*(q-i)){confirm(q);return;}
   }
  }else confirm(q);
 };
 for(L i=l>>7;i<=h>>7;i++){
  L v=bits[i];
  while(v){
   L q=i*128+2*__builtin_ctzl(v)+1;
   if(q>=l&&q<=h)probe(q);
   v&=v-1;
  }
 }
}
void execute(){E=2;parts=1;part=0;sieve();
::primes.push_back(2);
 while(cin>>l>>h){read();scan();rows++;width+=h-l+1;
 if(rows%100000==0)cout<<"progress "<<rows<<" "<<width<<" "<<candidates<<" "<<kept<<" "<<nodes<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 assert(cin.eof());
 cout<<"done "<<rows<<" "<<width<<" "<<candidates<<" "<<kept<<" "<<nodes<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);layer::execute();}
