#include <iostream>
#include <cassert>
#include <vector>
#include <fstream>
#include <algorithm>
#include <ctime>
using namespace std;
using L=unsigned long;
int main(int argc,char**argv){
 assert(argc==3);
 bool audit=atoi(argv[1]);
 ofstream out;
 if(!audit)out.open(argv[2],ios::binary|ios::out);
 ifstream in;
 if(audit)in.open(argv[2],ios::binary|ios::in);
 constexpr L N=1UL<<36;
 L limit=1UL<<18, count=0;
 vector<L> ps;
 if(audit){
  vector<bool> dead(limit);
  for(L i=3;i<limit;i+=2)if(!dead[i]){
   ps.push_back(i);
   for(L j=i*i;j<limit;j+=2*i)dead[j]=true;
  }
 }else{
  for(L x=3;x<limit;x+=2){
   bool yes=true;
   for(L p:ps){if(p*p>x)break;if(x%p==0){yes=false;break;}}
   if(yes)ps.push_back(x);
  }
 }
 L span=audit?1UL<<22:1UL<<21;
 vector<L> ptr=ps;
 for(auto &p:ptr)p=p*p;
 for(L x=0;x<N;x+=span){
  vector<L> word(span/128,~0UL);
  if(!x)word[0]&=~1UL;
  if(!audit){
   for(L i=0;i<ps.size()&&ps[i]*ps[i]<x+span;i++){
    L p=ps[i],j=ptr[i];
    for(;j<x+span;j+=2*p)word[(j-x)/128]&=~(1UL<<((j>>1)&63));
    ptr[i]=j;
   }
   out.write((char*)word.data(),span/16);assert(out);
  }else{
   vector<unsigned char> mark(span/2);
   for(L p:ps){
    if(p*p>=x+span)break;
    L j=max(p*p,((x+p-1)/p|1UL)*p);
    for(L k=(j-x-1)/2;k<span/2;k+=p)mark[k]=1;
   }
   in.read((char*)word.data(),span/16);assert(in);
   if(!x)mark[0]=1;
   for(L i=0;i<span/2;i++)assert(((word[i/64]>>(i%64))&1)==!mark[i]);
  }
  for(auto w:word)count+=__builtin_popcountl(w);
  if((x+span)%(1UL<<32)==0)cout<<x+span<<" "<<count<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 if(!audit){out.close();assert(out);}
 else assert(in.peek()==EOF);
 cout<<"complete "<<N<<" "<<count<<endl;
}
