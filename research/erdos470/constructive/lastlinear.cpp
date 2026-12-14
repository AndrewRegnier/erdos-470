// Independent linear-pair route for fully flexible 3,5,17,257,65539.
#include <gmpxx.h>
#include <cassert>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using Z=mpz_class;
using L=unsigned long;
struct Slot{Z p,w;int j;};
using Box=vector<Slot>;
L nodes,qs;
bool allowed(L v){
 return v%6==1&&(v+1)%5&&(v+1)%17&&(v+1)%257&&(v+1)%65539;
}
void check(Box f,Z m,Z sigma,Z q){
 nodes++;
 Z n=m,s=sigma,U=sigma,V=m,least;
 int first=-1;
 for(int i=0;i<f.size();i++){
  auto [p,w,j]=f[i];n*=w;s*=(w*p-1)/(p-1);
  U*=p;V*=p-1;
  if(first<0||p*w<least){first=i;least=p*w;}
 }
 Z d=2*n-s,g=2*V-U;
 assert(g>0&&d>0);
 Z lo=(s-2+d-1)/d,hi=(U-1)/g;
 if(lo>hi||hi<=q)return;
 lo=max(lo,Z(q+1));
 if(hi-lo<40&&hi.fits_ulong_p()){
  bool ok=false;
  for(L v=lo.get_ui();v<=hi.get_ui();v++)if(allowed(v)&&mpz_probab_prime_p(Z(v).get_mpz_t(),12)){ok=true;break;}
  if(!ok)return;
 }
 if(first<0){cerr<<"match "<<n<<" "<<lo<<endl;abort();}
 auto [p,w,j]=f[first];f.erase(f.begin()+first);
 Z a=(p*w-1)/(p-1);
 if(gcd(a,Z(3)*5*17*257*65539)==1)check(f,m*w,sigma*a,q);
 w*=p;if(j==2)w*=p;
 f.push_back({p,w,j});
 check(f,m,sigma,q);
}
int main(){
 L width,l,h;
 while(cin>>width>>l>>h){
  Box f;
  for(int i=0;i<5;i++){Slot r;cin>>r.p>>r.w>>r.j;f.push_back(r);}
  if(!all_of(f.begin(),f.end(),[](auto r){return r.j>0;})||f.back().p!=65539)continue;
  // 65539 is the only base 1 mod 3. Its exponent must be 1 mod 3.
  auto &z=f.back();
  assert(z.j==2);
  while(((z.p*z.w-1)/(z.p-1))%3!=2)z.w*=z.p*z.p;
  for(L x=l;x<=h;x+=1000000){
   L y=min(x+999999,h);vector<char> sieve(y-x+1);
   for(L i=2;i*i<=y;i++)for(L j=max(i*i,(x+i-1)/i*i);j<=y;j+=i)sieve[j-x]=1;
   for(L i=x;i<=y;i++)if(!sieve[i-x]&&allowed(i)){
    qs++;check(f,Z(i),Z(i+1),Z(i));
   }
  }
  cout<<"complete "<<width<<" "<<qs<<" "<<nodes<<endl;
 }
}
