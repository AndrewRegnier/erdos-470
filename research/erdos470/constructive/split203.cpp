#include <cstdio>
#include <cassert>
#include <vector>
#include <algorithm>
#include <cstdlib>
#include <omp.h>
using namespace std;
using U=unsigned long long;using Z=__uint128_t;
constexpr U S=1ULL<<60;
int K;
vector<int> ps,weight;
vector<U> down;
struct Factor{int p,h;};
struct Box{int a,b;};
struct Job{vector<Factor> path; int start;U high;vector<int>d;Box z;int level;};
vector<Job> jobs;bool prepare=true;
struct Worker{
 U nodes=0,flags=0,rejected=0;
 vector<Factor>path;
 bool restrictz(int p,int h,const vector<int>&d,Box&z){
   U n=0,m=1;int lo=K+1,hi=0;
   for(int u:d){
    if(u>z.b/h)break;
    if(u%p==0)continue;
    int x=u*h;
    if(!n&&x>1)hi=max(hi,x-1);
    n=(n*u+m)%p;
    if((n+m)%p==0){lo=min(lo,x);hi=max(hi,x);}
    if(!n)lo=min(lo,x);
    m=(m*u)%p;
   }
   if(!n)hi=z.b;
   z.a=max(z.a,lo);z.b=min(z.b,hi);
   return z.a<=z.b;
 }
 void visit(int start,U high,const vector<int>&d,Box z,int level){
   if(prepare&&path.size()==3){
     jobs.push_back({path,start,high,d,z,level});return;
   }
   ++nodes;
   U sum=0;int count=0;
   for(int u:d){
    if(u>z.b)break;
    sum+=down[u];++count;
    if(u>=z.a&&(count&1)&&sum+down[u]<=2*S&&2*S-sum-down[u]<=unsigned(count+1)){
      ++flags;
      #pragma omp critical
      {printf("FLAG %d",u);for(auto f:path)printf(" %d",f.h);puts("");fflush(stdout);}
    }
   }
   U low=high-4*path.size();
   int end=count;U mass=sum;
   for(int j=start;j<(int)ps.size();++j){
    int p=ps[j];if(p>z.b/3)break;
    while(d[end-1]>z.b/p)mass-=down[d[--end]];
    U a=sum+count+down[max(z.a,3*p)]+1;
    if(a<2*S&&Z(2*S-a)*low>Z(2*S-low)*(mass+end))break;
    U local=1;
    for(U h=p;h<=unsigned(z.b/3);h*=p){
     local+=h;
     U nh=(Z(high)*local+h-1)/h;
     if(nh>=2*S+4*(path.size()+1))break;
     Box b={max(z.a,3*int(h)),z.b};bool ok=true;
     // Freeze the earlier powers at their first known complete multiplier list.
     for(auto f:path){
      if(f.h<=level&&f.h>K/p&&!restrictz(f.p,f.h,d,b)){ok=false;break;}
     }
     if(!ok){++rejected;break;}
     if(h>unsigned(K/p)&&!restrictz(p,h,d,b)){++rejected;continue;}
     vector<int> nd;nd.reserve(2*count);
     for(U w=1;w<=h;w*=p){
      int old=nd.size();
      for(int u:d){if(u>b.b/w)break;nd.push_back(w*u);}
      if(old)inplace_merge(nd.begin(),nd.begin()+old,nd.end());
     }
     path.push_back({p,int(h)});
     visit(j+1,nh,nd,b,K/p);path.pop_back();
    }
   }
 }
};
int main(int argc,char**argv){
 assert(argc==2);K=atoi(argv[1]);assert(K>=100&&K<=200000);
 down.resize(K+1);
 for(int u=1;u<=K;u++)down[u]=S/u;
 for(int p=3;p<=K/3;p+=2){
    bool good=true;for(int t:ps){if(t*t>p)break;if(p%t==0){good=false;break;}}
    if(good)ps.push_back(p);
 }
 Worker t;
 t.visit(0,S,{1},{1,K},K);
 prepare=false;
 vector<Worker>w(omp_get_max_threads());
 #pragma omp parallel for schedule(dynamic,1)
 for(int i=0;i<(int)jobs.size();i++){
    auto&J=jobs[i];auto&W=w[omp_get_thread_num()];
    W.path=J.path;
    W.visit(J.start,J.high,J.d,J.z,J.level);
 }
 for(auto&W:w){t.flags+=W.flags;t.nodes+=W.nodes;t.rejected+=W.rejected;}
 printf("K %d jobs %zu visits %llu rejected %llu flags %llu\n",K,jobs.size(),t.nodes,t.rejected,t.flags);
}
