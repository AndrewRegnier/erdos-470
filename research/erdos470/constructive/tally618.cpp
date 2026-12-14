#include <iostream>
#include <sstream>
#include <string>
using namespace std;
using L=unsigned long;
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);
 string s;L x[64]={},y[64]={},z[64]={},n=0,top=0;
 while(getline(cin,s))if(isdigit(s[0])){
 const char* a=s.c_str();char* t;L l=strtoul(a,&t,10),h=strtoul(t,&t,10);
 L b=63-__builtin_clzl(h);x[b]++;y[b]+=h-l+1;z[b]=max(z[b],h-l+1);n+=h-l+1;top=max(h,top);}
 for(int i=0;i<64;++i)if(x[i])cout<<i<<" "<<x[i]<<" "<<y[i]<<" "<<z[i]<<endl;
 cout<<"total "<<n<<" "<<top<<endl;
}
