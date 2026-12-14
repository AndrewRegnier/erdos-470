#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <omp.h>
using namespace std;
using U=unsigned long long;
using W=__uint128_t;
constexpr U L=1000000000000000000ULL;
int K; vector<int> P; vector<U> up;
struct Stats {
 U nodes=0, slack=L; int cut=0; vector<int> path,top;
 void visit(int start,U low,const vector<int>& ds){
  ++nodes;
  U total=0;
  for(int x:ds){
   total+=up[x];
   if(x==1)continue;
   if(total+up[x]>=2*L){
    #pragma omp critical
    {printf("CHECK %d",x);for(int z:path)printf(" %d",z);puts("");fflush(stdout);}
   }else if(2*L-total-up[x]<slack){slack=2*L-total-up[x];cut=x;top=path;}
  }
  int j=ds.size();U prefix=total;
  for(int i=start;i<(int)P.size();i++){
   int p=P[i];
   while(ds[j-1]>K/p)prefix-=up[ds[--j]];
   if(total+up[p]<2*L&&W(2*L-total-up[p])*low>W(prefix)*(2*L-low))break;
   add(i,low,ds);
  }
 }
 void add(int i,U low,const vector<int>& ds){
  int p=P[i];U s=1; vector<int> next=ds;
  for(U z=p;z<=(U)K;z*=p){
   s+=z;
   U t=W(low)*s/z;
   if(t>=2*L)break;
   for(int x:ds){if(x*z>(U)K)break;next.push_back(x*z);}
   vector<int> sorted=next;sort(sorted.begin(),sorted.end());
   path.push_back(z);visit(i+1,t,sorted);path.pop_back();
  }
 }
};
int main(int argc,char**argv){
 assert(argc==2);K=atoi(argv[1]);assert(K>3&&K<=1000000);
 for(int i=3;i<=K;i+=2){bool ok=true;for(int d=3;d*d<=i;d+=2)if(i%d==0)ok=false;if(ok)P.push_back(i);}
 up.resize(K+1);for(int i=1;i<=K;i++)up[i]=(L+i-1)/i;
 vector<Stats> S(P.size());
 // split by first two full powers for load balancing
 struct Job{int i;U z,t;vector<int>ds;};vector<Job> jobs;
 for(int i=0;i<(int)P.size();++i){
  U p=P[i],s=1;vector<int>ds={1};
  for(U z=p;z<=(U)K;z*=p){
   s+=z;ds.push_back(z);U t=W(L)*s/z;
   S[i].path={(int)z}; S[i].visit(P.size(),t,ds);
   U total=0;for(int d:ds)total+=up[d];
   for(int j=i+1;j<(int)P.size();j++){
    U prefix=0;for(int x:ds)if(x<=K/P[j])prefix+=up[x];
    if(W(2*L-total-up[P[j]])*t>W(prefix)*(2*L-t))break;
    jobs.push_back({j,z,t,ds});
   }
  }
 }
 vector<Stats> extra(omp_get_max_threads());
 #pragma omp parallel for schedule(dynamic,1)
 for(int i=0;i<(int)jobs.size();i++){
  auto &s=extra[omp_get_thread_num()];auto &j=jobs[i];s.path={(int)j.z};s.add(j.i,j.t,j.ds);
 }
 S.insert(S.end(),extra.begin(),extra.end());U count=1;Stats b;
 for(auto &s:S){count+=s.nodes;if(s.slack<b.slack)b=s;}
 printf("K %d nodes %llu gap_units %llu k %d powers",K,count,b.slack,b.cut);
 for(int p:b.top)printf(" %d",p);puts("");return 0;
}
