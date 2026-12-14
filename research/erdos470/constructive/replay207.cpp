// Serial verification, independent SPF ratio, no caller-supplied bounds.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
using namespace std;
using I=long long;
int main(){
 const int N=100000000;
 vector<unsigned short> f(N/2);
 for(int i=3;i<=N/i;i+=2)if(!f[i/2])
   for(int j=i*i;j<N;j+=2*i)if(!f[j/2])f[j/2]=i;
 I total=0,off=0,rows=0,pairs=0,half=0,below=0,wide=0;
 vector<int> ds;
 for(int c=3;c<N;c+=2){
   int n=c; I S=1;
   while(n>1){
     int p=f[n/2]?f[n/2]:n;
     I u=1;
     do{u=u*p+1;n/=p;}while(n%p==0);
     S*=u;
   }
   I d=2LL*c-S;
   if(d<1||3*d>=S)continue;
   int a=(S-1)/d;
   if(a*(d+1)<=S)continue;
   ++rows;
   ds.clear();
   for(int i=1;i<=c/i;i+=2)if(c%i==0){
     ds.push_back(i);if(i*i!=c)ds.push_back(c/i);
   }
   sort(ds.begin(),ds.end());
   I T=S,h=0;
   for(auto j=ds.rbegin();j!=ds.rend();++j){
     T-=*j;
     if(*j!=c)h=max(h,*j-T);
   }
   assert(!T);
   half+=2*h>d;
   if(h>d)continue;
   int found=0;
   for(a-=(a%2==0);a>=3 && (d+1)*a>S;a-=2){
     if(f[a/2]||!(c%a))continue;
     ++total;off+=a*d+d<=S;
     int e=S-a*d;
     assert(0<e&&e<a);
     if(++found==2)++pairs;
     if(e<23)++below;
     if(a>1000000)++wide;
     // Construct reachable sums as sorted disjoint closed intervals.
     vector<pair<int,int>> t={{0,0}},v;
     for(int w:ds){
       if(w>e)break;
       v=t;
       for(auto [l,r]:t)if(l+w<=e)v.push_back({l+w,min(e,r+w)});
       sort(v.begin(),v.end());t.clear();
       for(auto [l,r]:v){
         if(t.empty()||l>t.back().second+1)t.push_back({l,r});
         else t.back().second=max(t.back().second,r);
       }
       if(t.back().second==e)break;
     }
     assert(t.back().second==e);
   }
 }
 printf("interval %lld trials %lld off %lld multi %lld half %lld below23 %lld above1M %lld all covered\n",rows,total,off,pairs,half,below,wide);
}
