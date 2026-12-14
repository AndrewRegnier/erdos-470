#include <vector>
#include <algorithm>
#include <cstdio>
#include <cassert>
#include <cmath>
using namespace std;
using L=long long;
int main(){
 const int K=10000000;
 vector<int> sigma(K+1,0),big(K+1);
 for(int i=1;i<=K;i+=2)for(int j=i;j<=K;j+=2*i)sigma[j]+=i;
 for(int t=3;t<=K;t+=2)if(!big[t])for(int j=t;j<=K;j+=2*t)big[j]=t;
 vector<int> ds;
 int best=0,den=1,bn=0,ba=0,md=0;
 L n=0,u=0,x=0,pr=0,prim=0,ea=0,eg=0,small=0,in=0;
 double ar=0,ar2=0;int ca=0,aa=0;
 for(int c=3;c<K;c+=2){
  int S=sigma[c],d=2*c-S;
  if(d<=0||3*d>=S)continue;
  ds.clear();ds.push_back(1);
  for(int t=c;t>1;){
    int p=big[t],l=ds.size(),b=1;
    while(t%p==0){b*=p;t/=p;for(int j=0;j<l;j++)ds.push_back(b*ds[j]);}
  }
  sort(ds.begin(),ds.end());
  int h=0,R=0;
  for(int t:ds)if(t!=c){h=max(h,t-R);R+=t;}
  if(h>d)continue;
  for(int a=3;a*d<S;a+=2){
   if(big[a]!=a||c%a==0)continue;
   int e=S-a*d;
   ++n;
   if(1LL*h*den>1LL*best*d)best=h,den=d,bn=c,ba=a;
   if(1LL*a*h>R)++u;
   if(e<=a)++ea;
   if(e<=h)++eg;
   if(e<=22)++small;
   bool minimal=true;
   for(int t=c;t>1;){
      int p=big[t];while(t%p==0)t/=p;
      if(1LL*sigma[c/p]*(a+1)>=2LL*(c/p)*a)minimal=false;
   }
   if(!minimal)continue;
   ++prim;if(a*h>R)++pr;
   if(e>=R)++in;
   if(1.*a*h/R>ar)ar=1.*a*h/R,ca=c,aa=a;
   if(1.*h/d>ar2)ar2=1.*h/d,md=c;
   if(e<=a&&a*h>R)++x;
  }
 }
 printf("n %lld prim %lld Ah>R %lld primary %lld E<=A %lld E<=h %lld small %lld primE>=R %lld x %lld\n",n,prim,u,pr,ea,eg,small,in,x);
 printf("best h/d %d %d %d/%d prim %.8f %d maxAh/R %.8f %d %d\n",bn,ba,best,den,ar2,md,ar,ca,aa);
}
