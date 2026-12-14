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
int E; Z total=0,wide=0;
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
void stats(const char* tag){cout<<tag<<" E "<<E<<" nodes "<<nodes<<" pair trials "<<trials<<" terminal "<<terms<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<endl;}
#include <numeric>

// Odd q,v > 19, all positive exponents. Codes 0 = linear, 1 = even,
// 2 = odd >= 3. For each modulus, enumerate local (power,sum) cycles.
#include <set>
#include <array>
struct Mod{
 int m;
 unsigned masks[65][65]{};
 unsigned orbit[65][3][65][65]{};
 Mod(int z):m(z){
  set<pair<int,int>> all[3];
  for(int p=1;p<m;++p)if(std::gcd(p,m)==1){
   int w=1,h=1;
   for(int a=1;;a++){
    w=w*p%m;h=(h+w)%m;
    int i=a==1?0:a%2?2:1;
    if(orbit[p][i][w][h])break;
    orbit[p][i][w][h]=1;all[i].insert({w,h});
   }
  }
  unsigned tails[65][65]={};
  for(int i=0;i<3;i++)for(int j=i;j<3;j++)
   for(auto [w,h]:all[i])for(auto [x,y]:all[j])tails[w*x%m][h*y%m]|=1u<<(3*i+j);
  for(int n=0;n<m;n++)for(int s=0;s<m;s++)
   for(int w=0;w<m;w++)for(int h=0;h<m;h++)
    if(tails[w][h]&&(s*h-2*n*w-18)%m==0)masks[n][s]|=tails[w][h];
 }
 unsigned test(const Box& f){
  
  vector<pair<int,int>> states={{1,1}};
  for(const auto& r:f){
   int p=r.p.get_ui()%m;
   Z sum=(r.w*r.p-1)/(r.p-1);
   int w=mpz_fdiv_ui(r.w.get_mpz_t(),m),h=mpz_fdiv_ui(sum.get_mpz_t(),m);
   int x=w,y=h;
   vector<pair<int,int>> fresh;
   bool used[65][65]={},seen[65][65]={};
   do{seen[x][y]=true;
    for(auto [a,b]:states)if(!used[a*x%m][b*y%m]){
     used[a*x%m][b*y%m]=true;fresh.emplace_back(a*x%m,b*y%m);
    }
    if(!r.step)break;
    for(int a=0;a<r.step;++a){x=x*p%m;y=(y+x)%m;}
   }while(!seen[x][y]);
   states.swap(fresh);
  }
  unsigned ok=0;
  for(auto [a,b]:states)ok|=masks[a][b];
  return ok;
 }
};
vector<Mod*> mods;
Z survived[6][10];
void measure(const Box& f,Z width){
 unsigned mask=~0u;
 for(int i=0;i<mods.size();i++){
  mask&=mods[i]->test(f);
  if(mask)survived[i][9]+=width;
  for(int j=0;j<9;j++)if((mask>>j)&1)survived[i][j]+=width;
 }
}

void dfs(Box f){
 if(++nodes%1000000==0)cout<<"partial "<<nodes<<" "<<terms<<" "<<total<<" "<<wide<<endl;
 Z n=1,s=1,F=1,U=1,V=1,cost;
 int k=7-f.size(),idx=-1,opens=0;
 for(auto [p,w,j]:f){n*=w;if(!j)F*=(p*w-1)/(p-1);}
 if(E%gcd(2*n,F)!=0)return;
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
  if(idx<0||h-l<(k==1?6:600)||cost>h*h*(k==2?16:1)){
   if(k==2){Z width=h-l+1;measure(f,width);total+=width;terms++;if(width>wide)wide=width;return;}
   for(Z q=next(l-1);q<=h;q=next(q)){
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
      if(lo<=hi&&next(lo-1)<=hi){ok=true;break;}
      hi=(2*K-1)/B;lo=max(Z(q+1),Z(S/D+1));
      if(lo<=hi&&S+hi*(S-D*hi)<=E&&next(lo-1)<=hi){ok=true;break;}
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
int main(int argc,char**argv){
 assert(argc==4);int p=stoi(argv[1]),r=stoi(argv[2]);E=stoi(argv[3]);
 assert(p==13&&r==19&&E==18);for(int m:{64,27,7,13,19})mods.push_back(new Mod(m));if(r)dfs({{3,9,1},{7,7,1},{p,p,1},{r,r,1}});
 else dfs({{3,9,1},{5,25,2},{p,p,1}});
 for(int i=0;i<mods.size();i++){cout<<mods[i]->m; for(int j:{0,1,2,4,5,8,9})cout<<" "<<survived[i][j];cout<<endl;}cout<<"census "<<nodes<<" "<<terms<<" "<<total<<" "<<wide<<endl;
}
