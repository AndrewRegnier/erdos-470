#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using U=uint64_t; using W=__uint128_t;
struct H{U x,s;};
bool cmp(H a,H b){return W(a.s)*b.x<W(b.s)*a.x;}
void gen(vector<H>&out,const vector<U>&p,int i,int k,H a){
 if(!k){out.push_back(a);return;}
 for(;i+k<=int(p.size());++i){
 U v=p[i];assert(a.s<=UINT64_MAX/(v+1));
 gen(out,p,i+1,k-1,{a.x*v,a.s*(v+1)});
 }}
void print(W n){if(n>=10)print(n/10);cout<<int(n%10);}
void run(U C,U S,U E,vector<H>&A,vector<H>&B,bool test=false){
 sort(A.begin(),A.end(),cmp);sort(B.begin(),B.end(),cmp);
 U minB=UINT64_MAX;for(auto b:B)minB=min(minB,b.x);
 U ma=0,mb=0;for(auto a:A)ma=max(ma,a.s);for(auto b:B)mb=max(mb,b.s);
 assert(~W(0)/ma/mb>max(S,2*C));
 vector<long double> weights(B.size()+1);
 for(size_t i=B.size();i--;)weights[i]=weights[i+1]+1.L/B[i].x;
 size_t j=B.size(),lo[2]={j,j},hi[2]={j,j};
 U pairs[2]={},hits=0,positive=0;long double score[2]={};
 W best=~W(0);U ba=0,bb=0;
 for(auto a:A){
 W s=W(S)*a.s,x=W(2*C)*a.x;
 while(j&&s*B[j-1].s>x*B[j-1].x)--j;
 positive+=B.size()-j;
 // A difference of at least 1/B[j].x in scaled ratio excludes
 // all later rows only when scaled back by their own denominator.
 for(size_t i=j;i<B.size();++i){
 auto b=B[i];W e=s*b.s-x*b.x;
 if(e<best){best=e;ba=a.x;bb=b.x;}
 if(e==E){++hits;cout<<"exact "<<a.x<<" "<<b.x<<endl;}
 // e/b.x is nondecreasing. Use a strict floor comparison to avoid overflow.
 W bound=max(best,W(E));
 if(e/b.x>bound/minB)break;
 }
 for(int t=0;t<2;++t){
 U L=t?1000000:100000;
 while(lo[t]){auto b=B[lo[t]-1];W z=x*b.x,y=s*b.s;if(y<z&&z-y>z/L)break;--lo[t];}
 while(hi[t]){auto b=B[hi[t]-1];W z=x*b.x,y=s*b.s;if(y<=z||y-z<=z/L)break;--hi[t];}
 pairs[t]+=hi[t]-lo[t];
 score[t]+=(weights[lo[t]]-weights[hi[t]])*L/(2.L*(long double)x);
 }}
 cout<<"core "<<C<<" S "<<S<<" E "<<E<<" lists "<<A.size()<<" "<<B.size()<<" total "<<A.size()*B.size()<<" positive "<<positive<<" hits "<<hits<<" minimumPositive ";print(best);cout<<" at "<<ba<<" "<<bb<<endl;
 for(int t=0;t<2;++t)cout<<"band "<<(t?1000000:100000)<<" pairs "<<pairs[t]<<" unitScore "<<score[t]<<endl;
 if(test){
   W mn=~W(0); U count=0,above=0,direct[2]={};
   for(auto a:A)for(auto b:B){
    W y=W(S)*a.s*b.s,z=W(2*C)*a.x*b.x;
    if(y>z){++above;mn=min(mn,y-z);count+=y-z==E;}
    for(int i=0;i<2;++i)direct[i]+=(y>z?y-z:z-y)<=z/(i?1000000:100000);
   }
   assert(hits==count&&best==mn&&positive==above&&pairs[0]==direct[0]&&pairs[1]==direct[1]);
   if(C==10)assert(hits==1);
 }
}
int main(){
 vector<H> a={{1,1}},b={{3,4},{5,6},{7,8}};run(10,18,4,a,b,true);
 for(U C:{231,74613,27225}){
 U S=C==231?384:C==74613?138240:53599,E=C==27225?2:6;
 int l=C==231?47:C==74613?70:130,r=C==27225?70:l,k=C==231?6:C==74613?5:4;
 vector<U>P,Q;
 for(U p=C==231?13:C==74613?23:13;P.size()+Q.size()<size_t(l+r);p+=2){
 bool ok=true;for(U d=3;d*d<=p;d+=2)if(p%d==0)ok=false;
 if(!ok||gcd(p+1,C/(E==6?3:1))!=1||gcd(p,S)!=1)continue;
 if(P.size()*r<=Q.size()*l)P.push_back(p);else Q.push_back(p);
 }
 cout<<"max primes "<<P.back()<<" "<<Q.back()<<endl;
 vector<H>A,B;gen(A,P,0,k,{1,1});gen(B,Q,0,C==27225?5:k,{1,1});
 vector<H> X,Y;
 for(size_t i=0;i<A.size();i+=10007)X.push_back(A[i]);
 for(size_t i=0;i<B.size();i+=10007)Y.push_back(B[i]);
 run(C,S,E,X,Y,true);
 run(C,S,E,A,B);
 }}
