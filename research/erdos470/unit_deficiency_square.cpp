#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <numeric>
#include <vector>

using U = std::uint64_t;
using W = __uint128_t;

U modpow(U a, U b, U n) {
    U v=1;
    while(b) {
        if(b%2) v=W(v)*a%n;
        a=W(a)*a%n;
        b/=2;
    }
    return v;
}

bool prime(U n) {
    if(n<2 || !(n%2)) return n==2;
    U d=n-1;
    int k=0;
    while(!(d%2)) { d/=2; ++k; }
    for(U a : {2ULL,325ULL,9375ULL,28178ULL,450775ULL,9780504ULL,1795265022ULL}) {
        if(a%n==0) continue;
        U v=modpow(a%n,d,n);
        if(v==1 || v==n-1) continue;
        bool pass=false;
        for(int i=1;i<k;++i) {
            v=W(v)*v%n;
            if(v==n-1) { pass=true; break; }
        }
        if(!pass) return false;
    }
    return true;
}

int main(int argc, char** argv) {
    if(argc<2 || argc>4) return 1;
    const bool absolute=argc==4 && std::string(argv[3])=="absolute";
    const bool powers=argc==4 && std::string(argv[3])=="liftpowers";
    const bool lift=powers || (argc==4 && std::string(argv[3])=="lift");
    const U J=argc>=3 ? std::stoull(argv[2]) : 1;
    const U limit=std::stoull(argv[1]);
    if(limit>1000000000 || limit<3) return 1;
    std::vector<U> primes;
    for(U p=3;p*p<=limit;p+=2) if(prime(p)) primes.push_back(p);
    const U block=65536;
    U tested=0,integral=0,hits=0;
    for(U lo=3;lo<=limit;lo+=2*block) {
        const U count=std::min(block,(limit-lo)/2+1);
        std::vector<U> unfactored(count),s(count,1);
        for(U i=0;i<count;i++) unfactored[i]=lo+2*i;
        for(U p:primes) {
            if(p*p>lo+2*(count-1)) break;
            U first=(lo+p-1)/p*p;
            if(first%2==0) first+=p;
            for(U i=(first-lo)/2;i<count;i+=p) {
                U v=1;
                while(unfactored[i]%p==0) {
                    unfactored[i]/=p;
                    v=v*p*p+p+1;
                }
                s[i]*=v;
            }
        }
        for(U i=0;i<count;i++) {
            U x=lo+2*i, m=x*x,r=unfactored[i];
            if(r>1) s[i]*=r*r+r+1;
            ++tested;
            if(s[i]>=2*m) continue;
            U D=2*m-s[i];
            if(lift) {
                // x=b*r beyond the direct cutoff, b is the current root.
                if(std::gcd(x,s[i])!=1) continue;
                U p0=(2*m/D+1)|1;
                while(!prime(p0) || x%p0==0) p0+=2;
                W gap=W(D)*p0-2*m;
                W cap=W(s[i])*p0/gap+1;
                if(powers || cap>J/x) std::cout<<x<<" "<<s[i]<<" "<<p0<<"\n";
                continue;
            }
            if(absolute) {
                const W min_n=W(1000000000000ULL)*1000000000ULL;
                U qlo=s[i]>J ? (s[i]-J+D-1)/D : 3;
                const U qhi=(s[i]-1)/D;
                qlo=std::max<U>(3,qlo)|1;
                for(U p=qlo;p<=qhi;p+=2) {
                    if(W(p)*m<=min_n || x%p==0 || !prime(p)) continue;
                    std::cout<<x<<" "<<s[i]<<" "<<p<<" "<<2*m-p*D<<"\n"; ++hits;
                }
                const U p=s[i]/D+1;
                if(p<3 || !(p%2) || p>= (W(2)*m+D-1)/D || x%p==0 || !prime(p)) continue;
                const U j=2*m-D*p;
                W power=p;
                while(j*power<s[i]) power*=p;
                const W excess=(j*power-s[i])/(p-1);
                if(excess>0 && excess<=J && power>min_n/m) {
                    std::cout<<x<<" "<<s[i]<<" "<<p<<" "<<j<<"\n"; ++hits;
                }
                continue;
            }
            for (U j=s[i]%(2*D);j<=J && j<2*m;j+=2*D) {
                U p=(2*m-j)/D;
                if(p<=1 || x%p==0) continue;
                ++integral;
                if(!prime(p)) continue;
                ++hits;
                std::cout<<x<<" "<<s[i]<<" "<<p<<" "<<j<<"\n";
            }
        }
    }
    std::cerr<<"complete "<<tested<<" odd roots";
    if(absolute) std::cerr<<", "<<hits<<" large small-excess completions";
    else if(!lift) std::cerr<<", "<<integral<<" integral quotients above one, "<<hits<<" prime";
    std::cerr<<"\n";
}
