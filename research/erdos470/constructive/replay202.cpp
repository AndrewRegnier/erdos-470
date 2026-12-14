// Alternative enumeration by the full exceptional power and a coprime square.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <vector>
using namespace std;
using I=uint64_t;
using Z=__uint128_t;
const I cap=10000000000000000ULL,N=100000000;
bool isprime(I p){
 if(p<2)return false;
 for(I i=2;i<=p/i;++i)if(p%i==0)return false;
 return true;
}
struct Power {I value,base,sum;};
int main(){
 vector<I> primes;
 vector<Power> powers;
 for(I i=3;i<=10000;i+=2)if(isprime(i)){
   primes.push_back(i);
   if(i%4!=1)continue;
   Z power=i;
   for(;power<=cap;power*=i*i*i*i)if(power>i)
     powers.push_back({I(power),i,I((power*i-1)/(i-1))});
 }
 sort(powers.begin(),powers.end(),[](Power a,Power b){return a.value<b.value;});
 I total=0,trials=0;
 constexpr I B=65536;
 vector<I> residues(B),sums(B);
 for(I lo=1;lo<=N;lo+=2*B){
   I size=min(B,(N-lo+2)/2);
   for(I j=0;j<size;j++){residues[j]=lo+2*j;sums[j]=1;}
   for(I p:primes){
     I start=(lo+p-1)/p*p;
     if(start%2==0)start+=p;
     for(I j=(start-lo)/2;j<size;j+=p){
       I u=1;
       do{residues[j]/=p;u*=p;}while(residues[j]%p==0);
       sums[j]*=I((Z(u)*u*p-1)/(p-1));
     }
   }
   for(I j=0;j<size;j++){
     I w=lo+2*j, v=w*w, t=residues[j];
     I s=sums[j]*(t==1?1:t*t+t+1);
     if(s+5==2*v){printf("D5 %lu\n",v);++total;}
     if(2*v<=s)continue;
     I p=(s+4)/(2*v-s);
     if(p<=cap/v && p%4==1 && gcd(p,w)==1 && (p+1)*Z(s)+4==2*Z(p)*v && isprime(p)){
       printf("D4 %lu\n",p*v);++total;
     }
     for(auto a:powers){
       if(a.value>cap/v)break;
       if(w%a.base==0)continue;
       ++trials;
       if(Z(s)*a.sum+4==2*Z(v)*a.value){printf("D4 %lu\n",v*a.value);++total;}
     }
   }
 }
 printf("complete %lu hits %lu higher powers %zu coprime tests %lu\n",cap,total,powers.size(),trials);
}
