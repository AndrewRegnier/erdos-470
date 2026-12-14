// Independent traversal, no parity-stride change, no determinant shortcut.
#include <gmpxx.h>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cassert>
#include <ctime>
using namespace std;using Z=mpz_class;unsigned long counts[4],widths[4];
int E;unsigned part,parts;unsigned long ticket=0;
using N=mpz_class;
using Row=vector<pair<N,N>>; // negative power = that magnitude or higher
using U=unsigned long;
U nodes=0,pairs=0,span=0;bool omit11;
vector<unsigned> primes;
void show(const char* tag){cout<<tag<<" "<<nodes<<" "<<pairs<<" "<<span<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;}
bool possible(N m,N s,N top,N bot,N p){
 N D=2*m-s,G=2*bot-top;
 if(D<=0)return false;
 if(G<=0)return true;
 N t=(top-1)/G;
 if(t>p&&s-t*D<=E)return true;
 ++t;
 return t>p&&D*t>s&&s+t*(s-D*t)<=E;
}
void search(Row f){
 if(++nodes%10000000==0)show("running");
 N M=1,S=1,F=1,Upp=1,Low=1;
 int k=7-f.size(),idx=-1;
 N cost;
 for(int i=f.size()-1;i>=0;i--){
  auto [p,x]=f[i];
  N w=abs(x),a=(p*w-1)/(p-1);
  M*=w;S*=a;
  if(x<0){
   Upp*=p;Low*=p-1;
   if(idx<0||p*w<cost){cost=p*w;idx=i;}
  }else{F*=a;Upp*=a;Low*=w;}
 }
 N d=2*M-S,g=2*Low-Upp;
 if(d<=0){assert(k||d!=-E);return;}
 if((omit11&&F%11==0)||E%gcd(2*M,F)!=0||(!k&&g>=0))return;
 if(idx>=0){
  auto &[p,x]=f[idx];
  N a=(1+p*x)/(1-p);
  if((omit11&&a%11==0)||E%gcd(2*M,F*a)!=0){x*=p;search(f);return;}
 }
 if(k&&g>0){
  N a=k==1?N((S-E+d-1)/d):N(S/d+1),b=(2*k*Low-1)/g;
  a=max(a,N(f.back().first+2));
  if(a>b)return;
  if(idx<0||b-a<(k==1?9:800)||cost>b*b*(k==2?N(b/2):N(24))){
   if(k==2){
    Z lft=a,rgt=b;
    int tier=(rgt>=8388608)+(rgt>=2147483648UL)+(rgt>=(Z(1)<<36));
    auto w=Z(rgt-lft+1).get_ui(); counts[tier]++;widths[tier]+=w;
    if(tier){
     cout<<lft<<" "<<rgt;
     for(auto [p,w]:f)cout<<" "<<p<<" "<<abs(w)<<" "<<(w<0);
     cout<<"\n";
    }
    return;
   }
   auto add=[&](N q){
    if(k==2){
     ++pairs;
     if((q%3==2||!possible(M*q,S*(q+1),Upp*(q+1),Low*q,q))&&
        !possible(M*q*q,S*(q*q+q+1),Upp*q,Low*(q-1),q))return;
    }
    f.emplace_back(q,-q);search(f);f.pop_back();
   };
   if(k==2&&b-a>100){
    using W=__uint128_t;
    constexpr W scale=W(1)<<32;
    assert(b<(N(1)<<32)&&E==2);
    auto radius=[](N m,N d){
     N i=m/d,part=((m%d)<<32)/d;
     return W(i.get_ui())*scale+part.get_ui();
    };
    W minR=radius(2*M,d),maxR=radius(2*Low,g)+1;
    U l=a.get_ui()|1,h=b.get_ui();
    span+=h-l+1;
    U cap=d>h?h:d.get_ui();
    auto trial=[&](U p){
     if(scale*p>maxR){
      bool keep=false;
      for(U i=0;i<2;i++){
       W numerator=maxR*(p-i),divisor=scale*(p+1-i)-maxR;
       if(divisor>~U(0)||maxR>~U(0)){keep=true;break;}
       double estimate=double(U(maxR))/double(U(divisor))*double(p-i);
       if(!(estimate>=0&&estimate<0x1p61)){keep=true;break;}
       W top=U(estimate);
       if((top+1)*divisor<=numerator){keep=true;break;}
       if(top<=p)continue;
       W den=scale*p-minR+(i?U(scale)/(p+1)+1:scale);
       W target=minR*(p-i),tolerance=cap>=p?3*scale:3*den/cap;
       if(target<=top*den+tolerance){keep=true;break;}
      }
      if(!keep)return;
     }
     add(N(p));
    };
    if(h<=primes.back()){
     for(auto i=lower_bound(primes.begin(),primes.end(),l);i!=primes.end()&&*i<=h;++i)trial(*i);
    }else for(U x=l;x<=h;x+=524288){
     U y=min(h,x+524287);
     vector<unsigned char> c((y-x)/2+1);
     for(U p:primes){
      if(p==2)continue;
      if(p*p>y)break;
      for(U j=max(p*p,((x+p-1)/p|1UL)*p);j<=y;j+=2*p)c[(j-x)/2]=1;
     }
     for(U i=0;i<c.size();i++)if(!c[i])trial(x+2*i);
    }
   }else if(b<=primes.back()){
    auto start=lower_bound(primes.begin(),primes.end(),a.get_ui());
    for(auto it=start;it!=primes.end()&&*it<=b;++it)add(N(*it));
   }else{
    for(N q=a;q<=b;q++)if(mpz_probab_prime_p(q.get_mpz_t(),15))add(q);
   }
   return;
  }
 }
 assert(idx>=0);
 auto &[p,x]=f[idx];
 x=-x;search(f);x*=-p;search(f);
}
int main(int argc,char**argv){ios::sync_with_stdio(false);cin.tie(nullptr);assert(argc==6);part=stoul(argv[4]);parts=stoul(argv[5]);assert(part<parts);int p=stoi(argv[1]),r=stoi(argv[2]);E=stoi(argv[3]);
 vector<bool> c(10000001);
 for(U i=2;i<c.size();i++)if(!c[i]){
  primes.push_back(i);
  for(U j=i*i;j<c.size();j+=i)c[j]=true;
 }
 omit11=E==22&&p>11;assert(p>=11&&(E==2||E==22));search({{3,-9},{5,-25},{p,-p}});
 for(int z=0;z<4;z++)cout<<"tier "<<z<<" "<<counts[z]<<" "<<widths[z]<<endl;
 cout<<"partition "<<part<<" "<<parts<<" "<<ticket<<endl;show("complete");
}
