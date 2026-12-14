#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <cassert>
#include <algorithm>
using namespace std;
using Z=mpz_class;
using L=unsigned long;
struct Free{Z p,w,j;};
L nodes,leaves;
Z lo,hi,R,rad;
void leaf(Z m,Z s){
 assert(gcd(m,s)==1&&s%3==2);
 ++leaves;
 Z d=2*m-s;assert(d>0);
 Z k=gcd(s,d);assert(k==1||k==2);
 Z mod=d/k,a=s/k,x;
 if(!mpz_invert(x.get_mpz_t(),a.get_mpz_t(),mod.get_mpz_t()))abort();
 Z start=(x*(2/k)+mod-1)%mod;
 for(Z T=start;T<=hi+R;T+=mod){
  Z P=(s*(T+1)-2)/d;
  Z D=T*T-4*P;
  if(D<0||!mpz_perfect_square_p(D.get_mpz_t()))continue;
  Z q=(T-sqrt(D))/2,r=T-q;
  assert(q<lo||q>hi||q>=r||q%3!=1||r%3!=1||!mpz_probab_prime_p(q.get_mpz_t(),20)||!mpz_probab_prime_p(r.get_mpz_t(),20));
 }
}
void dfs(Z m,Z s,vector<Free> f){
 ++nodes;
 bool flexible=false;
 for(auto &r:f)if(r.p%3==1)flexible=true;
 if(!flexible&&s%3!=2)return;
 if(f.empty()){leaf(m,s);return;}
 Z U=s,V=2*m,minP;int i=-1;
 for(int j=0;j<f.size();j++){
  auto &r=f[j];U*=r.p;V*=r.p-1;
  if(i<0||r.p*r.w<minP){minP=r.p*r.w;i=j;}
 }
 // Delta=U(q+1)(v+1)-Vqv positive and divisible by gcd(U,V).
 // Tail error from E=2 is V/(m prod w) < 1/2 at these minima.
 Z W=m;for(auto &r:f)W*=r.w;
 assert(2*V<W);
 if(minP*gcd(U,V)>2*f.size()*U*(hi+1)*(R+1))return;
 Free x=f[i];
 f.erase(f.begin()+i);
 Z H=(x.w*x.p-1)/(x.p-1);
 if(gcd(H,rad)==1)dfs(m*x.w,s*H,f);
 x.w*=x.p;if(x.j==2)x.w*=x.p;
 f.push_back(x);dfs(m,s,f);
}
int main(){
 Z width,covered=0;
 while(cin>>width>>lo>>hi){
  vector<Free> f;Z U=1,V=1,m=1,s=1;rad=1;
  for(int i=0;i<5;i++){
   Free x;cin>>x.p>>x.w>>x.j;rad*=x.p;
   if(x.j==0){m*=x.w;s*=(x.p*x.w-1)/(x.p-1);}
   else{U*=x.p;V*=x.p-1;f.push_back(x);}
  }
  if(f.size()<4)continue;
  U*=s;V*=m;
  assert(gcd(rad,s)==1);
  lo+=(lo%2==0);
  while(!mpz_probab_prime_p(lo.get_mpz_t(),15)||lo%3!=1)lo+=2;
  Z g=2*V*lo-U*(lo+1);assert(g>0);
  R=(U*(lo+1)-1)/g;
  dfs(m,s,f);
  covered+=width;
  cout<<width<<" "<<covered<<" "<<nodes<<" "<<leaves<<endl;
 }
 cout<<"complete "<<covered<<" "<<nodes<<" "<<leaves<<endl;
}
