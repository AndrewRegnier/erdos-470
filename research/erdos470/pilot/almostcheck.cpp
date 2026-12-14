// Outward bounds on Y = 1 - I(prefix)/2 in units of 2^-64.
#include <cstdint>
#include <cassert>
using U=uint64_t;
using W=__uint128_t;
constexpr W one=W(1)<<64;
extern "C" int screen(U low,U high,U l,U h,U *out,int cap) {
    assert(high<(1ULL<<31) && l<=h && low>=5);
    int n=0;
    for(U q=low|1;q<=high;q+=2){
        if(q%3==0 || (q>7 && (q%5==0 || q%7==0)))continue;
        if(W(q)*l>one){
            W r=one*(q-1)/(W(q)*l-one);
            if(!(r&1))--r;
            if(r<=q)continue;
            W num=one*q*q;
            W den=W(h)*(q*q+q+1)-one*(q+1);
            assert(den>0 && den<num);
            W t=num/den;
            if(t>r || (t==r && num%den>den/q))continue;
        }
        assert(n<cap);
        out[n++]=q;
    }
    return n;
}
