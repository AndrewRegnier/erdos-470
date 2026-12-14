// Independent check. Work with length a+1=16h. Test nontrivial units z with
// ord(z) dividing 5040, so the period in h divides 315 for z != 0,1.
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using Mask=bitset<315>;
struct Test { int r; vector<Mask> masks; };
bool prime(long long x){
    if(x<2)return false;
    for(int i=2;i<=x/i;i++)if(x%i==0)return false;
    return true;
}
int pw(int x,int a,int m){
    int y=1;
    while(a){if(a%2)y=y*x%m;x=x*x%m;a/=2;}
    return y;
}
int main(){
    vector<Test> tests;
    for(int r=3;r<=5041;r+=2)if(prime(r)&&(r<=2003||5040%(r-1)==0)){
        Test t{r,vector<Mask>(r)};
        for(int z=0;z<r;z++){
            auto& b=t.masks[z];
            if(!z){if(pw(2,(r-1)/2,r)==1)b.set();continue;}
            if((z==1&&315%r!=0)||pw(z,5040,r)!=1){b.set();continue;}
            for(int h=0;h<315;h++){
                int g=z==1?16*h%r:(pw(z,16*h,r)+r-1)*pw(z-1,r-2,r)%r;
                int u=(g+2*z)*((r+1)/2)%r;
                if(!u||pw(u,(r-1)/2,r)==1)b.set(h);
            }
        }
        tests.push_back(std::move(t));
    }
    long long count=0,pass=0,unresolved=0;
    for(long long x=25;x<=10000000000LL;x+=24){
        count++;
        Mask b;b.set();
        for(const auto& t:tests){
            b &= t.masks[x%t.r];
            if(b.none())break;
        }
        if(b.any()){
            pass++;
            if(prime(x)){cout<<x<<" "<<b.count()<<"\n";unresolved++;}
        }
    }
    cerr<<"classes "<<count<<" pass "<<pass<<" unresolved primes "<<unresolved<<"\n";
    return 0; // Survivors are passed to minuslift.py.
}
