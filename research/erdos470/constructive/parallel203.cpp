#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <omp.h>
using namespace std;
using L=unsigned long long;using W=__uint128_t;
constexpr L unit=1000000000000000000ULL;
int K;vector<int> primes,omega;vector<L> hi;
int modpow(int a,int e,int p){
 L b=a,r=1;for(;e;e>>=1,b=b*b%p)if(e&1)r=r*b%p;
 return r;
}
struct Job{int start,bound;L low;vector<int>d,path;};vector<Job>tasks;bool prepare=true;
struct State{
 L visits=0,locked=0,flags=0;vector<int> path;
 // First odd possible z for which a prime power h=p^a can cancel,
 // if every d<=K/h is known by the time p is selected.
 int first(int p,int h,const vector<int>&ds){
   if(K/h>=p)return h;
   int s=0;
   for(int d:ds){
     if(d>K/h)break;
     static thread_local vector<vector<int>> invs(K+1);
     auto& cache=invs[p];
     if(cache.empty())cache.assign(min(p-1,K/p)+1,0);
     if(!cache[d])cache[d]=modpow(d,p-2,p);
     int inv=cache[d];
     s=(s+inv)%p;
     if(!s||(s+inv)%p==0)return h*d;
   }
   return K+1;
 }
 void dfs(int j,int bound,L low,const vector<int>&ds){
  if(prepare&&path.size()==3){tasks.push_back({j,bound,low,ds,path});return;}
  ++visits;
  L sum=0;
  for(int d:ds){
   sum+=hi[d];
   if(d>=bound&&omega[d]>=3&&sum+hi[d]>=2*unit&&sum+hi[d]-2*unit<=ds.size()+1){
     ++flags;
     #pragma omp critical
     {printf("FLAG %d",d);for(int a:path)printf(" %d",a);puts("");fflush(stdout);}
   }
  }
  L prefix=sum;int n=ds.size();
  for(int i=j;i<(int)primes.size();++i){
   int p=primes[i];
   if(3*p>K)break;
   while(ds[n-1]>K/p)prefix-=hi[ds[--n]];
   // all future full powers must be <=z and z>=3p by cancellation
   int b=max(bound,3*p);
   if(sum+hi[b]<2*unit&&W(2*unit-sum-hi[b])*low>W(prefix)*(2*unit-low))break;
   L s=1;vector<int>next=ds;
   for(L h=p;h<=(L)K;h*=p){
    s+=h;
    L t=W(low)*s/h;
    if(t>=2*unit)break;
    int m=first(p,h,ds);
    if(m>K){++locked;break;}
    for(int d:ds){if(d*h>(L)K)break;next.push_back(d*h);}
    sort(next.begin(),next.end());
    path.push_back(h);dfs(i+1,max(m,b),t,next);path.pop_back();
   }
  }
 }
};
int main(int argc,char**argv){
 assert(argc==2);K=atoi(argv[1]);assert(K>=100&&K<=1000000);
 omega.resize(K+1);hi.resize(K+1);
 for(int i=1;i<=K;++i){
   hi[i]=(unit+i-1)/i;
   if(i>1&&!omega[i]){
    if(i>2)primes.push_back(i);
    for(int j=i;j<=K;j+=i)++omega[j];
   }
 }
 struct Job{int i,h;L t;vector<int>d;};vector<Job>jobs;
 for(int i=0;i<(int)primes.size();++i){
  L p=primes[i],s=1;vector<int>d={1};
  for(L h=p;h<=(L)K;h*=p){
   d.push_back(h);s+=h;
   if(3*h<=(L)K)jobs.push_back({i+1,(int)h,L(W(unit)*s/h),d});
  }
 }
 State root;
 for(auto&j:jobs){root.path={j.h};root.dfs(j.i,3*j.h,j.t,j.d);}
 prepare=false;
 vector<State>S(omp_get_max_threads());
 #pragma omp parallel for schedule(dynamic,1)
 for(int i=0;i<(int)tasks.size();i++){
   auto&j=tasks[i];auto&s=S[omp_get_thread_num()];
   s.path=j.path;s.dfs(j.start,j.bound,j.low,j.d);
 }
 S.push_back(root);
 L vis=0,kill=0,flags=0;
 for(auto&s:S){vis+=s.visits;kill+=s.locked;flags+=s.flags;}
 printf("K %d nodes %llu modular-reject %llu flags %llu\n",K,vis,kill,flags);
}
