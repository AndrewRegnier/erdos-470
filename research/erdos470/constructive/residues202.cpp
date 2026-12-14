#include <cstdio>
#include <cstdint>
#include <vector>
#include <numeric>
using namespace std;
using I=int64_t;
constexpr int P=50000;
int main(){
 vector<bool> pr(40*P,true);pr[0]=pr[1]=false;
 vector<int> primes;
 for(int i=2;i<40*P;++i)if(pr[i]){
  primes.push_back(i);
  if(i<=2000)for(int j=i*i;j<40*P;j+=i)pr[j]=false;
 }
 I totals[3]={};
 #pragma omp parallel for schedule(dynamic,1) reduction(+:totals[:3])
 for(int j=0;j<5133;++j){
  I p=primes[j];
  if(p<7)continue;
  if(p>P)continue;
  for(int h=j+1;h<(int)primes.size();h++){
   I q=primes[h];
   if(q<=p)continue;
   if(q>3*p)break;
   if((p%3!=1||q%3!=1)&&((p+1)%5==0||(q+1)%5==0))continue;
   for(int l=h+1;l<(int)primes.size();l++){
    I r=primes[l];
    if(r<=q)continue;
    if(r>p*p)break;
    I k=p*q*r,S=(p+1)*(q+1)*(r+1);
    if(2*k-1>=(p-2)*(S-k))break;
    if((2*k-1)%(S-k))continue;
    I V=(2*k-1)/(S-k)+2;
    if(V%2==0||V>=p||3*V<=2*p)continue;
    ++totals[0];
    if(V%4!=1||k%4!=1|| (V%3!=0&&V%5!=0))continue;
    ++totals[1];
    if(gcd(V,S)!=1||gcd(k,S)!=1||gcd(k,V-2)!=1)continue;
    ++totals[2];
    printf("V %ld p %ld q %ld r %ld\n",V,p,q,r);
   }
  }
 }
 printf("counts %ld %ld %ld\n",totals[0],totals[1],totals[2]);
}
