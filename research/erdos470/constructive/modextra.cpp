// Extra congruences for the bounded exponent triples. No candidate q,v can
// equal these moduli, since both exceed a million.
#include <iostream>
#include <vector>
#include <array>
#include <cassert>
#include <gmpxx.h>
using namespace std;
using U=unsigned long;
struct Row { unsigned t,a;mpz_class mask; };
int main(){
 vector<Row> rows;
 unsigned t,a;
 string hex;
 while(cin>>t>>a>>hex)rows.push_back({t,a,mpz_class(hex,0)});
 for(int p:{5,11,17,23,29,31,37,43,53,61,73,97}){
  vector<int> inv(p);
  for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
  vector<array<int,24>> pw(p),sg(p);
  for(int x=0;x<p;x++){
   pw[x][0]=sg[x][0]=1;
   for(int b=1;b<=23;b++){
    pw[x][b]=pw[x][b-1]*x%p;
    sg[x][b]=(sg[x][b-1]+pw[x][b])%p;
   }
  }
  vector<mpz_class> good(p*p);
  for(int b=1;b<=23;b++)for(int c=b;c<=23;c++){
   vector<char> hit(p*p);
   for(int q=1;q<p;q++)for(int v=1;v<p;v++){
    int r=pw[q][b]*pw[v][c]%p,j=sg[q][b]*sg[v][c]%p;
    // for each s, solve s*j=2*m*r+2
    int coef=inv[2*r%p];
    for(int s=0;s<p;s++)hit[((s*j+p-2)*coef%p)*p+s]=1;
   }
   for(int k=0;k<p*p;k++)if(hit[k]){
    mpz_setbit(good[k].get_mpz_t(),23*(b-1)+c-1);
    mpz_setbit(good[k].get_mpz_t(),23*(c-1)+b-1);
   }
  }
  U total=0;
  for(auto& row:rows){
   assert(row.t>1000000&&row.a<=32);
   U m=146952546135759UL%p,s=293904846080000UL%p,w=1,h=1;
   for(int i=0;i<row.a;i++){w=w*row.t%p;h=(h+w)%p;}
   row.mask&=good[(m*w%p)*p+s*h%p];
   total+=mpz_popcount(row.mask.get_mpz_t());
  }
  cerr<<p<<" "<<total<<endl;
 }
 for(auto& row:rows)if(row.mask>0)cout<<row.t<<" "<<row.a<<" 0x"<<row.mask.get_str(16)<<"\n";
}
