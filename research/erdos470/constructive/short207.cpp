#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
using namespace std;
using I=long long;
bool prime(I n){
 if(n<3||!(n&1))return false;
 for(I d=3;d*d<=n;d+=2)if(n%d==0)return false;
 return true;
}
int main(){
 const int M=100000000,B=1<<16;
 vector<int> ps;
 for(int p=3;p*p<=M;p+=2)if(prime(p))ps.push_back(p);
 I count=0,off=0,multi=0,hits=0,missing=0,half=0,ab=0,pole=0;
 for(I lo=1;lo<M;lo+=2*B){
    vector<I> s(B,1),w(B);
    for(int i=0;i<B;i++)w[i]=lo+2*i;
    for(I p:ps){
        if(p*p>lo+2*B)break;
        I x=(lo+p-1)/p*p;if(x%2==0)x+=p;
        for(int i=(x-lo)/2;i<B;i+=p){
            I r=1;
            do{w[i]/=p;r=r*p+1;}while(w[i]%p==0);
            s[i]*=r;
        }
    }
    for(int i=0;i<B&&lo+2*i<=M;i++){
      I c=lo+2*i,S=s[i]*(w[i]>1?w[i]+1:1),d=2*c-S;
      if(c==1||d<=0||S<=3*d)continue;
      I f=S/d,hi=(S-1)/d,l=S/(d+1)+1;
      if(l>hi)continue;
      ++ab;
      vector<I> ds={1};
      I y=c;
      for(I p:ps){
        if(p*p>y)break;
        int n=ds.size();I z=1;
        while(y%p==0){z*=p;y/=p;for(int j=0;j<n;j++)ds.push_back(ds[j]*z);}
      }
      if(y>1){int n=ds.size();for(int j=0;j<n;j++)ds.push_back(ds[j]*y);}
      sort(ds.begin(),ds.end()); I H=0,R=0;
      for(I t:ds)if(t<c){H=max(H,t-R);R+=t;}
      assert(R+c==S);
      if(2*H>d){printf("HALF %lld\n",c);++half;}
      if(H>d)continue;
      int successes=0;
      for(I a=l;a<=hi;a++){
        if(!prime(a)||c%a==0)continue;
        I E=S-a*d;
        assert(0<E&&E<a&&E<R);
        ++count;off+=a!=f;
        if(a<f&&S%d&&prime(f)&&c%f){if(!pole)printf("off and floor prime C %lld A %lld q %lld E %lld\n",c,a,f,E);++pole;}
        vector<char> v(E+1);v[0]=1;
        for(I t:ds)if(t<=E){
           for(I k=E;k>=t;k--)v[k]|=v[k-t];
           if(v[E])break;
        }
        if(!v[E]){printf("WEIRD %lld %lld E %lld\n",c,a,E);++hits;}
        if(++successes==2)++multi;
      }
    }
 }
 printf("M %d interval %lld trials %lld off %lld multi %lld half %lld pole %lld hits %lld\n",M,ab,count,off,multi,half,pole,hits);
}
