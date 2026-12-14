// c++ -O3 -std=c++17 close.cpp -o /tmp/odd470close
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using U=__uint128_t;
using L=uint64_t;
const U floorN=U(1000000000000000000ULL)*1000;
const int cap=2000000;
vector<int> ps;
string dec(U n){string s;do{s+=char('0'+n%10);n/=10;}while(n);reverse(s.begin(),s.end());return s;}
U gcd128(U a,U b){while(b){U c=a%b;a=b;b=c;}return a;}
L power(L a,L k,L r){L v=1;while(k){if(k&1)v=U(v)*a%r;a=U(a)*a%r;k>>=1;}return v;}
bool prime(L n){
 if(n<2)return false;
 if(n<=cap)return binary_search(ps.begin(),ps.end(),int(n));
 int h=__builtin_ctzll(n-1);
 for(L a:{2,325,9375,28178,450775,9780504,1795265022}){
  if(a%n==0)continue;
  L b=power(a,(n-1)>>h,n);
  if(b==1||b==n-1)continue;
  int j=1;for(;j<h;j++){b=U(b)*b%n;if(b==n-1)break;}
  if(j==h)return false;
 }
 return true;
}
struct Stats{
 L tries=0,small=0,gcdok=0,wheel=0,integer=0,hits=0,clips=0,above=0;
 long double raw=0,est=0;
 U best=~U(0);long double frac=1;
 string rec,rel;
 void report(string tag){
  cout<<tag<<" rows "<<tries<<" below "<<small<<" gcd "<<gcdok<<" wheel "<<wheel<<" exact "<<integer<<" hits "<<hits<<" clips "<<clips<<" largeQ "<<above<<" raw "<<double(raw)<<" expected "<<double(est)<<"\n";
  if(!rec.empty())cout<<"abs "<<dec(best)<<" "<<rec<<"\n";
  if(!rel.empty())cout<<"frac "<<double(frac)<<" "<<rel<<"\n";
 }
};
struct Search{
 string name;
 vector<int> F;
 vector<int> E;
 Stats one,two;
 L bases=0;
 int lastcap;
 string row(U m,U s,L q,int e){
  string r="m="+dec(m)+" S="+dec(s)+" q="+to_string(q)+" E="+to_string(e)+" tail=";
  for(int p:F)r+=to_string(p)+",";
  return r;
 }
 void finish(U m,U s,int p,int e,Stats& st){
  U d=2*m-s;
  assert(d&&s>e);
  U A=s-e;
  if(A/d<=U(p))return;
  st.tries++;
  if(A/d<=floorN/m){st.small++;return;}
  assert(A/d>31); // wheel assumes q exceeds every wheel prime
  if(A/d>UINT64_MAX-2){st.above++;return;}
  U g=gcd128(s,d);
  if(e%g)return;
  st.gcdok++;
  U a=A/g,b=d/g;
  long double prob=1.0L/(b*logl((long double)a/b));
  st.raw+=prob;
  long double mult=1;
  bool pass=true;
  for(int r:{2,3,5,7,11,13,17,19,23,29,31}){
   if((a%r==0)!=(b%r==0)){pass=false;break;}
   if(b%r)mult*=((long double)r)/(r-1);
  }
  if(pass){st.wheel++;st.est+=prob*mult;}
  L q=a/b;
  if(a%b==0){
   st.integer++;
   if(prime(q)){
    assert(pass);
    st.hits++;cout<<"HIT "<<name<<" "<<row(m,s,q,e)<<endl;
   }
  }
  // Check the two bracketing odd integers, retaining positive excess only.
  for(L z:{q-(q%2==0),q+1+(q%2)}){
   if(z<=U(p)||z<=floorN/m||U(z)*d>=s)continue;
   U rem=s-U(z)*d;
   U dist=rem>U(e)?rem-e:e-rem;
   long double ratio=(long double)dist/d;
   if((dist<st.best||ratio<st.frac)&&prime(z)){
    string line=row(m,s,z,e)+" actual="+dec(rem);
    if(dist<st.best){st.best=dist;st.rec=line;}
    if(ratio<st.frac){st.frac=ratio;st.rel=line;}
   }
  }
 }
 void leaf(U m,U s,int last){
  U d=2*m-s;
  if(2*s/d+1<=U(last))return;
  bases++;
  for(int e:E)finish(m,s,last,e,one);
  U low=max<U>(last,s/d),high=2*s/d+1;
  if(high>cap)two.clips++;
  if(low>=cap)return;
  auto it=upper_bound(ps.begin(),ps.end(),int(low));
  for(;it!=ps.end()&&U(*it)<=high;++it){
   int p=*it;
   U v=s*(p+1),u=m*p;
   if(v/(2*u-v)<=U(p))break;
   F.push_back(p);
   for(int e:E)finish(u,v,p,e,two);
   F.pop_back();
  }
 }
 void dfs(U m,U s,int last,int count){
  if(count==0){leaf(m,s,last);return;}
  U d=2*m-s;
  U lo=max<U>(last,s/d),hi=(count+2)*2*m/d;
  if(lo>=U(lastcap))return;
  for(auto i=upper_bound(ps.begin(),ps.end(),int(lo));i!=ps.end()&&*i<=lastcap&&U(*i)<=hi;i++){
   int p=*i;
   U u=m*p,v=s*(p+1),g=gcd128(u,v);
   if(none_of(E.begin(),E.end(),[&](int e){return e%g==0;}))continue;
   F.push_back(p);dfs(u,v,p,count-1);F.pop_back();
  }
 }
 void run(string tag,U m,U s,int last,int count,int bound,vector<int> holes){
  name=tag;E=holes;lastcap=bound;
  assert(m<=(U(1)<<60)&&s<2*m&&count<=3&&bound<=5000);
  assert(!holes.empty()&&*max_element(holes.begin(),holes.end())<=last);
  assert(count>=0&&bound>0&&last>=2&&s>U(holes.back()));
  U maxBase=m;
  for(int i=0;i<count;i++)maxBase*=bound;
  assert(maxBase<~U(0)/(16*(cap+1)));
  dfs(m,s,last,count);
  cout<<tag<<" bases "<<bases<<"\n";
  one.report(tag+" single");two.report(tag+" pair");cout<<flush;
 }
};
int main(){
 vector<bool> ok(cap+1,true);
 for(int i=2;i<=cap;i++)if(ok[i]){
  ps.push_back(i);for(L j=L(i)*i;j<=cap;j+=i)ok[j]=false;
 }
 assert(ps.size()==148933);
 string tag;L m,s;int last,count,bound,e;
 while(cin>>tag>>m>>s>>last>>count>>bound){
  vector<int> holes;while(cin>>e&&e)holes.push_back(e);
  Search().run(tag,m,s,last,count,bound,holes);
 }
}
