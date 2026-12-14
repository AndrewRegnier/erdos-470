#include <gmpxx.h>
#include <vector>
#include <map>
#include <set>
#include <iostream>
#include <algorithm>
#include <cassert>
#include <ctime>
using namespace std;
using Z=mpz_class;
using L=unsigned long;
Z power(Z q,L a){Z w;mpz_pow_ui(w.get_mpz_t(),q.get_mpz_t(),a);return w;}
bool prime(const Z&q){return mpz_probab_prime_p(q.get_mpz_t(),12);}
int P,E;
Z test,bad=1;
set<pair<L,L>> roots;
map<pair<L,L>,bool> cache;
bool local(const Z&q,L a,const Z&h){
 bool save=q<1000000;
 pair<L,L> key(q.get_ui(),a);
 if(save){auto it=cache.find(key);if(it!=cache.end())return it->second;}
 bool ok=(!save||!roots.count(key))&&mpz_jacobi(test.get_mpz_t(),h.get_mpz_t())==1&&gcd(h,bad)==1;
 for(L j=3;ok&&j<=(a+1)/j;j+=2)if((a+1)%j==0)
  for(L b:{j,(a+1)/j})if(!local(q,b-1,(power(q,b)-1)/(q-1)))ok=false;
 if(save)cache[key]=ok;
 return ok;
}
struct Slot{Z q,w; L a; bool open;};
using Box=vector<Slot>;
L boxes[5]={},scans,span,trials,largest,reused,exact;
void stats(const char* tag){
 cout<<tag<<" "<<P<<" "<<E<<" sec "<<clock()/double(CLOCKS_PER_SEC)<<" nodes";
 for(auto x:boxes)cout<<" "<<x;
 cout<<" span "<<span<<" scans "<<scans<<" max "<<largest<<" trials "<<trials<<" reused "<<reused<<" terminal "<<exact<<endl;
}
vector<unsigned> primes;
L upto=2;
void extend(L end){
 if(upto>=end)return;
 if(upto<1000){for(L i=2;i<=1000;++i)if(prime(Z(i)))primes.push_back(i);upto=1000;}
 while(upto<end){
  L lo=upto+1,hi=min({end,upto+2000000,upto*upto});
  vector<char> mark(hi-lo+1);
  for(L p:primes){
   if(p*p>hi)break;
   for(L j=max(p*p,(lo+p-1)/p*p);j<=hi;j+=p)mark[j-lo]=1;
  }
  for(L i=lo;i<=hi;i++)if(!mark[i-lo])primes.push_back(i);
  upto=hi;
 }
}
map<pair<Z,Z>,vector<L>> memo;
using W=__uint128_t;
W convert(Z x){assert(x>=0 && x<(Z(1)<<128));return W(Z(x>>64).get_ui())<<64|x.get_ui();}
const vector<L>& screen(Z n,Z d,Z v,Z gap){
 // round both radii out to a common dyadic mesh
 Z top=(2*v-1)/gap+1;
 L bits=mpz_sizeinbase(top.get_mpz_t(),2);
 assert(bits<=39);
 Z scale=Z(1)<<bits,aa=2*n*scale/d,bb=(2*v*scale-1)/gap+1;
 auto [it,fresh]=memo.try_emplace(make_pair(aa,bb));
 auto &out=it->second;
 if(!fresh){reused++;return out;}
 L l=Z(aa/scale).get_ui(),h=Z(2*bb/scale).get_ui();
 span+=h-l+1;scans++;
 if(h>largest){largest=h;if(h>100000000)stats("range");}
 W A=convert(aa),B=convert(bb),unit=W(1)<<bits;
 auto testq=[&](L q){
   W Q=W(q)*unit;
   if(Q>B){
    W r=B*(q-1)/(Q-B);
    if(r<=q)return;
    W den=Q-A+(unit+q-1)/q;
    W lhs=A*(q-1);
    if(r<=(~W(0))/den && lhs>r*den+den*(1+E)/q && r*den<=~W(0)-den*(1+E)/q)return;
   }
   out.push_back(q);
 };
 L end=min(h,300000000UL);
 extend(end);
 for(auto i=lower_bound(primes.begin(),primes.end(),l);i!=primes.end()&&*i<=end;i++)testq(*i);
 for(L start=max(l,end+1);start<=h;start+=1000000){
  L stop=min(start+999999,h);vector<char> mark(stop-start+1);
  for(L p:primes){if(p*p>stop)break;for(L j=(start+p-1)/p*p;j<=stop;j+=p)mark[j-start]=1;}
  for(L i=start;i<=stop;i++)if(!mark[i-start])testq(i);
 }
 return out;
}
void terminal(Z m,Z s,Z u){
 exact++;
 Z A=(2*m-s)*u-2*m,cap;
 assert(A!=0);
 if(A>0){Z v=(s*u+A-1)/A;cap=s*v+(u-1)*(v-1)*(2*m*s+s*u*v*E);}
 else cap=(s-1)/(-A);
 for(Z x=u*u;x<=cap;x*=u*u){
  Z S=s*((u*x-1)/(u-1)),D=2*m*x-S;
  if(D<=0)break;
  Z v=S/D+1;
  if(v<=u||(S-E)%v!=0)continue;
  Z den=S-D*(v-1);
  if(den<=0)continue;
  Z z=S+E*(v-1);
  if(z%den!=0||!prime(v))continue;
  Z y=z/den;
  if(y<v*v)continue;
  while(y%(v*v)==0)y/=v*v;
  if(y==1){cerr<<"candidate "<<m<<" "<<x<<" "<<v<<endl;abort();}
 }
}
void dfs(Box f){
 int k=7-f.size(),idx=-1;Z n=1,s=1,u=1,v=1,base=1,least=0,fixed=1;
 if(++boxes[k]%1000000==0)stats("progress");
 for(auto &r:f)base*=r.q;
 for(int i=0;i<f.size();++i){
  auto &[q,w,a,o]=f[i];Z h;
  for(int j=0;;++j){
   h=(q*w-1)/(q-1);
   if(o&&j==6)break;
   if(local(q,a,h)&&gcd(h,base)==1)break;
   if(!o)return;
   w*=q*q;a+=2;
  }
  if(o){if(idx<0||q*w<least){least=q*w;idx=i;}u*=q;v*=q-1;}
  else{fixed*=h;u*=h;v*=w;}
  n*=w;s*=h;
 }
 Z d=2*n-s,gap=2*v-u;
 if(d<=0){if(!k&&-d==E){cerr<<"candidate "<<n<<endl;abort();}return;}
 if(!k&&gap>=0)return;
 if(k&&gap>0){
  Z lo=max(Z(f.back().q+1),Z(s/d+1)),hi=1+(k*u-1)/gap;
  if(hi<lo||(k==1&&s+hi*(s-d*hi)>E))return;
  if(idx<0||hi-lo<=(k==1?6:k==2?48:30000)||least>power(hi,k==2?3:2)){
   auto visit=[&](Z q){
    if(fixed%q==0)return;
    if(k==1&&s+q*(s-d*q)>E)return;
    if(k==2){
     trials++;
     Z S=s*(q*q+q+1),D=2*n*q*q-S,b=gap*q-2*v;
     if(D<=0)return;
     if(b>0){
      Z t=(2*v*(q-1)-1)/b;
      if(t<=q||D*t<=S||S+t*(S-D*t)>E)return;
      Z low=S/D+1;
      if(t-low<12){bool any=false;for(Z z=low;z<=t;z++)if(prime(z)){any=true;break;}if(!any)return;}
     }
     if(idx<0){terminal(n,s,q);return;}
    }
    f.push_back({q,q*q,2,true});dfs(f);f.pop_back();
   };
   if(k==2&&hi-lo>48){
    for(L q:screen(n,d,v,gap))if(q>=lo&&q<=hi)visit(q);
   }else{
    for(Z q=lo+(lo%2==0);q<=hi;q+=2)if(prime(q))visit(q);
   }
   return;
  }
 }
 assert(idx>=0);
 auto &r=f[idx];r.open=false;dfs(f);r.open=true;r.a+=2;r.w*=r.q*r.q;dfs(f);
}
int main(int argc,char**argv){
 assert(argc==3);P=stoi(argv[1]);E=stoi(argv[2]);test=-2*E;
 assert((P==11&&E==7)||((P==17||P==19)&&(E==7||E==11)));
 L q,a,e;Z l;
 while(cin>>q>>a>>e>>l)if(e==E){
  Z h=(power(q,a+1)-1)/(q-1);
  assert(l>1&&l%2==1&&h%l==0&&mpz_jacobi(test.get_mpz_t(),l.get_mpz_t())!=1);
  roots.emplace(q,a);
 }
 extend(1000);
 for(Z p:primes)if(p>2&&mpz_jacobi(test.get_mpz_t(),p.get_mpz_t())!=1)bad*=p;
 L x=P==11?2:E==7?12:16,y=E==7?10:2,z=P==11?10:P==17?2:E==7?4:6;
 dfs({{3,power(3,x),x,P!=11},{5,power(5,y),y,true},{P,power(P,z),z,true}});
 stats("complete");
}
