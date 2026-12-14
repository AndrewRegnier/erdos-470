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
W pack(Z x){
 assert(x>=0&&x<(Z(1)<<128));
 return (W(Z(x>>64).get_ui())<<64)|x.get_ui();
}

#define REPLAY17
// Evaluate the upper rational function with 52 fractional bits by integer-part extraction.
// fineTop=floor(beta*T)+1, fineDiff=fineTop-floor(alpha*T). No floating point.
constexpr L T=1UL<<52;
W fineTop,fineDiff;
L allow,nearcount=0,exactprime=0,exactsent=0,stride=1,segment=1,seed=0;
double nearsecs=0;
void prepare(){
 fineTop=pack(2*V*T/g+1);
 fineDiff=fineTop-pack(2*m*T/d);
 assert(fineDiff<T && (fineTop>>52)<(1UL<<46));
 Z e=3+2*h/d;assert(e<100000);allow=e.get_ui();
}
inline bool admissible(L X){
 L q=(X-1)|1UL;
 return q>=l&&q<=h&&(q%3!=0)&&(q%5!=0)&&(q%7!=0)&&(q%11!=0)&&(q%13!=0)&&(q%17!=0)
  &&((X&1)||(q%3==1&&q%5!=4&&q%17!=16));
}
#include "child17.hpp"
inline void precise(L X){
 L q=(X-1)|1UL;
 L I=L(fineTop>>52),F=L(fineTop)&(T-1);
 if(X>I+(1UL<<21)){
  L v=X-I;
  W j=W(I)*(X-1);
  W z=j/v;
  W r=(j%v)*T+W(F)*(X-1+z);
  W den=W(v)*T-F;
  W y=z+r/den;
  if(y<=q)return;
  // upper remainder must be within radius, q-power and last-power uncertainty
  W err=fineDiff*(X-1+y)+W(allow)*T;
  if(X&1)err+=y*(T/q+1);
  if(r%den>err)return;
 }
 bool ok=false;
 for(const auto& c:children)if(child_possible(X,c)){ok=true;break;}
 if(!ok)return;
 ++exactsent;
 if(!mpz_probab_prime_p(Z(q).get_mpz_t(),10))return;
 ++exactprime;
 confirm(q);
}

constexpr L scale=L(1)<<34,mod=L(1)<<30;
W radius(Z n,Z d){
 Z a=n/d,b=(n%d)*scale/d;
 assert(a>1&&a<(Z(1)<<47));
 return W(a.get_ui())*scale+b.get_ui();
}
// List i in [0,N) with (a*i+b)%m <= w. Reduce to the first point after each wrap.
int select(L N,L a,L b,L m,L w,unsigned* dst){
 if(!N)return 0;
 if(w>=m-1){for(unsigned j=0;j<N;j++)dst[j]=j;return N;}
 if(a==0){if(b>w)return 0;for(unsigned j=0;j<N;j++)dst[j]=j;return N;}
 bool reverse=a>m/2;
 if(reverse){b=(b+(N-1)*a)%m;a=m-a;}
 L last=(a*(N-1)+b)/m;
 int n=0;
 if(w<a){
  if(last){
   n=select(last,(a-m%a)%a,(b+a-m%a)%a,a,w,dst);
   for(int k=0;k<n;k++)dst[k]=((L(dst[k])+1)*m-b+a-1)/a;
  }
  if(b<=w)dst[n++]=0;
 }else{
  for(L j=0;j<=last;j++){
   L first=j?(j*m-b+a-1)/a:0;
   for(L i=first;i<N&&a*i+b<=j*m+w;i++)dst[n++]=i;
  }
 }
 if(reverse)for(int k=0;k<n;k++)dst[k]=N-1-dst[k];
 return n;
}

inline W rounded(W a,W b){
  // a/b fits below 2^80 here. Computing one correction suffices in normal cases.
  W j=W(double(a)/double(b));
  if(j*b>a){
   W d=j*b-a;
   j-=d<=b?1:1+(d-1)/b;
  }else if(a-j*b>=b){
   W d=a-j*b;
   j+=d<2*b?1:d/b;
  }
  return j;
}
inline W scaled(W a,W b,L mod){
  W j=rounded(a,b);
  W rem=(a-j*b)*mod;
  L k=L(double(rem)/double(b));
  if(k*b>rem)--k;
  else if((k+1)*b<=rem)++k;
  assert(k*b<=rem&&(k+1)*b>rem);return j*mod+k;
}
struct Search{
 L slack;W low,high;
  W val(L x,W r){
  W a=r*(x-1),b=W(x)*scale-r;
  return scaled(a,b,mod);
 }
 void consider(L X){
  L p=X%2?X:X-1;
  if(!admissible(X))return;
  points++;
  if(W(p)*scale>high){
   W den=W(X)*scale-high;
   W y=rounded(high*(X-1),den);
   if(y<=p)return;
   W lower=W(X)*scale-low+scale/p+1;
   if(den>4*scale&&y*lower+slack*scale<low*(X-1))return;
  }
  precise(X);
 }
 void block(L x,L n){
  blocks++;
  W left=val(x,high),right=val(x+n,high);
  L j=L((W(x)*scale)/(W(x)*scale-high))+1;
  W bound=(high-low+scale/(x-1)+1)*j*j;
  W lower=left-(bound*mod/scale+2);
  // Integer affine majorant of the upper chord with slope rounded toward zero.
  assert(left>right);
  L delta=L(((left-right-1)/n)%mod);
  W error=left-lower+4+n+(2*mod+n-1)/n+(mod*slack+x-2)/(x-1);
  unsigned out[90000];
  int z=select(n,(mod-delta)%mod,L((left+1)%mod),mod,L(min(error,W(mod))),out);
  for(int i=0;i<z;i++)consider(x+out[i]);
 }
void run(){double started=clock()/double(CLOCKS_PER_SEC);prepare();
  low=radius(2*m,d);high=radius(2*V,g)+1;
  Z c=3+2*h/d;assert(c<900000);slack=c.get_ui();
  assert(h<(1UL<<47)&&high>=low);
  L beta=L(high/scale)+1;
  L a=0,b=3000000000;
  while(a+1<b){
   L w=(a+b)/2;
   if(W(w)*w*w>W(beta)*beta)b=w;else a=w;
  }
  assert(W(b)*b*b>W(beta)*beta);
  L cutoff=min(h+2,beta+80*b);
  for(L from=(l|1)+seed*4194304;from<cutoff;from+=4194304*segment){
   L to=min(cutoff-1,from+4194303);
   vector<unsigned char> marked((to-from)/2+1);
   for(L p:primes){
    if(p*p>to)break;
    for(L j=max(p*p,((from+p-1)/p|1UL)*p);j<=to;j+=p*2)marked[(j-from)/2]=1;
   }
   for(L k=0;k<marked.size();++k)if(!marked[k]){
    L q=from+2*k;nearcount++;consider(q);consider(q+1);
   }
  }
  nearsecs+=clock()/double(CLOCKS_PER_SEC)-started;
  for(L x=cutoff;x<=h+1;){
   L n=min(h+2-x,(x-beta)*2/b);
   assert(n&&n<=90000);
   block(x,n);x+=n*stride;
  }
 }
};

void execute(){
 E=2;parts=1;part=0;
 ::primes.push_back(2);
 vector<bool> mark(12000000);
 for(L p=3;p<mark.size();p+=2)if(!mark[p]){
  primes.push_back(p);for(L j=p*p;j<mark.size();j+=2*p)mark[j]=true;
 }
 double start=clock()/double(CLOCKS_PER_SEC);
 while(cin>>l>>h){
  read();assert(l>10000000000UL&&h<(1UL<<47)-2);
  auto f0=f;Z m0=m,s0=s,g0=g,d0=d,V0=V;L l0=l,h0=h;
  L count;cin>>count;assert(cin&&count&&count<=428);children.clear();
  for(L i=0;i<count;i++){
   cin>>l>>h;read();assert(l>=l0&&h<=h0);
   assert(m*d0>=m0*d&&V*g0<=V0*g&&d>=d0);
   prepare();children.push_back({l,h,fineTop,fineDiff});
  }
  f=f0;m=m0;s=s0;g=g0;d=d0;V=V0;l=l0;h=h0;
  Search x;x.run();++rows;width+=h-l+1;
 }
 assert(cin.eof()&&rows);
 cout<<((stride==1&&segment==1)?"done":"sample")<<" "<<rows<<" "<<width<<" "<<blocks<<" "<<points<<" "<<nearcount<<" "<<exactsent<<" "<<exactprime<<" "<<kept<<" "<<nodes<<" "<<nearsecs<<" "<<clock()/double(CLOCKS_PER_SEC)-start<<endl;
}
}
int main(int argc,char**argv){if(argc>1){assert(argc==4);layer::stride=stoul(argv[1]);layer::segment=stoul(argv[2]);layer::seed=stoul(argv[3]);assert(layer::stride&&layer::seed<layer::segment);}layer::execute();}
