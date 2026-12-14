// Four assigned bases. All exponents positive, 3-adic exponent >= 2.
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cassert>
#include <ctime>
using namespace std;using Z=mpz_class;unsigned long counts[4],widths[4];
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
#include "pair19.hpp"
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
   if(k==2){
    Z lft=l,rgt=h;
    int tier=(rgt>=8388608)+(rgt>=2147483648UL)+(rgt>=(Z(1)<<36));
    auto w=Z(rgt-lft+1).get_ui(); counts[tier]++;widths[tier]+=w;
    if(tier){
     cout<<lft<<" "<<rgt;
     for(auto [p,w,j]:f)cout<<" "<<p<<" "<<w<<" "<<j;
     cout<<"\n";
    }
    return;
   }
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
int main(int argc,char**argv){ios::sync_with_stdio(false);cin.tie(nullptr);
 assert(argc==6);part=stoul(argv[4]);parts=stoul(argv[5]);assert(part<parts);int p=stoi(argv[1]),r=stoi(argv[2]);E=stoi(argv[3]);
 assert(r==0&&(E==2||E==22)&&p>=11);absent=E==22&&p!=11;
 dfs({{3,9,1},{5,25,2},{p,p,1}});
 cout<<"lock rejects "<<locked<<endl;
 for(int z=0;z<4;z++)cout<<"tier "<<z<<" "<<counts[z]<<" "<<widths[z]<<endl;
 cout<<"partition "<<part<<" "<<parts<<" "<<ticket<<endl;stats("complete");
}
