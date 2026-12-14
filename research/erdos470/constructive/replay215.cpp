// Independent all-exponent first-crossing scanner. Compile with assertions.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#ifdef NDEBUG
#error assertions required
#endif
using namespace std;
using U=__uint128_t;
string show(U x) {
    if(x<10) return string(1,char('0'+x));
    return show(x/10)+char('0'+x%10);
}
constexpr int limit=3000000;
vector<int> primes;
void init(){
    primes.push_back(2);
    for(int i=3;i<=limit;i+=2){
        bool prime=true;
        for(auto p:primes) {
            if(p*p>i)break;
            if(i%p==0){prime=false;break;}
        }
        if(prime)primes.push_back(i);
    }
}
// All primes >=5 lie in this superset. Build an optimistic support
// without consulting the prime table.
int next_slot(int i){
    do i+=2; while(i>13 && gcd(i,15015)!=1);
    return i;
}
struct Search{
    int P;
    U bound;
    long long nodes=0, hits=0, rigid=0;
    int maxq=0;
    U minE=~U(0), argmin=0, minRigid=~U(0), minMargin=~U(0);
    explicit Search(int p,int digits):P(p),bound(1){
        for(int j=0;j<digits;j++)bound*=10;
        assert(bound<=U(1000000000000000ULL)*10000000000000000ULL);
    }
    // Can a deficient prefix with deficit d be extended by primes >= q?
    // Gap to saturation on adding slot u: newgap = u*gap - rhs,
    // rhs advances to (u-1)*rhs. rhs starts at 2n.
    bool possible(U n, U d, int q) const {
        U rhs=2*n;
        while(n*q<=bound){
            n*=q;
            if(d*q<rhs)return true;
            d=d*q-rhs;
            rhs*=q-1;
            q=next_slot(q);
        }
        return false;
    }
    void record(U n,U E,int q,U demand) {
        assert(E>U(q) && E>U(P)*P);
        hits++;
        maxq=max(q,maxq);
        minMargin=min(minMargin,E-q);
        if(E<minE){ minE=E;argmin=n; }
        if(demand<=(2*n-1)/E){
            rigid++;
            minRigid=min(minRigid,E);
        }
    }
    // Split next prime into immediate linear crossings and possible
    // deeper branches. Carry only n, deficit and max rigidity demand.
    void scan(U n,U d,int start,U prev) {
        ++nodes;
        U s=2*n-d;
        int j=start;
        assert(j<(int)primes.size());
        if(n!=1) {
            // A linear crossing occurs exactly when q*d <= s.
            U stop=min(s/d,bound/n);
            assert(stop<limit);
            while(j<(int)primes.size() && U(primes[j])<=stop){
                int q=primes[j++];
                record(n*q,s-q*d,q,max(prev,U(q)*(q+2)));
            }
            // The next branch requires q^2, even if the primes differ.
            if(j==(int)primes.size()) {
                assert(!possible(n,d,limit+1));return;
            }
        }
        for(;j<(int)primes.size();++j){
            int q=primes[j];
            if(n*q>bound/q || !possible(n,d,q))return;
            U m=n, gap=d, need=q+2;
            do {
                m*=q;
                need*=q;
                if(gap*q<=s) {
                    record(m,s-gap*q,q,max(prev,need));break;
                }
                gap=gap*q-s;
                if(m*q>bound)break;
                scan(m,gap,j+1,max(prev,need));
            } while(true);
            if(n==1)return;
        }
        assert(!possible(n,d,limit+1));
    }
    void run(){
        double t=double(clock())/CLOCKS_PER_SEC;
        scan(1,1,lower_bound(primes.begin(),primes.end(),P)-primes.begin(),0);
        cout<<"P "<<P<<" bound "<<show(bound)<<" nodes "<<nodes<<" crossings "<<hits<<" simultaneous "<<rigid<<" maxQ "<<maxq
            <<" minE "<<show(minE)<<" at "<<show(argmin)<<" min(E-Q) "<<show(minMargin)<<" minRigid "<<(rigid?show(minRigid):"none")
            <<" cpu "<<double(clock())/CLOCKS_PER_SEC-t<<endl;
    }
};
int main(){
    init();
    Search control(3,3);
    control.run();
    assert(control.hits==1 && control.argmin==945 && control.minE==30);
    Search(5,17).run();
    Search(7,31).run();
}
