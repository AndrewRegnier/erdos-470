from maprows import build,Path,subprocess
src=Path('maprows.cpp').read_text()
body=r'''
// Odd q,v > 19, all positive exponents. Codes 0 = linear, 1 = even,
// 2 = odd >= 3. For each modulus, enumerate local (power,sum) cycles.
#include <set>
#include <array>
struct Mod{
 int m;
 unsigned masks[65][65]{};
 unsigned orbit[65][3][65][65]{};
 Mod(int z):m(z){
  set<pair<int,int>> all[3];
  for(int p=1;p<m;++p)if(std::gcd(p,m)==1){
   int w=1,h=1;
   for(int a=1;;a++){
    w=w*p%m;h=(h+w)%m;
    int i=a==1?0:a%2?2:1;
    if(orbit[p][i][w][h])break;
    orbit[p][i][w][h]=1;all[i].insert({w,h});
   }
  }
  unsigned tails[65][65]={};
  for(int i=0;i<3;i++)for(int j=i;j<3;j++)
   for(auto [w,h]:all[i])for(auto [x,y]:all[j])tails[w*x%m][h*y%m]|=1u<<(3*i+j);
  for(int n=0;n<m;n++)for(int s=0;s<m;s++)
   for(int w=0;w<m;w++)for(int h=0;h<m;h++)
    if(tails[w][h]&&(s*h-2*n*w-18)%m==0)masks[n][s]|=tails[w][h];
 }
 unsigned test(const Box& f){
  
  vector<pair<int,int>> states={{1,1}};
  for(const auto& r:f){
   int p=r.p.get_ui()%m;
   Z sum=(r.w*r.p-1)/(r.p-1);
   int w=mpz_fdiv_ui(r.w.get_mpz_t(),m),h=mpz_fdiv_ui(sum.get_mpz_t(),m);
   int x=w,y=h;
   vector<pair<int,int>> fresh;
   bool used[65][65]={},seen[65][65]={};
   do{seen[x][y]=true;
    for(auto [a,b]:states)if(!used[a*x%m][b*y%m]){
     used[a*x%m][b*y%m]=true;fresh.emplace_back(a*x%m,b*y%m);
    }
    if(!r.step)break;
    for(int a=0;a<r.step;++a){x=x*p%m;y=(y+x)%m;}
   }while(!seen[x][y]);
   states.swap(fresh);
  }
  unsigned ok=0;
  for(auto [a,b]:states)ok|=masks[a][b];
  return ok;
 }
};
vector<Mod*> mods;
Z survived[6][10];
void measure(const Box& f,Z width){
 unsigned mask=~0u;
 for(int i=0;i<mods.size();i++){
  mask&=mods[i]->test(f);
  if(mask)survived[i][9]+=width;
  for(int j=0;j<9;j++)if((mask>>j)&1)survived[i][j]+=width;
 }
}
'''
src=src.replace('void dfs(Box f)', '#include <numeric>\n'+body+'\nvoid dfs(Box f)').replace('total+=width;', 'measure(f,width);total+=width;')
src=src.replace('if(r)dfs','assert(p==13&&r==19&&E==18);for(int m:{64,27,7,13,19})mods.push_back(new Mod(m));if(r)dfs')
src=src.replace('cout<<"census "', 'for(int i=0;i<mods.size();i++){cout<<mods[i]->m; for(int j:{0,1,2,4,5,8,9})cout<<" "<<survived[i][j];cout<<endl;}cout<<"census "')
Path('parityspan.cpp').write_text(src)
build('parityspan')
subprocess.run(['/tmp/r7build/parityspan','13','19','18'],check=True)
