#include <algorithm>
#include <vector>
#include <cstdint>
#include <cassert>
using U=uint64_t;
using W=__uint128_t;
constexpr W L=W(1000000000000000000ULL)*1000000000000000000ULL;
// Return first possible u, including composite v. Caller checks in Python.
extern "C" U scan(U a,U b,U lo,U hi,U E){
    assert(a>0 && b<2*W(a) && b>E && lo>=3 && hi<=1000000000000ULL);
    W B=L/a;
    constexpr U block=262144;
    std::vector<unsigned char> ok(block);
    for(U l=lo;l<=hi;l+=block){
        U h=std::min(hi,l+block-1);
        std::fill(ok.begin(),ok.end(),1);
        for(U p=2;p<=127 && p*p<=h;p++){
            for(U j=std::max(p*p,((l+p-1)/p)*p);j<=h;j+=p)ok[j-l]=0;
        }
        for(U u=l;u<=h;u++)if(ok[u-l]){
            if(W(u)*u*u>B)return 0;
            W w=u,H=u+1,cap=B/u;
            for(;;){
                W S=H*b;
                if(2*a*w<=S)break;
                W d=2*a*w-S;
                W v=S/d+1;
                if(w>u && (S-E)%d==0)return u;
                if(v>u && v<=B/w/v && (S-E)%v==0)return u;
                if(w>cap/u)break;
                w*=u; H+=w;
            }
        }
    }
    return 0;
}
