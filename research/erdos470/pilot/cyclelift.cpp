// Refine surviving half-exponents k, a=2k-1+(E mod 2), m=(J*S-Ep)/2.
#include <algorithm>
#include <iostream>
#include <vector>
#include <cassert>
#include <cstdint>
using namespace std;
using I=int64_t;
constexpr int L=720720;
I pw(I x,int k,I m){I a=1;for(;k;k>>=1,x=x*x%m)if(k&1)a=a*x%m;return a;}
bool prime(int x){for(int t=2;t*t<=x;t++)if(x%t==0)return false;return x>1;}
struct Rule {
 int r;
 vector<unsigned char> sq;
 Rule(int q):r(q){
   if(q<=50000){
     sq.resize(q);
     for(I x=0;x<q;x++)sq[x*x%q]=1;
   }
 }
 bool square(I x)const{return sq.empty()?pw(x,(r-1)/2,r)!=r-1:sq[x];}
};
vector<int> ts;
vector<vector<Rule>> lists;
void build(){
 for(int t=1;t<=307;t++)if(t==1||(prime(t)&&L%t)){
   ts.push_back(t); lists.emplace_back();
   for(int d=2;d<=2*L;d+=2)if((2*L)%d==0&&prime(d*t+1))lists.back().emplace_back(d*t+1);
 }
}
bool necessary(int p,int E,int J,int k,const vector<Rule>& rules){
 for(auto &b:rules){
    I r=b.r,z=p%r;
    if(z<2)continue;
    I s=(pw(z,2*k+E%2,r)+r-1)*pw(z-1,r-2,r)%r;
    if(!b.square((2*J*s+2LL*E*(r-z))%r))return false;
 }
 return true;
}
bool force(int p,int E,int J,int k,int t,const vector<Rule>& rules,bool base){
 vector<int> alive;
 for(int h=base?1:0;h<t;h++)alive.push_back(h);
 for(auto &b:rules){
    I r=b.r,z=p%r;
    if(z<2)continue;
    I step=pw(z,2*L,r);
    I v=2LL*J*pw(z-1,r-2,r)%r;
    I u=v*pw(z,2*k+E%2,r)%r;
    v=(2LL*E*(r-z)+r-v)%r;
    I x=u;
    int i=0,j=0;
    for(int h:alive){
      for(;i<h;i++)x=x*step%r;
      if(b.square((x+v)%r))alive[j++]=h;
    }
    alive.resize(j);
    if(alive.empty())return true;
 }
 return false;
}
int main(){
 build();
 int E,J,p,c,k,last;
 while(cin>>E>>J>>p>>c>>k>>last){
   assert(E>0&&E<=26&&J%2&&J>0&&J<=101&&p<=10000000&&p>2&&k>=0&&k<L);
   vector<int> ks{k};
   if(c==2)ks.push_back(last);
   if(c>2){
     // Recompute a superset of surviving classes independently.
     for(int h=0;h<L;h++)if(h!=k&&necessary(p,E,J,h,lists[0]))ks.push_back(h);
   }
   cout<<E<<" "<<J<<" "<<p;
   for(int h:ks){
     if(!necessary(p,E,J,h,lists[0]))continue;
     if(h>16){
       bool gone=false;
       for(int i=1;i<(int)ts.size();i++)if(force(p,E,J,h,ts[i],lists[i],false)){gone=true;break;}
       if(!gone)cout<<" ?"<<h;
     }else{
       cout<<" :"<<h;
       for(int i=1;i<(int)ts.size();i++)if(force(p,E,J,h,ts[i],lists[i],true))cout<<" "<<ts[i];
     }
   }
   cout<<"\n";
 }
}
