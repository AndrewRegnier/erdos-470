#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cassert>
#include <numeric>
#include <cmath>
using namespace std;
using U=unsigned long long;
using Z=__uint128_t;
bool prime(U x){
 if(x<2)return false;
 for(U d=2;d<=x/d;d+=(d==2?1:2))if(x%d==0)return false;
 return true;
}
int main(int argc,char**argv){
 assert(argc==2);int N=atoi(argv[1]);assert(N>=10&&N<=100000000);
 U cap=U(N)*N;
 vector<int> spf(N/2+1);
 for(int p=3;p<=N/p;p+=2)if(!spf[p/2])
  for(int j=p*p;j<=N;j+=2*p)if(!spf[j/2])spf[j/2]=p;
 U count=0,split=0;
 for(int u=1;u<=N;u+=2){
  int w=u,a[16],h=0;U f[16];Z S=1;
  while(w>1){
   int p=spf[w/2];if(!p)p=w;
   U g=1;int e=0;
   do{w/=p;g=(g*p+1)*p+1;++e;}while(w%p==0);
   S*=g;
   if(p%4==1&&e%2==0){a[h]=p;f[h++]=g;}
  }
  U v=U(u)*u;
  if(S>=2*v)continue;
  U d=2*v-S;
  if(d==5){printf("D5 %llu root %d\n",v,u);++count;}
  if(5*v>cap)continue;
  if((S+4)%d==0){
   U t=(S+4)/d;
   if(t%4==1&&t<=cap/v&&gcd(t,U(u))==1&&prime(t)){
    printf("D4 %llu root %d prime %llu\n",v*t,u,t);++count;
   }
  }
  for(int i=0;i<h;++i){
   ++split;
   if(U(a[i])<=cap/v&&Z(a[i])*d==S/f[i]+4){
    printf("D4 %llu root %d repeated %d\n",v*a[i],u,a[i]);++count;
   }
  }
 }
 printf("complete cap %llu hits %llu repeated tests %llu\n",cap,count,split);
}
