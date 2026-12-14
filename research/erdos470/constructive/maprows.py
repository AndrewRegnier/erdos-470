from pathlib import Path
import subprocess
from concurrent.futures import ThreadPoolExecutor
rows=[(p,r,e) for p,r in [(11,19),(11,23),(13,19),(13,23),(17,19)] for e in (2,6)]+[(p,0,e) for p in (11,13,17,19,23,29,31) for e in ([2,22] if p in (11,23,29) else [2])]+[(13,19,18)]
def build(name):
 script=Path('buildbox.sh').read_text().replace('sevenbox.cpp',name+'.cpp').replace('/solver','/'+name)
 subprocess.run(['sh'],input=script.encode(),check=True)
def census(row):
 f=Path('maps')/('-'.join(map(str,row))+'.log')
 with f.open('w') as file:subprocess.run(['/tmp/r7build/maprows',*map(str,row)],stdout=file,check=True)
if __name__=='__main__':
 s=Path('mixed.cpp').read_text()
 s=s[:s.index('int main')].replace('int E;', 'int E; Z total=0,wide=0;').replace('for(Z q=next(l-1);','''if(k==2){Z width=h-l+1;total+=width;terms++;if(width>wide)wide=width;return;}
   for(Z q=next(l-1);''').replace('if(++nodes%5000000==0)stats("running");','if(++nodes%1000000==0)cout<<"partial "<<nodes<<" "<<terms<<" "<<total<<" "<<wide<<endl;')
 s+='''int main(int argc,char**argv){
 assert(argc==4);int p=stoi(argv[1]),r=stoi(argv[2]);E=stoi(argv[3]);
 if(r)dfs({{3,9,1},{7,7,1},{p,p,1},{r,r,1}});
 else dfs({{3,9,1},{5,25,2},{p,p,1}});
 cout<<"census "<<nodes<<" "<<terms<<" "<<total<<" "<<wide<<endl;
}
'''
 Path('maprows.cpp').write_text(s)
 build('maprows')
 Path('maps').mkdir(exist_ok=True)
 with ThreadPoolExecutor(5) as pool:list(pool.map(census,rows))
