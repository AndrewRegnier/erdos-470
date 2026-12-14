from maprows import *
s=Path('relaxed.cpp').read_text().replace('146952546135759UL','11763938035394181UL').replace('293904846080000UL','23527857267076800UL')
s=s.replace('b<=23','b<=20').replace('if((b%2&&q%3==2)||(q%3==1&&b%3==2))continue;','')
s=s.replace('if((H-2)%D==0&&H-2>D*q)', 'for(int E:{6,18})if((H-E)%D==0&&H-E>D*q)').replace('Z((H-2)/D)','Z((H-E)/D)')
s=s.replace('if((H-2)%v!=0)continue;', 'for(int E:{6,18}){if((H-E)%v!=0)continue;').replace('y=H+2*(v-1);','y=H+E*(v-1);').replace('if(y==1){cerr','if(y==1){cerr').replace('<<v<<endl;abort();}', '<<v<<endl;abort();}}')
s=s.replace('q%3!=1||','').replace('gcd(n,s)!=1','18%gcd(n,s)!=0').replace('<<38','<<39').replace('slack=3+Z(2*hi/d)','slack=19+Z(18*hi/d)').replace('600000','800000').replace('1193806&&t<1196000','1251247&&t==1251247')
s=s.replace('for(U a=1;a<=5;a++){','U a;cin>>a;{').replace('a==5?32:a','a==5?37:a')
Path('audit618.cpp').write_text(s)
build('audit618')
def run(a):
 with Path(f'phase2/audit618-{a}.log').open('x') as out:
  subprocess.run(['/tmp/r7build/audit618'],input=f'1251247 {a}\n'.encode(),stdout=out,check=True)
with ThreadPoolExecutor(4) as pool:list(pool.map(run,[1,3,4,5]))
