#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using L=long long;
using Pair=pair<int,int>;
int main(int argc,char**argv){
 assert(argc==2);
 int K=atoi(argv[1]);assert(K>10&&K<=50000000);
 vector<int> spf(K+1);for(int i=3;i<=K;i+=2)if(!spf[i]){
   spf[i]=i;
   if(i<=K/i)for(int j=i*i;j<=K;j+=2*i)if(!spf[j])spf[j]=i;
 }
 L count=0,miss=0,prim=0,pmiss=0,large=0,plarge=0,full=0,pfull=0,hits=0,half=0,cap=0;
 int topn=0,topg=0,topd=1;
 vector<int> ds;vector<Pair> s,t;
 for(int c=3;c<=K;c+=2){
   int w=c,S=1,P=0,Q=0;ds.clear();ds.push_back(1);
   while(w>1){
     int p=spf[w],b=1,sum=1,m=ds.size();
     do{w/=p;b*=p;sum+=b;for(int j=0;j<m;++j)ds.push_back(b*ds[j]);}while(w%p==0);
     S*=sum;P=p;Q=max(Q,b);
   }
   int d=2*c-S;if(d<=0)continue;
   sort(ds.begin(),ds.end());int g=0,r=0;
   for(int x:ds)if(x<c){g=max(g,x-r);r+=x;}
   if(2*g>d){if(++half<10)printf("HALF %d %d %d\n",c,g,d);}
   if(1LL*g*topd>1LL*d*topg&&c!=3){topg=g;topd=d;topn=c;}
   if(g>d||3*d>=S)continue;
   bool build=true;
   for(int a=3;a<=K&&a<=((S-1)/d);a+=2){
     if(spf[a]!=a||c%a==0)continue;
     ++count;
     if(build){
       s={{0,0}};
       for(int x:ds)if(x<c){
         t.clear();size_t i=0,j=0;
         while(i<s.size()||j<s.size()){
           Pair f;
           if(j==s.size()||(i<s.size()&&s[i].first<=s[j].first+x))f=s[i++];
           else{f=s[j++];f.first+=x;f.second+=x;}
           if(t.empty()||t.back().second+1<f.first)t.push_back(f);
           else t.back().second=max(t.back().second,f.second);
         }s.swap(t);
       }build=false;assert(s.back().second==r);
     }
     int e=S-a*d;
     bool minimal=true;
     for(int u=c;u>1;){
       int p=spf[u],B=1,J=1;
       do{u/=p;B*=p;J+=B;}while(u%p==0);
       if(1LL*e>=1LL*S/J*(a+1))minimal=false;
     }
     prim+=minimal;
     auto contains=[&](int v){auto i=upper_bound(s.begin(),s.end(),Pair(v,S));return i!=s.begin()&&prev(i)->second>=v;};
     if(contains(e)||contains(e-c))continue;
     ++miss;pmiss+=minimal;large+=a>P;plarge+=minimal&&a>P;full+=a>Q;pfull+=minimal&&a>Q;
     if((a>P&&large<=2)||(a>Q&&full<=2)||(minimal&&pmiss<=2)||(minimal&&a>P&&plarge<=2))
        printf("MISS %d %d E %d D %d G %d P %d Q %d primitive %d\n",c,a,e,d,g,P,Q,minimal);
     bool ok=false;
     for(auto [u,v]:s){
       if(u>e)break;
       int lo=max(0,(e-v+a-1)/a),hi=(e-u)/a;
       auto i=upper_bound(s.begin(),s.end(),Pair(hi,S));
       if(i!=s.begin()&&min(hi,prev(i)->second)>=max(lo,prev(i)->first)){ok=true;break;}
     }
     if(!ok){
       ++cap;
       for(auto [u,v]:s){
         if(u+c>e)break;
         int lo=max(0,(e-c-v+a-1)/a),hi=(e-c-u)/a;
         auto i=upper_bound(s.begin(),s.end(),Pair(hi,S));
         if(i!=s.begin()&&min(hi,prev(i)->second)>=max(lo,prev(i)->first)){ok=true;break;}
       }
       if(!ok){printf("WEIRD %d %d\n",c,a);++hits;}
     }
   }
 }
 printf("through %d trials %lld misses %lld prim %lld pmiss %lld large %lld plarge %lld full %lld pfull %lld needtop %lld hits %lld half %lld best %d %d/%d\n",K,count,miss,prim,pmiss,large,plarge,full,pfull,cap,hits,half,topn,topg,topd);
}
