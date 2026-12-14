// S has length 2k+(E mod 2). Test J*S-Ep=2x^2.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
int E,J;
const int R=1201;
struct Rule { int d=0; vector<unsigned char> ok; };
vector<vector<Rule>> table(R+1);
vector<int> periods{8,24,120,360,2520,5040,55440,720720};
struct Index { int r,z; };
vector<vector<Index>> stages;
Rule build(int r,int z) {
    vector<bool> sq(r);
    for(int i=0;i<r;i++)if(r!=16 || i%2)sq[2*i*i%r]=true;
    vector<unsigned char> ok;
    // state S=1+...+p^(2k-1), P=p^(2k); k starts at 0.
    int S=0,P=1;
    do {
        ok.push_back(sq[(J*(S+(E%2)*P)+E*(r-z))%r]);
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
    for(int i=0;i<r;i++)if(r!=16 || i%2)sq[(2*i*i+E*z)%r]=true;
    int inv=r!=16&&z!=1?power(z-1,r-2,r):0;
    for(int k=0;k<=t.d;k++){
        int s=0;
        if(r==16)for(int j=0;j<2*k;j++)s=(s+power(z,j,r))%r;
        else if(z==1)s=2*k%r;
        else s=(power(z,2*k,r)+r-1)*inv%r;
        assert(t.ok[k%t.d]==sq[J*(s+(E%2)*power(z,2*k,r))%r]);
        if(k==t.d)assert(!s&&power(z,2*k,r)==1);
    }
}
int main(int argc,char**argv) {
    assert(argc==4); J=atoi(argv[3]); assert(J>0&&J<=2001); E=atoi(argv[2]);assert(E>=1&&E<=26);
    int N=atoi(argv[1]); assert(N>=3&&N<=1000000000);
    vector<bool> isprime(max(N,R)+1,true);
    for(int i=2;1LL*i*i<int(isprime.size());i++)if(isprime[i])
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
    for(int p=3;p<=N;p+=2)if(isprime[p]&&J%p!=0){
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
        if(!active.empty())cout<<E<<' '<<J<<' '<<p<<' '<<active.size()<<' '<<active[0]<<' '<<active.back()<<endl;
    }
    cerr<<E<<" "<<J<<" "; for(auto c:counts)cerr<<c<<" ";
    cerr<<endl;
    return counts.back()!=0;
}
