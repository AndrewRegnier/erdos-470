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
 U t,lo,hi,ceilB,root;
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
 U forced;bool ok;
 void probe(U X){if(X==forced)ok=true;}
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
  W err=y-z+2+L+(F+L-1)/L+(3*F+x-2)/(x-1);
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
};
#include <random>
int main(){
 mt19937_64 rng(470);
 for(U i=0;i<200000;i++){
  U x=(1UL<<(27+rng()%11))+rng()%10000000;
  U L=1+rng()%5000;
  U p=x+(i%3==0?0:i%3==1?L-1:rng()%L);
  U y=p+1+rng()%(p*2);
  // Exact radius p*y/(p+y-1) gives f(p)=y.
  Group g;g.A=W(p)*y*unit/(p+y-1);g.B=g.A+1;
  U ceilB=U((g.B+unit-1)/unit);
  if(W(x-ceilB)*(x-ceilB)*(x-ceilB)<W(L)*L*L*ceilB*ceilB)continue;
  g.forced=p;g.ok=false;g.strip(x,L);assert(g.ok);tests++;
 }
 cout<<"forced hits "<<tests<<endl;
}
