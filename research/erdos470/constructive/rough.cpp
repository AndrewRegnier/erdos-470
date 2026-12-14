// clang++ -O3 -std=c++17 rough.cpp -o /tmp/rough470
#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
using namespace std;
using U=__uint128_t;
using L=uint64_t;
constexpr U floorT=U(1000000000000000000ULL)*1000;
constexpr U limit=U(1)<<86;
constexpr int cap=2000000;
vector<int>P;
string dec(U v){string r;do{r+=char('0'+v%10);v/=10;}while(v);reverse(r.begin(),r.end());return r;}
U gcd128(U x,U y){while(y){U z=x%y;x=y;y=z;}return x;}
int twos(U v){assert(v);return L(v)?__builtin_ctzll(L(v)):64+__builtin_ctzll(L(v>>64));}
struct Search{
 int b,rank,bound,maxexp;
 L nodes=0,leaves=0,rows=0,size=0,local=0,locks=0,integers=0,clips=0;
 long double score=0;
 U closest=~U(0);string record;
 void close(U v,U S,int p){
  U d=(b+1)*v-S, A=S-(b+1);
  assert(d&&A);
  U q=A/d;
  if(q<=p)return;
  rows++;
  if(q<=floorT/v)return;
  size++;
  if(gcd128(v,S)>1)return;
  U g=gcd128(d,S);
  if((b+1)%g)return;
  long double corr=1;
  U a=A/g,c=d/g;
  for(int r:{2,3,5,7,11,13,17,19,23,29,31}){
   if(q>31&&(a%r==0)!=(c%r==0))return;
   if(c%r)corr*=((long double)r)/(r-1);
  }
  local++;score+=corr/(c*logl((long double)a/c));
  // v*q+1 must vanish modulo the full 2-part of S. Low bits wrap exactly.
  U mask=(S&(-S))-1;
  if(((v*q+1)&mask)==0){
   locks++;
   if(A%d==0){
    integers++;
    assert(twos(v*q+1)==twos(S)+twos(q+1));
    cout<<"VERIFY "<<b<<" "<<dec(v)<<" "<<dec(q)<<"\n";
   }
  }else assert(A%d!=0);
  U err=A%d;
  if(err<closest){closest=err;record=dec(v)+" "+dec(q)+" "+dec(d);}
 }
 void dfs(U v,U S,int i,int left){
  nodes++;
  U d=(b+1)*v-S;
  assert(d);
  if(left==1){close(v,S,P[i-1]);return;}
  // Saturate smallest available primes. Telescoping gives d*(p-1)<left*S.
  if(left==2)leaves++;
  int ceiling=left==2?cap:bound;
  if(left==2&&U(cap-1)*d<2*S)clips++;
  for(;P[i]<=ceiling;i++){
   int p=P[i];
   if(d*(p-1)>=left*S)break;
   if(left==2&&d*p<=S)continue;
   if(left>2){
    // Conservative floating filter verified by exact integer upper envelope below.
    long double ratio=(long double)S/((b+1)*v);
    for(int j=0;j<left;j++)ratio*=((long double)P[i+j])/(P[i+j]-1);
    if(ratio<.999999999999L){
     U upper=U(1)<<96;
     for(int j=0;j<left;j++)upper=upper*P[i+j]/(P[i+j]-1)+1;
     U den=(b+1)*v;
     // compare via division with 36 fractional bits, rounding down on RHS
     if((upper>>60)<((den<<36)/S))break;
    }
   }
   if(S%p==0)continue;
   U power=1,sum=1;
   for(int e=1;e<=(left==2?1:maxexp);e++){
    power*=p;sum+=power;
    if(left>2&&v*power>limit)break;
    U u=v*power,T=S*sum;
    if(T>=(b+1)*u)break;
    if(left>2&&gcd128(v,sum)!=1)continue;
    dfs(u,T,i+1,left-1);
   }
  }
 }
 void run(){
  dfs(1,b,lower_bound(P.begin(),P.end(),b==2?7:31)-P.begin(),rank);
  cout<<b<<" "<<rank<<" "<<bound<<" "<<maxexp<<" nodes "<<nodes<<" pairbases "<<leaves<<" rows "<<rows<<" size "<<size<<" local "<<local<<" lock "<<locks<<" integral "<<integers<<" clips "<<clips<<" score "<<double(score)<<" residual "<<dec(closest)<<" "<<record<<endl;
 }
};
int main(){
 vector<bool> good(cap+1,true);
 for(int i=2;i<=cap;i++)if(good[i]){
  P.push_back(i);
  for(L j=L(i)*i;j<=cap;j+=i)good[j]=false;
 }
 P.push_back(cap+1);
 int b,r,c,e;
 while(cin>>b>>r>>c>>e){
  assert((b==2||b==4)&&r>=3&&r<=20&&c<=5000&&e<=5);
  Search x{b,r,c,e};x.run();
 }
}
