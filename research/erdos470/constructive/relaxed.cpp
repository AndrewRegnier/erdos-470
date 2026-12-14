#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <cassert>
#include <algorithm>
#include <cmath>
#include <ctime>
using namespace std;
using Z=mpz_class;
using U=unsigned long;
using W=__uint128_t;
using I=long;
constexpr U M=146952546135759UL,S=293904846080000UL;
constexpr U unit=1UL<<42, F=1UL<<32;
W toW(Z a){assert(a>=0&&a<(Z(1)<<128));return W(Z(a>>64).get_ui())<<64|a.get_ui();}
bool prime(Z x){return mpz_probab_prime_p(x.get_mpz_t(),10)>0;}
vector<U> primes;
U blocks,points,nearcount,tests,powers,passed,total;
struct Level{Z m,s;int a;};
struct Group{
 U t,lo,hi,ceilB,root,slack;
 W A,B;
 vector<Level> levels;
 void exact(U q){
  if(!prime(Z(q)))return;
  tests++;
  for(auto&g:levels){
   Z x=1,sum=1;
   for(int b=1;b<=23;b++){
    x*=q;sum+=x;
    Z H=g.s*sum,D=2*g.m*x-H;
    if(D<=0)break;
    if((b%2&&q%3==2)||(q%3==1&&b%3==2))continue;
    powers++;
    Z v=H/D+1;
    if(v<=q)continue;
    if((H-2)%D==0&&H-2>D*q){cerr<<"linear check "<<t<<" "<<g.a<<" "<<q<<" "<<b<<" "<<Z((H-2)/D)<<endl;abort();}
    if((H-2)%v!=0)continue;
    Z k=H-D*(v-1),y=H+2*(v-1);
    if(k<=0||y%k!=0)continue;
    y/=k;if(y<v*v)continue;
    while(y%v==0)y/=v;
    if(y==1){cerr<<"candidate "<<t<<" "<<g.a<<" "<<q<<" "<<b<<" "<<v<<endl;abort();}
   }
  }
 }
 inline void probe(U X){
  // Effective first coordinate X=q+1 for linear, q otherwise.
  U q=X|1UL;if(!(X&1))q=X-1;
  if(q<lo||q>hi)return;
  if(!(X&1)&&(q%3!=1||q%7==6||q%13==12||q%19==18))return;
  W Q=W(X)*unit;
  if(W(q)*unit>B){
   W den=Q-B;
   double z=double(B)*double(X-1)/double(den);
   if(z>=0&&z<0x1p62){
    U y=U(z);
    if(y<(1UL<<44) || ((den+2*unit)>>(64+__builtin_clzl(y+1)))==0){
     if(W(y+1)*den>B*(X-1)){
      if(y<=q)return;
      W low=Q-A+(unit>>(63-__builtin_clzl(q)));
      if(W(y)*low+slack*unit<A*(X-1))return;
     }
    }
   }
  }
  passed++;exact(q);
 }
 W value(W R,U x){
  W den=W(x)*unit-R,num=R*(x-1);
  return (num/den)*F+((num%den)*F)/den;
 }
 void strip(U x,U L){
  // Upper chord, lower error in units 1/F.
  W y=value(B,x),end=value(B,x+L);
  U k=U((y-end)/L)%F;
  U delta=(unit+x-2)/(x-1);
  W z=value(A-delta,x);
  W err=y-z+2+L+(F+L-1)/L+(slack*F+x-2)/(x-1);
  if(err>=F){for(U i=0;i<L;i++)probe(x+i);return;}
  // Adjacent convergents of k/F. p/h is the last with h<=L.
  U d=F,r=k,h0=0,h=1;
  I sign=1; // p*h0 - prevP*h = -1 initially
  while(r){
   U a=d/r,n=h0+a*h;
   if(n>L)break;
   h0=h;h=n;U rem=d-a*r;d=r;r=rem;sign=-sign;
  }
  U inverse=sign>0?h-h0:h0;
  assert(h<=L&&h>0&&r*h<=F);
  U center=U(y%F)*h/F;
  I pad=I((U(err)*h+F-1)/F)+1;
  // i*p mod h must lie within pad of the floor of h*frac(y).
  if(2*pad+1>=I(h)){for(U i=0;i<L;i++)probe(x+i);return;}
  U i=((center+h-pad)*inverse)%h;
  for(I j=-pad;j<=pad;j++){
   for(U pos=i;pos<L;pos+=h){points++;probe(x+pos);}
   i+=inverse;if(i>=h)i-=h;
  }
 }
 void run(U a,U stop){
  Z n=M,s=S,tt=1;
  for(U j=1;j<=stop;j++){
   tt*=t;n=M*tt;s=S*((tt*t-1)/(t-1));
   if(j<a||gcd(n,s)!=1)continue;
   levels.push_back({n,s,int(j)});
  }
  if(levels.empty())return;
  n=levels.front().m;s=levels.front().s;
  Z d=2*n-s;
  Z V=levels.back().m,Upp=levels.back().s,G=2*V-Upp;
  assert(d>0&&G>0);
  lo=Z(s/d+1).get_ui();hi=Z(1+(2*Upp-1)/G).get_ui();
  assert(lo>t&&hi<(1UL<<38));slack=3+Z(2*hi/d).get_ui();assert(slack<1000);
  total+=hi-lo+1;
  A=toW(2*n*unit/d);B=toW((2*V*unit-1)/G+1);
  assert(B>=A&&B-A<unit);ceilB=U((B+unit-1)/unit);
  root=U(cbrt(double(ceilB)*ceilB))+1;
  assert(W(root)*root*root>=W(ceilB)*ceilB);
  U cut=min(hi+2,ceilB+128*root);
  for(U l=lo|1;l<cut;l+=1048576){
   U h=min(cut-1,l+1048575);
   vector<char> mark((h-l)/2+1);
   for(U p:primes){
    if(p*p>h)break;
    for(U i=max(p*p,((l+p-1)/p|1UL)*p);i<=h;i+=2*p)mark[(i-l)/2]=1;
   }
   for(U i=0;i<mark.size();i++)if(!mark[i]){
    U q=l+2*i;nearcount++;probe(q);probe(q+1);
   }
  }
  for(U x=cut;x<=hi+1;){
   U L=min(hi+2-x,(x-ceilB)/root);
   assert(L>0&&L<10000);
   blocks++;strip(x,L);x+=L;
  }
 }
};
int main(int argc,char**argv){
 vector<bool> c(600000);
 for(U i=3;i<c.size();i+=2)if(!c[i]){
  primes.push_back(i);
  for(U j=i*i;j<c.size();j+=2*i)c[j]=true;
 }
 U t;
 while(cin>>t){
  assert(t>=1193806&&t<1196000&&prime(Z(t)));
  for(U a=1;a<=5;a++){
   Group g;g.t=t;g.run(a,a==5?32:a);
  }
  cout<<"done "<<t<<" width "<<total<<" near "<<nearcount<<" strips "<<blocks<<" points "<<points<<" passed "<<passed<<" checked "<<tests<<" powers "<<powers<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
}
