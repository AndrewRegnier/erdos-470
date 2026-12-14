from maprows import *
def prepare(audit):
 name='a17' if audit else 'p17'
 s=Path('second19.cpp' if audit else 'nineteen.cpp').read_text()
 s=s.replace('520000001','10000001').replace('if(k==2&&ticket++%parts!=part)return;', '''if(k==2){
    Z lft=LOW,rgt=HIGH;
    int tier=(rgt>=8388608)+(rgt>=2147483648UL)+(rgt>=(Z(1)<<36));
    auto w=Z(rgt-lft+1).get_ui(); counts[tier]++;widths[tier]+=w;
    if(tier){
     cout<<lft<<" "<<rgt;
     EMIT
     cout<<"\\n";
    }
    return;
   }'''.replace('LOW','a' if audit else 'l').replace('HIGH','b' if audit else 'h').replace('EMIT','for(auto [p,w]:f)cout<<" "<<p<<" "<<abs(w)<<" "<<(w<0);' if audit else 'for(auto [p,w,j]:f)cout<<" "<<p<<" "<<w<<" "<<j;'))
 s=s.replace('using namespace std;','using namespace std;using Z=mpz_class;unsigned long counts[4],widths[4];').replace(' cout<<"partition "',' for(int z=0;z<4;z++)cout<<"tier "<<z<<" "<<counts[z]<<" "<<widths[z]<<endl;\n cout<<"partition "')
 s=s.replace('int main(int argc,char**argv){','int main(int argc,char**argv){ios::sync_with_stdio(false);cin.tie(nullptr);')
 # All k=2 positions are emitted before enumeration. No change to the exponent stride.
 Path(name+'.cpp').write_text(s)
 build(name)
 with open('last17/'+name+'.txt','x') as f:subprocess.run(['/tmp/r7build/'+name,'17','0','2','0','1'],stdout=f,check=True)
with ThreadPoolExecutor(2) as pool:list(pool.map(prepare,[False,True]))
