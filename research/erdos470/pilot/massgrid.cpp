// Approximate the conditional upper bound from above. Integer arithmetic only.
#include <algorithm>
#include <cstdint>
#include <vector>
using I=int64_t;
using W=__int128;
constexpr I U=1000000000000LL;
I up(W a,I b){return I((a+b-1)/b);}
I mul(I a,I b){return up(W(a)*b,U);}
I moment(I z,I p,I mu){
    I c=U;
    for(int j=0;j<24;j++){
        I d=p-j*z;
        if(d<=0||W(d)*U<=W(mu)*p*z)break;
        c=up(W(c)*mu*p*z,d*U);
    }
    return c;
}
extern "C" void grid(int N,int K,const I *g,const I *mass,const I *mu,I *F){
    auto get=[&](int k,I z,I t,int j)->I{
        if(t<=0||z>t*g[N-1])return U;
        int h=std::lower_bound(g,g+N,up(z,t))-g;
        return F[(std::max(0,k)*N+h)*N+j];
    };
    for(int k=0;k<=K;k++){
        for(int h=0;h<N;h++){
            const I l=h?g[h-1]:1,z=g[h];
            I cost=0;
            for(int j=N-1;j>=0;j--){
                I a=g[j],b=(j==N-1?a:g[j+1]-1);
                if(j==N-1)cost=moment(z,a,mu[j]);
                else if(mass[j] && !(b<=l-1 && W(b)<=(W(1)<<k))){
                    I w=mass[j];
                    if(k==0)cost=U;
                    else {
                        I value=0; W power=1;
                        for(int e=1;w>1;e++){
                            power=std::min(power*b,W(1)<<(k+1));
                            int r=k;
                            while(r>0 && power>(W(1)<<(k-r)))--r;
                            I x=(e==1)?get(r,z*a,a+1-z,j):get(r,z*(a-1),a-z,j);
                            if(x==U){value+=w;w=0;break;}
                            value+=mul(w,x);
                            w=up(w,a);
                        }
                        cost=std::min(U,cost+value+w);
                    }
                }
                cost=std::min(cost,moment(z,a,mu[j]));
                I *cell=F+(k*N+h)*N+j;
                *cell=h?std::max(cost,cell[-N]):cost;
            }
        }
    }
}
