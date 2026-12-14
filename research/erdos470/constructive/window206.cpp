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
 L no=0,np=0,first=0,firstp=0,total=0,hard=0,hardp=0,close=0,closep=0; int topn=0,topg=0,topd=1;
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

     int R=r;auto it=upper_bound(s.begin(),s.end(),Pair(R/2,S));
     int l=prev(it)->first;
     if(prev(it)->second<R-R/2){
        ++no;np+=minimal;l=R;
        if(no<3||(minimal&&np<=3))printf("NO c %d a %d e %d g %d primitive %d\n",c,a,e,g,minimal);
     }
     ++total;
     if(e<l){first++;firstp+=minimal;}
     if(a*g>R-2*l+1){hard++;hardp+=minimal;}
     if(e>=l && a*g>R-2*l+1 && e>R-l && (e-a<l || e-a>R-l)){
        close++;closep+=minimal;
        if(close<4||(minimal&&closep<4))printf("hard c %d a %d e %d g %d l %d R %d primitive %d\n",c,a,e,g,l,R,minimal);
     }
   }
 }
printf("total %lld no %lld prim %lld E<L %lld prim %lld badlift %lld prim %lld close %lld prim %lld\n",total,no,np,first,firstp,hard,hardp,close,closep);
}
