// Independent replay. Store sigma, enumerate complementary digits, merge sorted translates.
// GCC, C++17. Arguments are maximum cutoff and rank.
#include <array>
#include <algorithm>
#include <vector>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <omp.h>
using namespace std;
using Z=__uint128_t;
using U=unsigned long long;
int K,H;
vector<int> ps;
vector<bool> isp;
struct Factor{int p,e;};
struct Replay{
 array<Factor,7> a;
 U visits=0,candidates=0;
 U bins[8]={};
 // Merge prime-power translates in increasing denominator order.
 using Digit=pair<int,int>;
 vector<Digit> digits(int h){
   vector<Digit> d={{1,0}},t;
   for(int i=0;i<h;i++){
     auto [p,e]=a[i];
     auto old=d;
     U u=1;
     for(int j=1;j<=e;j++){
       u*=p;t.clear();
       for(auto [x,w]:old){if(x*u>K)break;t.push_back({int(x*u),w+1});}
       auto before=d.size(); d.insert(d.end(),t.begin(),t.end());
       inplace_merge(d.begin(),d.begin()+before,d.end());
     }
   }
   return d;
 }
 void extend(Z m,Z s,int h,int idx){
   visits++;
   Z den=2*m-s;
   // p-1 < s/den < p, so p=ceil(s/den), nonintegral.
   Z q=(s-1)/den+1;
   if(q<=K && q>(unsigned)a[h-1].p && isp[(int)q] && s<q*den){
     int p=q;
     U u=1,w=1;
     for(int e=1;u*p<=(unsigned)K;e++){
       u*=p;w+=u;
       Z N=m*u,S=s*w;
       if(S>=2*N)break;
       candidates++;
       if(2*N-S>N/8000)continue;
       a[h]={p,e};
       Z below=S;
       for(auto [k,j]:digits(h+1)){
         Z v=N/k;
         below-=v;
         if(k>8000 && (U)k>=u){
           bins[j]++;
           if(v>below+2*N-S){printf("HIT %d\n",k);abort();}
         }
       }
     }
   }
   if(h+1==H)return;
   for(int i=idx;i<(int)ps.size();i++){
     U p=ps[i];
     // Saturation plus I(final)>2-1/p gives den*(p-1)<s*(H-h)+m.
     if((p-1)*den>=s*(H-h)+m)break;
     U u=1,w=1;
     for(int e=1;u*p<=(unsigned)K;e++){
       u*=p;w+=u;
       if(s*w>=2*m*u)break;
       a[h]={int(p),e};
       extend(m*u,s*w,h+1,i+1);
     }
   }
 }
};
int main(int argc,char**argv){
 assert(argc==3);K=atoi(argv[1]);H=atoi(argv[2]);assert(K>8000&&K<=100000&&H>=2&&H<=7);
 isp.resize(K+1);
 for(int i=3;i<=K;i+=2){
   bool b=true;for(int p:ps){if(p*p>i)break;if(i%p==0){b=false;break;}}
   if(b){ps.push_back(i);isp[i]=true;}
 }
 vector<pair<int,int>> jobs;
 for(int i=0;ps[i]<=2*H+2;i++){
   U u=1;for(int e=1;u*ps[i]<=(unsigned)K;e++){u*=ps[i];jobs.emplace_back(i,e);}
 }
 vector<Replay> R(jobs.size());
 #pragma omp parallel for schedule(dynamic)
 for(int j=0;j<(int)jobs.size();j++){
   auto [i,e]=jobs[j];U u=1,w=1;for(int z=0;z<e;z++){u*=ps[i];w+=u;}
   R[j].a[0]={ps[i],e};R[j].extend(u,w,1,i+1);
 }
 Replay r;
 for(auto &x:R){r.visits+=x.visits;r.candidates+=x.candidates;for(int i=0;i<=H;i++)r.bins[i]+=x.bins[i];}
 printf("K %d H %d visits %llu eligible %llu bins",K,H,r.visits,r.candidates);
 for(int i=0;i<=H;i++)printf(" %llu",r.bins[i]);
 puts("");
}
