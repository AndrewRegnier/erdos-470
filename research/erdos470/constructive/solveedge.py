from maprows import Path,build,subprocess
from flint import fmpz
from math import prod
src=Path('checkfive.cpp').read_text().split('int main(')[0]+'''
int main(){
 E=2;omit11=false;primes.push_back(2);
 Row f;N p,x;
 while(cin>>p>>x){
  f.emplace_back(p,x);
  if(f.size()==6){search(f);show("finished edge");f.clear();}
 }
 assert(f.empty());
}
'''
Path('solveedge.cpp').write_text(src)
build('solveedge')
for line in open('phase2/exceptions-2'):
 w,l,h,*v=map(int,line.split());f=list(zip(v[::3],v[1::3],v[2::3]))
 U=prod(p if j else (p*x-1)//(p-1) for p,x,j in f);V=prod(p-1 if j else x for p,x,j in f)
 for q in range(l|1,2*V//(2*V-U)+1,2):
  if fmpz(q).is_prime():
   print('checking',q,flush=True)
   inp=''.join(f'{p} {-x if j else x}\n' for p,x,j in f+[(q,q,1)])
   subprocess.run(['/tmp/r7build/solveedge'],input=inp.encode(),check=True)
