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
  for(int E:{6,18}){if((S-E)%D==0){
   Z q=(S-E)/D;
   if(q>u&&prime(q))hit(m,x,q);
  }
  Z v=S/D+1;
  if(v<=u||(S-E)%v!=0)continue;
  Z den=S-D*(v-1),num=S+E*(v-1);
  if(den>0&&num%den==0&&power(num/den,v)&&prime(v))hit(m,x,num/den);}
 }
}
#include "small618.hpp"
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
 if(d<=0){if(!k&&(-d==E||-d==6))hit(n,1,1);return;}
 if(!k&&gap>=0)return;
 if(!k&&false){locked++;return;}
 if(!k&&opens==1){
  auto [q,w,j]=f[idx];for(int E:{6,18}){Z a=F+E*(q-1),b=q*F-2*(n/w)*(q-1);
  if(b>0&&a%(b*w)==0){
   Z x=a/(b*w);
   if(x==1||power(x,j==2?Z(q*q):q))hit(n,x,1);}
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
     for(int a=step;a<=2;a++){
      Z w=a==1?q:Z(q*q),T=(q*w-1)/(q-1),D=2*n*w-s*T,S=s*T;
      if(D<=0)continue;
      Z J=a==1?Z(U*T):Z(U*q),K=a==1?Z(V*q):Z(V*(q-1)),B=2*K-J;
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
void confirm(L q){++candidates;}
using I=long;
constexpr U unit=1UL<<32, F=1UL<<32;
W toW(Z a){assert(a>=0&&a<(Z(1)<<128));return W(Z(a>>64).get_ui())<<64|a.get_ui();}
L stride;struct Search{
 U lo,hi,ceilB,root,slack;
 W A,B;
  inline void probe(U X){
  // Effective first coordinate X=q+1 for linear, q otherwise.
  U q=X|1UL;if(!(X&1))q=X-1;
  if(q<lo||q>hi)return;
  if(!(X&1)&&(q%3!=1||q%5==4||q%17==16))return;
  W Q=W(X)*unit;
  if(W(q)*unit>B){
   W den=Q-B;
   double z=double(B)*double(X-1)/double(den);
   if(z>=0x1p47){
   W y=B*(X-1)/den;
   W down=Q-A+unit/q+1;
   if(y<=q||(y<((~W(0)-slack*unit)/down)&&y*down+slack*unit<A*(X-1)))return;
   }else if(z>=0&&z<0x1p62){
    U y=U(z);
    if(y<(1UL<<47)){
     if(W(y+1)*den>B*(X-1)){
      if(y<=q)return;
      W low=Q-A+(unit/q+1);
      if(W(y)*low+slack*unit<A*(X-1))return;
     }
    }
   }
  }
  confirm(q);
 }
 W value(W R,U x){
  W den=W(x)*unit-R,num=R*(x-1);
  return (num/den)*F+((num%den)*F)/den;
 }
 void strip(U x,U L){
  // Upper chord, lower error in units 1/F.
  W y=value(B,x),end=value(B,x+L);
  U k=U((y-end)/L)%F;
  U delta=(unit+x-2)/(x-1);
  W z=value(A-delta,x);
  W err=y-z+2+L+(F+L-1)/L+(slack*F+x-2)/(x-1);
  if(err>=F){for(U i=0;i<L;i++)probe(x+i);return;}
  // Adjacent convergents of k/F. p/h is the last with h<=L.
  U d=F,r=k,h0=0,h=1;
  I sign=1; // p*h0 - prevP*h = -1 initially
  while(r){
   U a=d/r,n=h0+a*h;
   if(n>L)break;
   h0=h;h=n;U rem=d-a*r;d=r;r=rem;sign=-sign;
  }
  U inverse=sign>0?h-h0:h0;
  assert(h<=L&&h>0&&r*h<=F);
  U center=U(y%F)*h/F;
  I pad=I((U(err)*h+F-1)/F)+1;
  // i*p mod h must lie within pad of the floor of h*frac(y).
  if(2*pad+1>=I(h)){for(U i=0;i<L;i++)probe(x+i);return;}
  U i=((center+h-pad)*inverse)%h;
  for(I j=-pad;j<=pad;j++){
   for(U pos=i;pos<L;pos+=h){points++;probe(x+pos);}
   i+=inverse;if(i>=h)i-=h;
  }
 }
void run(W al,W be,L sl){
 slack=sl;
 lo=l;hi=h;A=al;B=be;ceilB=U((B+unit-1)/unit);
  root=U(cbrt(double(ceilB)*ceilB))+1;
  assert(W(root)*root*root>=W(ceilB)*ceilB);
  U cut=min(hi+2,ceilB+48*root);
  for(U x=cut;x<=hi+1;){
   U L=min(hi+2-x,(x-ceilB)/root);
   assert(L>0&&L<70000);
   blocks++;strip(x,L);x+=max(1UL,(x-ceilB)/root)*stride;
  }
 }
};
void forecast(L z){
 stride=z;
 L a,b,c,d,e;while(cin>>l>>h>>a>>b>>c>>d>>e){
 Search x;x.run((W(a)<<32)+b,(W(c)<<32)+d,e);++rows;
 }
 cout<<rows<<" "<<stride<<" "<<blocks<<" "<<points<<" "<<candidates<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 }
 int main(int argc,char** argv){layer::forecast(stoul(argv[1]));}
 