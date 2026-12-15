// Single-threaded. g++ -O2 -std=c++17 phi222.cpp -o phi222 && ./phi222
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using i64 = int64_t;
constexpr i64 unit = 1000000000000000LL;
constexpr i64 log2lo = 693147180559945LL;
i64 power(i64 x, int e, int p) {
    i64 a=1;
    while(e){ if(e&1) a=a*x%p; e>>=1; x=x*x%p; }
    return a;
}
void test(int P){
    int B=2*P*P;
    vector<int> id(B+1,-1);
    for(int i=2;i*i<=B;i++) if(id[i]==-1)
        for(int j=i*i;j<=B;j+=i) id[j]=-2;
    assert(id[P]==-1);
    vector<int> primes;
    for(int i=P;i<=B;i++) if(id[i]==-1) {
        id[i]=int(primes.size()); primes.push_back(i);
    }
    int n=int(primes.size());
    vector<vector<int>> a(n),b(n);
    for(int j=0;j<n;j++){
        int p=primes[j];
        for(int q=p-1;q<=B;q+=p) if(id[q]>=0) a[id[q]].push_back(j);
        if(p%3!=1) continue;
        i64 x=1;
        for(int g=2;x==1;g++) x=power(g,(p-1)/3,p);
        assert(x>1 && (x*x+x+1)%p==0);
        for(int y: {int(x),int(p-1-x)})
            for(int q=y;q<=B;q+=p) if(id[q]>=0) b[id[q]].push_back(j);
    }
    vector<i64> cap;
    i64 lambda=(unit+B-1)/B, total=0;
    int forced=0, sq=0;
    for(int i=0;i<n;i++){
        int q=primes[i];
        i64 w=(unit+q-2)/(q-1)-lambda;
        cap.push_back(w); total+=w;
        if(!b[i].empty()) { sq++; if(!a[i].empty()) forced++; }
    }
    auto rank=[&](i64 mass){return (log2lo-total+mass+lambda-1)/lambda;};
    cout<<P<<" "<<n<<" "<<sq<<" "<<forced<<" "<<rank(0);
    for(int mixed:{0,1}){
        vector<i64> rem=cap;
        i64 packed=0;
        for(int i=0;i<n;i++){
            i64 q=primes[i];
            for(int s:b[i]){
                assert((q*q+q+1)%primes[s]==0 && i!=s);
                if(!mixed) {
                    i64 m=min(rem[i],rem[s]);
                    rem[i]-=m;rem[s]-=m;packed+=m;
                } else for(int r:a[i]){
                    assert((q+1)%primes[r]==0 && i!=r && r!=s);
                    i64 m=min({rem[i],rem[s],rem[r]});
                    rem[i]-=m;rem[s]-=m;rem[r]-=m;packed+=m;
                }
            }
        }
        cout<<" "<<packed<<" "<<rank(packed);
    }
    cout<<endl;
}
int main(){
    cout<<"P primes phi_sources both_sources baseline square_units square_rank mixed_units mixed_rank"<<endl;
    for(int P:{5,7,11,23,53,101,211,503,1009,2003,3001}) test(P);
}
