from maprows import *
from math import prod
from fractions import Fraction
import sys
rows=[]
for line in Path('phase2/tr-2.log').read_text().splitlines():
 if not line[0].isdigit():continue
 w,l,h,*v=map(int,line.split())
 f=list(zip(v[::3],v[1::3],v[2::3]))
 n=prod(v[1::3]);s=prod((p*x-1)//(p-1) for p,x,j in f)
 V=prod(p-1 if j else x for p,x,j in f);U=prod(p if j else (p*x-1)//(p-1) for p,x,j in f)
 a=2*n*(1<<32)//(2*n-s);b=2*V*(1<<32)//(2*V-U)+1
 rows.append((l,h,a>>32,a%(1<<32),b>>32,b%(1<<32),max(3,3+2*h//(2*n-s))))
print(len(rows),max(x[1] for x in rows),max(x[-1] for x in rows),flush=True)
for name in ['bigmain618','bigcheck618']:
 s=Path(name+'.cpp').read_text().split('void read()')[0]
 s=s[:s.index('void confirm')]+'''void confirm(L q){++candidates;}
'''+s[s.index('constexpr',s.index('void confirm')):]
 if name=='bigmain618':s=''.join([s[:s.index('constexpr U unit')],'using I=long;\n',s[s.index('constexpr U unit'):]])
 s=s.replace('1UL<<42','1UL<<32').replace('L(1)<<44','L(1)<<32').replace('10000','70000').replace('b=700000000','b=3000000000').replace('q%7==6||q%13==12||q%19==18','q%3!=1||q%5==4||q%17==16').replace('unit>>(63-__builtin_clzl(q))','unit/q+1')
 s=s.replace('((den+2*unit)>>(64+__builtin_clzl(y+1)))==0','y<(1UL<<47)').replace('1UL<<44','1UL<<47')
 start=s.index('void run()')
 end=s.index('ceilB=U(',start) if name=='bigmain618' else s.index('  L beta=',start)
 s=s[:start]+'''void run(W al,W be,L sl){
 slack=sl;
 '''+('lo=l;hi=h;A=al;B=be;' if name=='bigmain618' else 'low=al;high=be;')+s[end:]
 start=s.index('  for(U l=lo|1;') if name=='bigmain618' else s.index('  for(L from=l|1;')
 end=s.index('  for(U x=cut;') if name=='bigmain618' else s.index('  for(L x=cutoff;')
 s=s[:start]+s[end:]
 s=s.replace('x+=L;', 'x+=max(1UL,(x-ceilB)/root)*stride;').replace('x+=n;', 'x+=max(1UL,(x-beta)/b)*stride;')
 s=s.replace('struct Search{','L stride;struct Search{')
 s+='''void forecast(L z){
 stride=z;
 L a,b,c,d,e;while(cin>>l>>h>>a>>b>>c>>d>>e){
 Search x;x.run((W(a)<<32)+b,(W(c)<<32)+d,e);++rows;
 }
 cout<<rows<<" "<<stride<<" "<<blocks<<" "<<points<<" "<<candidates<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 }
 int main(int argc,char** argv){layer::forecast(stoul(argv[1]));}
 '''
 dest='forecast'+name
 Path(dest+'.cpp').write_text(s)
 build(dest)
 with open('sector/'+dest+'.sample','x') as out:subprocess.run(['/tmp/r7build/'+dest,'32768'],input=''.join(' '.join(map(str,r))+'\n' for r in rows).encode(),stdout=out,check=True)
