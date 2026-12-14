#include <cassert>
#include <vector>
#include <iostream>
#include <gmpxx.h>
#include <algorithm>
#include <ctime>
using namespace std;
using L=unsigned long;
using W=__uint128_t;
using Z=mpz_class;
constexpr L scale=L(1)<<44,mod=L(1)<<30;
L count_blocks,visits,checked,near,steps;
vector<L> primes;
Z powr(Z p,L a){Z x;mpz_pow_ui(x.get_mpz_t(),p.get_mpz_t(),a);return x;}
W radius(Z n,Z d){
 Z a=n/d,b=(n%d)*scale/d;
 assert(a>1&&a<(Z(1)<<39));
 return W(a.get_ui())*scale+b.get_ui();
}
// List i in [0,N) with (a*i+b)%m <= w. Reduce to the first point after each wrap.
int select(L N,L a,L b,L m,L w,unsigned* dst){
 if(!N)return 0;
 if(w>=m-1){for(unsigned j=0;j<N;j++)dst[j]=j;return N;}
 if(a==0){if(b>w)return 0;for(unsigned j=0;j<N;j++)dst[j]=j;return N;}
 bool reverse=a>m/2;
 if(reverse){b=(b+(N-1)*a)%m;a=m-a;}
 L last=(a*(N-1)+b)/m;
 int n=0;
 if(w<a){
  if(last){
   n=select(last,(a-m%a)%a,(b+a-m%a)%a,a,w,dst);
   for(int k=0;k<n;k++)dst[k]=((L(dst[k])+1)*m-b+a-1)/a;
  }
  if(b<=w)dst[n++]=0;
 }else{
  for(L j=0;j<=last;j++){
   L first=j?(j*m-b+a-1)/a:0;
   for(L i=first;i<N&&a*i+b<=j*m+w;i++)dst[n++]=i;
  }
 }
 if(reverse)for(int k=0;k<n;k++)dst[k]=N-1-dst[k];
 return n;
}
struct Search{
 L t,l,h,slack;
 W low,high;
 vector<pair<Z,Z>> bases;
 void verify(L p){
  Z q=p;
  if(!mpz_probab_prime_p(q.get_mpz_t(),16))return;
  checked++;
  Z w=1,H=1;
  for(int b=1;b<=20;b++){
   w*=q;H+=w;
   
   for(auto &[m,s]:bases){
    Z sigma=s*H,D=m*w*2-sigma;
    if(D<=0)continue;
    steps++;
    // For linear last power, the base is exactly (sigma-2)/D.
    for(int e:{6,18})assert(sigma-e<=D*q||(sigma-e)%D!=0);
    Z v=sigma/D+1;
    if(v<=q||((sigma-6)%v!=0&&(sigma-18)%v!=0))continue;
    Z x=v,G=v+1;
    for(int c=2;c<=20;c++){
     x*=v;G+=x;
     Z diff=sigma*G-2*m*w*x;
     assert(diff!=6&&diff!=18);
     if(diff>=0)break;
    }
   }
  }
 }
 W val(L x,W r){
  W a=r*(x-1),b=W(x)*scale-r;
  return a/b*mod+((a%b)*mod)/b;
 }
 void consider(L X){
  L p=X%2?X:X-1;
  if(p<l||p>h)return;
  visits++;
  if(W(p)*scale>high){
   W den=W(X)*scale-high;
   W y=high*(X-1)/den;
   if(y<=p)return;
   W lower=W(X)*scale-low+scale/p+1;
   if(y<((~W(0)-slack*scale)/lower)&&y*lower+slack*scale<low*(X-1))return;
  }
  verify(p);
 }
 void block(L x,L n){
  count_blocks++;
  W left=val(x,high),right=val(x+n,high);
  W lower=val(x,low-(scale/(x-1)+1));
  // Integer affine majorant of the upper chord with slope rounded toward zero.
  assert(left>right);
  L delta=L(((left-right-1)/n)%mod);
  W error=left-lower+4+n+(mod+n-1)/n+(mod*slack+x-2)/(x-1);
  unsigned out[10000];
  int z=select(n,(mod-delta)%mod,L((left+1)%mod),mod,L(min(error,W(mod))),out);
  for(int i=0;i<z;i++)consider(x+out[i]);
 }
 void run(int start,int end){
  bases.clear();
  Z M=11763938035394181UL,S=23527857267076800UL;
  for(int j=start;j<=end;j++){
   Z w=powr(t,j),s=S*((w*t-1)/(t-1));
   if(18%gcd(M*w,s)==0)bases.emplace_back(M*w,s);
  }
  if(bases.empty())return;
  auto &[m,s]=bases.front();auto &[u,v]=bases.back();
  Z d=2*m-s,g=2*u-v;
  assert(d>0&&g>0);
  low=radius(2*m,d);high=radius(2*u,g)+1;
  l=Z(s/d+1).get_ui();h=Z((4*u-1)/g).get_ui();
  slack=20+Z(18*h/d).get_ui();
  assert(slack<1024&&l>t&&h<(1UL<<39)&&high>=low);
  L beta=L(high/scale)+1;
  L a=0,b=100000000;
  while(a+1<b){
   L w=(a+b)/2;
   if(W(w)*w*w>W(beta)*beta)b=w;else a=w;
  }
  assert(W(b)*b*b>W(beta)*beta);
  L cutoff=min(h+2,beta+64*b);
  for(L from=l|1;from<cutoff;from+=262144){
   L to=min(cutoff-1,from+262143);
   vector<unsigned char> marked((to-from)/2+1);
   for(L p:primes){
    if(p*p>to)break;
    for(L j=max(p*p,((from+p-1)/p|1UL)*p);j<=to;j+=p*2)marked[(j-from)/2]=1;
   }
   for(L k=0;k<marked.size();++k)if(!marked[k]){
    L q=from+2*k;near++;consider(q);consider(q+1);
   }
  }
  for(L x=cutoff;x<=h+1;){
   L n=min(h+2-x,(x-beta)/b);
   assert(n&&n<=10000);
   block(x,n);x+=n;
  }
 }
};
int main(int argc,char**argv){
 if(argc>1){
  for(L N=1;N<=32;N++)for(L m=1;m<=32;m++)for(L a=0;a<m;a++)for(L b=0;b<m;b++)for(L w=0;w<m;w++){
   unsigned out[32];int k=select(N,a,b,m,w,out);sort(out,out+k);
   int i=0;for(unsigned j=0;j<N;j++)if((a*j+b)%m<=w){assert(i<k&&out[i]==j);i++;}
   assert(i==k);
  }
  cout<<"controls passed"<<endl;return 0;
 }
 vector<bool> c(800000);
 for(L p=3;p<c.size();p+=2)if(!c[p]){
  primes.push_back(p);for(L j=p*p;j<c.size();j+=2*p)c[j]=true;
 }
 L t;while(cin>>t){
  Search s;s.t=t;
  int i;cin>>i;assert(t==1251247&&i>=1&&i<=5);s.run(i,i==5?37:i);
  cout<<"done "<<t<<" near "<<near<<" blocks "<<count_blocks<<" visits "<<visits<<" checked "<<checked<<" steps "<<steps<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
}
