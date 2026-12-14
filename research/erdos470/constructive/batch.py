from maprows import rows,build,Path,subprocess,ThreadPoolExecutor
from time import monotonic
def generate():
 s=Path("mixed.cpp").read_text()
 s=s[:s.index('int main')].replace('int E;', '''int E;
L locked;
bool reachable(const Box& f,const Z& n,const Z& F){
 unsigned bits=min(10UL,mpz_scan1(F.get_mpz_t(),0));
 if(bits<3)return true;
 unsigned mask=(1U<<(bits-1))-1, residues[512],count=1;
 bool used[512]={};
 residues[0]=n.get_ui()&mask;used[residues[0]]=true;
 unsigned want=(-E/2)&mask;
 if(used[want])return true;
 for(const auto &r:f)if(r.step){
  unsigned p=r.p.get_ui()&mask;
  if(r.step==2)p=p*p&mask;
  for(unsigned i=0;i<count;i++){
   unsigned x=residues[i]*p&mask;
   if(x==want)return true;
   if(!used[x]){used[x]=true;residues[count++]=x;}
  }
 }
 return false;
}
''').replace(' if(!k&&opens==1){',' if(!k&&!reachable(f,n,F)){locked++;return;}\n if(!k&&opens==1){')
 s+='''int main(int argc,char**argv){
 assert(argc==4);int p=stoi(argv[1]),r=stoi(argv[2]);E=stoi(argv[3]);
 assert(r>=19&&(E==2||E==6||E==18));
 dfs({{3,9,1},{7,7,1},{p,p,1},{r,r,1}});
 cout<<"lock rejects "<<locked<<endl;
 stats("complete");
}
'''
 Path("batch.cpp").write_text(s)
 t=Path('replay6.cpp').read_text().replace('using N=', 'int E;\nusing N=').replace('<=6','<=E').replace('!=-6','!=-E').replace('if(6%','if(E%').replace('S-6+d','S-E+d').replace('int main(){','int main(int argc,char**argv){assert(argc==4);int p=stoi(argv[1]),r=stoi(argv[2]);E=stoi(argv[3]);').replace('{11,-11},{29,-29}','{p,-p},{r,-r}')
 Path('auditbatch.cpp').write_text(t)
def run(job):
 name,row=job
 log=Path('maps')/(name+'-'+'-'.join(map(str,row))+'.log')
 with log.open('w') as f:subprocess.run(['/tmp/r7build/'+name,*map(str,row)],stdout=f,check=True)
 assert log.read_text().splitlines()[-1].startswith('complete')
 print(name,row,log.read_text().strip().splitlines()[-1],flush=True)
if __name__=='__main__':
 generate()
 for name in ('batch','auditbatch'):build(name)
 jobs=[(name,row) for row in rows[:10] if row[:2]!=(13,19) for name in ('batch','auditbatch')]
 with ThreadPoolExecutor(6) as pool:list(pool.map(run,jobs))
