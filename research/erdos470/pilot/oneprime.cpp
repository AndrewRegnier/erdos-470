// Exhaust k=a/2 in the quotient-one branch of odd almost-perfect m.
// The code uses z for q modulo r and P for q^a.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
const int R=2003;
struct Rule { int d=0; vector<unsigned char> ok; };
vector<vector<Rule>> table(R+1);
vector<int> periods{8,24,120,360,2520,5040,55440,720720};
struct Index { int r,z; };
vector<vector<Index>> stages;
Rule build(int r,int z) {
    vector<bool> sq(r);
    for(int i=0;i<r;i++)sq[2*i*i%r]=true;
    vector<unsigned char> ok;
    // state S=1+...+p^(2k-1), P=p^(2k); k starts at 0.
    int S=0,P=1;
    do {
        ok.push_back(sq[(S+P+z)%r]);
        S=(S+P*(1+z))%r; P=P*z%r*z%r;
    } while(S||P!=1);
    return {int(ok.size()),ok};
}
int power(int z,int k,int r) {
    int v=1;
    for(;k;k/=2,z=z*z%r)if(k&1)v=v*z%r;
    return v;
}
// Verify every cyclic mask by a separate geometric quotient, including
// one full wrap. At 16 the odd residue z has no inverse for z-1.
void verify(int r,int z,const Rule& t){
    vector<bool> sq(r);
    for(int i=0;i<r;i++)sq[(2*i*i+r-z)%r]=true;
    int inv=r!=16&&z!=1?power(z-1,r-2,r):0;
    for(int k=0;k<=t.d;k++){
        int s=0;
        if(r==16)for(int j=0;j<2*k;j++)s=(s+power(z,j,r))%r;
        else if(z==1)s=2*k%r;
        else s=(power(z,2*k,r)+r-1)*inv%r;
        assert(t.ok[k%t.d]==sq[(s+power(z,2*k,r))%r]);
        if(k==t.d)assert(!s&&power(z,2*k,r)==1);
    }
}
int main(int argc,char**argv) {
    int N=argc>1?atoi(argv[1]):100000;
    vector<bool> isprime(max(N,R)+1,true);
    for(int i=2;i*i<int(isprime.size());i++)if(isprime[i])
        for(int j=i*i;j<int(isprime.size());j+=i)isprime[j]=false;
    stages.resize(periods.size());
    for(int r=3;r<=R;r++)if(isprime[r]||r==16) {
        table[r].resize(r);
        for(int z=1;z<r;z+=(r==16?2:1)){
            auto t=build(r,z);
            if(find(t.ok.begin(),t.ok.end(),0)==t.ok.end()) continue;
            for(int j=0;j<int(periods.size());j++)if(periods[j]%t.d==0){
                verify(r,z,t);
                stages[j].push_back({r,z});
                table[r][z]=std::move(t);break;
            }
        }
    }
    vector<vector<int>> rs(stages.size());
    for(int j=0;j<int(stages.size());j++)
        for(auto x:stages[j])if(rs[j].empty()||rs[j].back()!=x.r)rs[j].push_back(x.r);
    vector<int> active,expanded,counts(stages.size()+1);
    for(int p=3;p<=N;p+=2)if(isprime[p]&&(p%24==1)){
        active.assign(1,0);
        int last=1,j=0;
        for(;j<int(periods.size());j++){
            assert(periods[j]%last==0);
            expanded.clear();
            for(int i=0;i<periods[j];i+=last)
                for(int a:active)expanded.push_back(i+a);
            active.swap(expanded);
            for(int r:rs[j]){
                auto& t=table[r][p%r];
                if(!t.d||periods[j]%t.d||(j&&last%t.d==0))continue;
                active.erase(remove_if(active.begin(),active.end(),[&](int k){return !t.ok[k%t.d];}),active.end());
                if(active.empty())break;
            }
            if(active.empty())break;
            last=periods[j];
        }
        counts[j]++;
        if(!active.empty())cout<<p<<' '<<active.size()<<' '<<active[0]<<' '<<(active.size()>1?active[1]:periods.back())<<endl;
    }
    for(auto c:counts)cerr<<c<<" ";
    cerr<<endl;
    return 0;
}
