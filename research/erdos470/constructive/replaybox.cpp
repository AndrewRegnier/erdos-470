// Standalone alternative traversal. Negative exponents indicate even lower bounds.
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
#include <ctime>
using namespace std;
using N=mpz_class;
using U=unsigned long;
using Wide=__uint128_t;
using Row=vector<pair<N,int>>;
N powi(N p,int i){ N w; mpz_pow_ui(w.get_mpz_t(),p.get_mpz_t(),i);return w; }
N symbol,avoid=1;
int e;
U nodes=0,span=0,scanned=0;
vector<U> small;
map<pair<N,int>,N> known;
N allowed(N p,int j){
 auto key=make_pair(p,j);
 if(p<100000 && known.count(key))return known[key];
 N h=(powi(p,j+1)-1)/(p-1);
 if(gcd(h,avoid)!=1||mpz_jacobi(symbol.get_mpz_t(),h.get_mpz_t())!=1)h=0;
 for(int i=3;i<=j&&h!=0;i+=2)
  if((j+1)%i==0&&allowed(p,i-1)==0)h=0;
 if(p<100000)known[key]=h;
 return h;
}
void report(const char* label){
 cout<<label<<" nodes "<<nodes<<" span "<<span<<" tested "<<scanned<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
void search(Row row){
 if(++nodes%1000000==0)report("running");
 N m=1,sum=1,H=1,K=1,rad=1;
 for(auto [p,j]:row)rad*=p;
 int loc=-1;N cost;
 for(int i=int(row.size())-1;i>=0;i--){
  auto &[p,j]=row[i];
  N w,h;
  for(int tries=0;;tries++){
   w=powi(p,abs(j));
   h=allowed(p,abs(j));
   if(h>0&&gcd(h,rad)==1)break;
   if(j>0)return;
   if(tries==8){h=(w*p-1)/(p-1);break;}
   j-=2;
  }
  m*=w;sum*=h;
  if(j<0){
   H*=p;K*=p-1;
   if(loc==-1||w*p<cost){loc=i;cost=w*p;}
  }else{H*=h;K*=w;}
 }
 int k=7-row.size();
 N d=2*m-sum,g=2*K-H;
 if(d<=0){assert(k||d!=-e);return;}
 if(!k&&g>=0)return;
 if(k&&g>0){
  N l=max(N(row.back().first+2),N(sum/d+1)),r=(2*k*K-1)/g;
  if(l%2==0)l++;
  if(l>r)return;
  if(k==1&&sum*(r*r+r+1)>2*m*r*r+e)return;
  if(loc<0||r-l<(k==1?8:k==2?80:22000)||cost>powi(r,k==2?3:2)){
   auto add=[&](N p){
    N z=p*p,t=sum*(1+p+z);
    if(k==1&&t>2*m*z+e)return;
    if(k==2){
     if(t>=2*m*z)return;
     N a=2*K*(p-1),b=a-H*p;
     if(b>0){
      N v=(a-1)/b;
      if(v<=p||t*(1+v+v*v)>2*m*z*v*v+e)return;
     }
    }
    row.emplace_back(p,-2);search(row);row.pop_back();
   };
   if(k!=2||r-l<80){
    for(N p=l;p<=r;p+=2)if(mpz_probab_prime_p(p.get_mpz_t(),20))add(p);
    return;
   }
   // For the fast filter use scaled 2m/d and 2K/g via directed integer division.
   assert(r<(N(1)<<41));
   U start=l.get_ui(),end=r.get_ui();
   span+=end-start+1;
   constexpr Wide F=Wide(1)<<42;
   auto scaled=[](N a,N b){
    N rem=a%b,whole=a/b,frac=(rem<<42)/b;
    return Wide(whole.get_ui())*F+frac.get_ui();
   };
   Wide lower=scaled(2*m,d),upper=scaled(2*K,g)+1;
   for(U x=start;x<=end;x+=2000000){
    U y=min(end,x+1999999);
    vector<char> marked((y-x)/2+1);
    for(U p:small){
     if(p*p>y)break;
     U j=max(p*p,((x+p-1)/p|1UL)*p);
     for(;j<=y;j+=2*p)marked[(j-x)/2]=1;
    }
    for(U p=x;p<=y;p+=2)if(!marked[(p-x)/2]){
     scanned++;
     if(p*F>upper){
      Wide bound=upper*(p-1)/(p*F-upper);
      if(bound<=p)continue;
      Wide den=p*F-lower+F/(p+1)+1;
      // r0 <= bound + 12/p; use the larger 16/p for both rows.
      Wide want=lower*(p-1);
      if(bound<=~Wide(0)/den && bound*den<want && want-bound*den>16*den/p)continue;
     }
     add(N(p));
    }
   }
   return;
  }
 }
 assert(loc>=0);
 auto &j=row[loc].second;
 j-=2;search(row);j=-j-2;search(row);
}
int main(int argc,char**argv){
 assert(argc==3);int p=stoi(argv[1]);e=stoi(argv[2]);symbol=-2*e;
 assert((p==17||p==19)&&(e==7||e==11));
 vector<bool> composite(1600000);
 for(U a=3;a<composite.size();a+=2)if(!composite[a]){
  small.push_back(a);
  for(U b=a*a;b<composite.size();b+=2*a)composite[b]=true;
  N t=a;
  if(a<3000&&mpz_jacobi(symbol.get_mpz_t(),t.get_mpz_t())!=1)avoid*=t;
 }
 int j;N q,t,b;
 while(cin>>q>>j>>t>>b)if(t==e){
  assert(b>1&&b%2==1&&(powi(q,j+1)-1)%((q-1)*b)==0);
  assert(mpz_jacobi(symbol.get_mpz_t(),b.get_mpz_t())!=1);
  known[{q,j}]=0;
 }
 cout<<p<<" "<<e<<endl;
 search({{3,e==7?-12:-16},{5,e==7?-10:-2},{p,p==17?-2:e==7?-4:-6}});
 report("complete");
}
