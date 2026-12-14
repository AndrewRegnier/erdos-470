// Conservative two-prime interval sieve. Arguments bound R in fixed point.
#include <cstdint>
#include <algorithm>
#include <vector>
using U=uint64_t;
using W=__uint128_t;
constexpr W S=W(1)<<48;
extern "C" int candidates(U lo,U hi,U a,U af,U b,U bf,U e,U h,U* out,int cap) {
    if(lo<3 || hi>=(U(1)<<36) || b>=(U(1)<<36) || a>b || af>=S || bf>=S || e>1000)return -1;
    W A=a*S+af,B=b*S+bf;
    if(A>B)return -1;
    static const auto primes=[](){
        std::vector<bool> sieve(262145,true);
        std::vector<U> primes;
        for(U p=2;p<sieve.size();p++)if(sieve[p]){
            primes.push_back(p);
            for(U j=p*p;j<sieve.size();j+=p)sieve[j]=false;
        }
        return primes;
    }();
    U n=hi-lo+1;
    if(n>200000000)return -1;
    std::vector<bool> prime(n,true);
    for(U p:primes){
        if(p*p>hi)break;
        for(U j=std::max(p*p,((lo+p-1)/p)*p);j<=hi;j+=p)prime[j-lo]=false;
    }
    int count=0;
    for(U q=lo;q<=hi;q++)if(prime[q-lo]){
        W Q=q*S;
        if(Q>B){
            // If h>0 both exponent types are possible. Ensure D' >= e*q.
            if(h==0 || (B-1)/(Q-B)<h){
                auto possible=[&](W num,W den,W upper) {
                    if(upper<=q)return false;
                    if(upper>(~W(0))/den)return true;
                    W rhs=upper*den;
                    return num<=rhs || num-rhs<=den*(1+e)/q;
                };
                bool high=possible(A*(q-1),Q-A+(S+q)/(q+1),B*(q-1)/(Q-B));
                bool one=h && possible(A*q,Q+S-A,B*q/(Q+S-B));
                if(!high && !one)continue;
            }
        }
        if(count==cap)return -1;
        out[count++]=q;
    }
    return count;
}
