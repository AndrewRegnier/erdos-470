// Integer upper bounds for the small-prime part in pellthree.md.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <map>
#include <vector>
using namespace std;
using I=int64_t;
struct Pair {I x,y;};
Pair mul(Pair a,Pair b,I p){
    return {(a.x*b.x+6*a.y*b.y)%p,(a.x*b.y+a.y*b.x)%p};
}
Pair power(Pair a,I n,I p){
    Pair b{1,0};
    while(n){
        if(n&1)b=mul(b,a,p);
        a=mul(a,a,p);n/=2;
    }
    return b;
}
int main(){
    constexpr int L=720720,B=10000000;
    constexpr I scale=1000000000000000LL;
    vector<bool> composite(B+2);
    vector<int> spf(B+2);
    map<int,vector<I>> bins;
    int primes=0,eligible=0;
    for(int r=2;r<=B+1;r++){
        if(composite[r])continue;
        for(int i=r;i<=B+1;i+=r){
            if(i>r)composite[i]=true;
            spf[i]=r;
        }
    }
    Pair beta{5,2};
    for(int r=2;r<=B;r++){
        if(composite[r])continue;
        ++primes;
        if(r<7)continue;
        if(power({r-5,0},(r-1)/2,r).x!=1)continue;
        ++eligible;
        int order=power({6,0},(r-1)/2,r).x==1?r-1:r+1;
        assert(power(beta,order,r).x==1 && power(beta,order,r).y==0);
        int n=order;
        while(n>1){
            int p=spf[n];
            while(n%p==0)n/=p;
            while(order%p==0){
                Pair b=power(beta,order/p,r);
                if(b.x!=1||b.y)break;
                order/=p;
            }
        }
        int g=gcd(L,order),h=order/g;
        Pair step=power(beta,h,r),z=power({r-1,1},h,r);
        auto &v=bins[g];
        if(v.empty())v.resize(g);
        for(int j=0;j<g;j++){
            if(z.y==0)v[j]+=(scale+r-2)/(r-1);
            z=mul(z,step,r);
        }
    }
    I best=0;int arg=-1;
    for(int j=0;j<L;j++){
        I val=0;
        for(auto &entry:bins)val+=entry.second[j%entry.first];
        if(val>best){best=val;arg=j;}
    }
    cout<<"B "<<B<<" L "<<L<<" primes "<<primes<<" eligible "<<eligible<<" bins "<<bins.size()<<" max "<<best<<" scale "<<scale<<" index "<<arg<<"\n";
}
