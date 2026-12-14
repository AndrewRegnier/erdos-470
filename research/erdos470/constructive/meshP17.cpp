#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
// Four assigned bases. All exponents positive, 3-adic exponent >= 2.
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cassert>
#include <ctime>
using namespace std;
using Z=mpz_class;
using L=unsigned long;
struct Slot{Z p,w;int step;};
using Box=vector<Slot>;
int E;
L locked;
bool reachable(const Box& f,const Z& n,const Z& F){
 unsigned bits=min(10UL,mpz_scan1(F.get_mpz_t(),0));
 if(bits<3)return true;
 unsigned mask=(1U<<(bits-1))-1, residues[512],count=1;
 bool used[512]={};
 residues[0]=n.get_ui()&mask;used[residues[0]]=true;
 unsigned want=(-E/2)&mask;
 if(used[want])return true;
 for(const auto &r:f)if(r.step){
  unsigned p=r.p.get_ui()&mask;
  if(r.step==2)p=p*p&mask;
  for(unsigned i=0;i<count;i++){
   unsigned x=residues[i]*p&mask;
   if(x==want)return true;
   if(!used[x]){used[x]=true;residues[count++]=x;}
  }
 }
 return false;
}

L nodes,terms,trials;
bool prime(const Z&q){return mpz_probab_prime_p(q.get_mpz_t(),12);}
Z next(Z x){Z y;mpz_nextprime(y.get_mpz_t(),x.get_mpz_t());return y;}
bool power(Z x,Z q){if(x<q)return false;while(x%q==0)x/=q;return x==1;}
void hit(Z m,Z x,Z y){cerr<<"candidate "<<m<<" "<<x<<" "<<y<<endl;abort();}
void terminal(Z m,Z s,Z u){
 ++terms;
 Z A=(2*m-s)*u-2*m,cap;
 assert(A!=0);
 if(A>0){Z v=(s*u+A-1)/A;cap=s*v+(u-1)*(v-1)*(2*m*s+s*u*v*E);}
 else cap=(s-1)/(-A);
 for(Z x=u;x<=cap;x*=u){
  Z S=s*((u*x-1)/(u-1)),D=2*m*x-S;
  if(D<=0)break;
  if(E%gcd(D,S)!=0)continue;
  if((S-E)%D==0){
   Z q=(S-E)/D;
   if(q>u&&prime(q))hit(m,x,q);
  }
  Z v=S/D+1;
  if(v<=u||(S-E)%v!=0)continue;
  Z den=S-D*(v-1),num=S+E*(v-1);
  if(den>0&&num%den==0&&power(num/den,v)&&prime(v))hit(m,x,num/den);
 }
}
#include "fast17.hpp"
unsigned part,parts;L ticket=0;
bool absent;
void stats(const char* tag){cout<<tag<<" E "<<E<<" nodes "<<nodes<<" pair trials "<<trials<<" terminal "<<terms<<" span "<<span<<" kept "<<kept<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<endl;}
void dfs(Box f){
 if(++nodes%5000000==0)stats("running");
 Z n=1,s=1,F=1,U=1,V=1,cost;
 int k=7-f.size(),idx=-1,opens=0;
 for(auto [p,w,j]:f){n*=w;if(!j)F*=(p*w-1)/(p-1);}
 if((absent&&F%11==0)||E%gcd(2*n,F)!=0)return;
 for(int i=0;i<f.size();i++){
  auto &[p,w,j]=f[i];
  if(j){
   if(j==1&&E%gcd(2*n,F*(p+1))!=0){
    j=2;
    if(w%(p+1)!=1){w*=p;n*=p;}
   }
   Z step=j==2?Z(p*p):p;
   for(int a=0;a<4&&E%gcd(2*n,F*((p*w-1)/(p-1)))!=0;a++){w*=step;n*=step;}
   U*=p;V*=p-1;
   if(idx<0||p*w<cost){idx=i;cost=p*w;}
   ++opens;
  }else{U*=(p*w-1)/(p-1);V*=w;}
  s*=(p*w-1)/(p-1);
 }
 Z d=2*n-s,gap=2*V-U;
 if(d<=0){if(!k&&-d==E)hit(n,1,1);return;}
 if(!k&&gap>=0)return;
 if(!k&&!reachable(f,n,F)){locked++;return;}
 if(!k&&opens==1){
  auto [q,w,j]=f[idx];Z a=F+E*(q-1),b=q*F-2*(n/w)*(q-1);
  if(b>0&&a%(b*w)==0){
   Z x=a/(b*w);
   if(x==1||power(x,j==2?Z(q*q):q))hit(n,x,1);
  }
  return;
 }
 if(k&&gap>0){
  Z l=k==1?Z((s-E+d-1)/d):Z(s/d+1);
  l=max(l,Z(f.back().p+1));
  Z h=1+(k*U-1)/gap;
  if(l>h)return;
  if(h-l<25&&next(l-1)>h)return;
  if(idx<0||h-l<(k==1?6:600)||cost>h*h*(k==2?Z(h):Z(1))){
   if(k==2&&h>=8388608)return;
   if(k==2&&ticket++%parts!=part)return;
   vector<L> list;
   bool fast=k==2&&h-l>60;
   if(fast)list=screen(n,d,V,gap,l,h);
   L i=0;
   for(Z q=fast?Z(0):next(l-1);fast?i<list.size():q<=h;q=fast?Z(0):next(q)){
    if(fast)q=list[i++];
    if(F%q==0)continue;
    int step=E%gcd(2*n,F*(q+1))==0?1:2;
    if(k==1&&step==2&&s+q*(s-d*q)>E)continue;
    if(k==2){
     trials++;
     bool ok=false;
     for(int a=step;a<=3;a++){
      Z w=a==1?q:(a==2?Z(q*q):Z(q*q*q)),T=(q*w-1)/(q-1),D=2*n*w-s*T,S=s*T;
      if(D<=0)continue;
      Z J=a!=3?Z(U*T):Z(U*q),K=a!=3?Z(V*w):Z(V*(q-1)),B=2*K-J;
      if(B<=0){ok=true;break;}
      Z hi=(J-1)/B,lo=max(Z(q+1),Z((S-E+D-1)/D));
      if(lo<=hi&&(hi-lo>32||next(lo-1)<=hi)){ok=true;break;}
      hi=(2*K-1)/B;lo=max(Z(q+1),Z(S/D+1));
      if(lo<=hi&&S+hi*(S-D*hi)<=E&&(hi-lo>32||next(lo-1)<=hi)){ok=true;break;}
     }
     if(!ok)continue;
     if(idx<0){terminal(n,s,q);continue;}
    }
    f.push_back({q,step==1?q:Z(q*q),step});dfs(f);f.pop_back();
   }
   return;
  }
 }
 assert(idx>=0);
 auto &r=f[idx];int j=r.step;r.step=0;dfs(f);r.step=j;r.w*=r.p;if(j==2)r.w*=r.p;dfs(f);
}
namespace layer {
using U=unsigned long;
L rows=0,width=0,points=0,blocks=0,candidates=0,kept=0;
vector<L> primes;
Z m,s,V,g,d;
L l,h;
Box f;void visit(L q){
   f.push_back({Z(q),Z(q),1});dfs(f);f.pop_back();
  }

// Refine the repeated class into two and at least three near the pole.
void confirm(L q){
 ++candidates;
 Z p=q,x=1,H=1,top=2*V-g;
 for(int e=1;e<=3;e++){
  x*=p;H+=x;
  if(e<3&&(H%3==0||H%5==0||H%17==0))continue;Z S=s*H,D=2*m*x-S;
  if(D<=0)break;
  Z a=top*(e==3?p:H),b=2*V*(e==3?Z(p-1):x)-a;
  if(b>0){
   Z r=(a-1)/b;
   if(r<=p||D*r+2<S){
    ++r;
    if(r<=p||D*r<=S||S+r*(S-D*r)>2)continue;
   }
  }
  kept++;visit(q);return;
 }
}
void read(){
  f.clear();m=s=V=1;Z top=1;
  for(int i=0;i<5;i++){
   Z p,w;int j;cin>>p>>w>>j;assert(cin&&p>1&&w>=p&&j>=0&&j<=2);
   f.push_back({p,w,j});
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
    L lower=Q-A+(i?(unit/q+1):unit);
    return W(r)*lower+tol*unit>=W(A)*(q-i);
   };
   if(!fit(1)&&(q%3!=1||!fit(0)))return;
  }

  if(W(q)*fine>b){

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

 while(cin>>l>>h){read();scan();rows++;width+=h-l+1;
 if(rows%100000==0)cout<<"progress "<<rows<<" "<<width<<" "<<candidates<<" "<<kept<<" "<<nodes<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 assert(cin.eof());
 cout<<"done "<<rows<<" "<<width<<" "<<candidates<<" "<<kept<<" "<<nodes<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);layer::execute();}
