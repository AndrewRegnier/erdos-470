// All odd V<=10^12 with 3*5^2 | V and D(V)=2. Odd squares D=3 also.
#include <cstdio>
#include <vector>
#include <cassert>
#include <cstdlib>
#include <algorithm>
using namespace std;
using U=unsigned long long;
constexpr U L=1000000000000ULL;
constexpr int H=1<<15;
int main(){
 vector<int> ps;
 for(int p=3;p<=1000000;p+=2){
    bool ok=true;
    for(int t:ps){if(t*t>p)break;if(p%t==0){ok=false;break;}}
    if(ok)ps.push_back(p);
 }
 U count=0,hits=0;
 for(U u=1;u<=1000000;u+=2){
   U s=1,w=u;
   for(U p:ps){
    if(p*p>w)break;
    U z=1;while(w%p==0){z=(z*p+1)*p+1;w/=p;}s*=z;
   }
   if(w>1)s*=w*w+w+1;
   if(s+3==2*u*u){printf("D3 %llu\n",u*u);++hits;}
 }
 const U M=L/75;
 #pragma omp parallel for schedule(dynamic,16) reduction(+:count,hits)
 for(U lo=1;lo<=M;lo+=2*H){
   U w[H],s[H];U n=min(U(H),(M-lo+2)/2);
   for(U j=0;j<n;j++){w[j]=75*(lo+2*j);s[j]=1;}
   for(U p:ps){
     if(p>5&&p*p>lo+2*n)break;
     U start=0;
     if(p>5){U x=(lo+p-1)/p*p;if(x%2==0)x+=p;start=(x-lo)/2;}
     for(U j=start;j<n;j+=p>5?p:1){
        if(!s[j])continue;
        U z=1;
        do{z=z*p+1;w[j]/=p;}while(w[j]%p==0);
        if(z%3==0||z%5==0)s[j]=0;
        else s[j]*=z;
     }
   }
   for(U j=0;j<n;j++)if(s[j]){
      ++count;U v=75*(lo+2*j);
      if(w[j]>1)s[j]*=w[j]+1;
      if(s[j]+2==2*v){printf("D2 %llu\n",v);++hits;}
   }
 }
 printf("complete limit %llu survived %llu hits %llu\n",L,count,hits);
}
