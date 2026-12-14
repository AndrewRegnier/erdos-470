#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <omp.h>
using namespace std;
using U=unsigned long long;
using Z=__uint128_t;
static vector<int> primes;
static vector<bool> prime;
static int K,H;
struct State{
 U nodes=0,tests=0,eligible=0,checked=0;
 U bins[9]={};
 vector<int> path;
 void leaf(Z n,Z d,int last){
   ++tests;
   Z q=2*n/d;
   if(q<=last||q>K||2*n==q*d||!prime[(int)q])return;
   int p=q;
   Z r=d;
   for(U a=p;a<=K;a*=p){
    if(q*r<=2*n-d)break;
    r=q*r-(2*n-d);
    ++eligible;
    if(r>=n*a/8000+1)continue;
    path.push_back(p);vector<pair<int,int>> ds={{1,0}};
    // Each path entry except the last is an exact prime power.
    for(int i=0;i<(int)path.size();++i){
      int b=path[i],base=b;
      if(i+1==(int)path.size()){b=a;base=p;}
      else for(int t:primes){if(1LL*t*t>b)break;if(b%t==0){base=t;break;}}
      int sz=ds.size();
      for(U z=base;z<=b;z*=base)for(int j=0;j<sz;j++)
       if(z*ds[j].first<=K)ds.emplace_back(z*ds[j].first,ds[j].second+1);
    }
    sort(ds.begin(),ds.end());Z m=n*a,rem=2*m;
    for(auto [k,h]:ds){
     rem-=m/k;
     if(k<=8000||k<a)continue;
     ++bins[h];++checked;
     if(rem<m/k){
      #pragma omp critical
      {printf("HIT k %d powers",k);for(int i=0;i+1<(int)path.size();++i)printf(" %d",path[i]);printf(" %llu\n",a);fflush(stdout);}
     }
    }
    path.pop_back();
   }
 }
 void visit(Z n,Z d,int idx){
  nodes++;
  leaf(n,d,primes[idx-1]);
  if(path.size()+1>=H)return;
  int r=H-path.size();
  for(int i=idx;i<(int)primes.size();i++){
   U p=primes[i];
   if(p>2*r*n/d+1)break;
   Z t=d;
   for(U a=p;a<=K;a*=p){
    if(t*p<=2*n-d)break;
    t=t*p-(2*n-d);
    path.push_back(a);visit(n*a,t,i+1);path.pop_back();
   }
  }
 }
};
int main(int argc,char**argv){
 assert(argc==3);K=atoi(argv[1]);H=atoi(argv[2]);assert(8000<K&&K<=100000&&H>=2&&H<=7);
 prime.assign(K+1,true);
 for(int i=2;i<=K;++i)if(prime[i]){
   if(i>2)primes.push_back(i);
   for(int j=2*i;j<=K;j+=i)prime[j]=false;
 }
 vector<State> S(omp_get_max_threads());
 #pragma omp parallel for schedule(dynamic,1)
 for(int i=0;i<(int)primes.size();i++){
  auto &s=S[omp_get_thread_num()];U p=primes[i];if(p>2*H+1)continue;
  for(U a=p;a<=K;a*=p){
   s.path={(int)a};
   s.visit(a,2*a-(a*p-1)/(p-1),i+1);
  }
 }
 State b;
 for(auto &s:S){b.nodes+=s.nodes;b.tests+=s.tests;b.eligible+=s.eligible;b.checked+=s.checked;for(int j=0;j<=H;j++)b.bins[j]+=s.bins[j];}
 printf("K %d H %d nodes %llu tests %llu eligible %llu checked %llu bins",K,H,b.nodes,b.tests,b.eligible,b.checked);for(int j=0;j<=H;j++)printf(" %llu",b.bins[j]);puts("");
}
