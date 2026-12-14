// Segmented upper bound on allowed prime reciprocal mass.
#include <cassert>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using I=int64_t;
int main(){
    constexpr I B=10000000, end=10000000000LL, block=1000000;
    constexpr I scale=1000000000000000LL;
    vector<int> primes;
    vector<char> seen(100001);
    for(int i=2;i<=100000;i++)if(!seen[i]){
        primes.push_back(i);
        for(int j=i+i;j<=100000;j+=i)seen[j]=1;
    }
    vector<char> mark(block/2);
    I count=0,allowed=0,total=0;
    for(I lo=B;lo<end;lo+=block){
        fill(mark.begin(),mark.end(),0);
        for(I p:primes){
            if(p==2)continue;
            if(p*p>=lo+block)break;
            I x=max(p*p,((lo+p)/p)*p);
            if(!(x%2))x+=p;
            for(I i=(x-lo)/2;i<block/2;i+=p)mark[i]=1;
        }
        for(I i=0;i<block/2;i++)if(!mark[i]){
            I r=lo+2*i+1;
            count++;
            int z=r%20;
            if(z==1||z==3||z==7||z==9){
                ++allowed;
                total+=(scale+r-2)/(r-1);
            }
        }
        if((lo+block)%1000000000==0)
            cout<<lo+block<<" primes "<<count<<" allowed "<<allowed<<" sum "<<total<<" scale "<<scale<<endl;
    }
    assert(count+664579==455052511);
}
