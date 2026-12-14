from maprows import *
s=Path('outside.cpp').read_text().replace('outside.hpp','sector.hpp')
s=s.replace('!reachable(f,n,F)','false').replace('assert(E==2);','assert(E==18);').replace('(E==2||E==22)','E==18')
s=s.replace('if((S-E)%D==0){','for(int E:{6,18}){if((S-E)%D==0){').replace('hit(m,x,num/den);','hit(m,x,num/den);}').replace('if(!k&&-d==E)','if(!k&&(-d==E||-d==6))').replace('Z a=F+E*(q-1)','for(int E:{6,18}){Z a=F+E*(q-1)').replace('hit(n,x,1);','hit(n,x,1);}')
s=s.replace('if(k==2&&!f[0].step'+s.split('if(k==2&&!f[0].step')[1].split('\n')[0],'''if(k==2){cout<<l<<" "<<h;for(auto [p,w,j]:f)cout<<" "<<p<<" "<<w<<" "<<j;cout<<"\\n";return;}''')
t=Path('outcheck.cpp').read_text().replace('assert(k||d!=-E)','assert(k||(d!=-E&&d!=-6))').replace('assert(E==2);','assert(E==18);').replace('(E==2||E==22)','E==18').replace('q%3==2||','')
t=t.replace('if(k==2&&f[0].second'+t.split('if(k==2&&f[0].second')[1].split('\n')[0],'''if(k==2){cout<<a<<" "<<b;for(auto [p,w]:f)cout<<" "<<p<<" "<<abs(w)<<" "<<(w<0);cout<<"\\n";return;}''')
Path('sector.hpp').write_text(Path('outside.hpp').read_text().replace('E==2','E==18').replace('3*unit','19*unit').replace('q%3==1&&',''))
for name,src in [('main618',s),('check618',t)]:
 Path(name+'.cpp').write_text(src)
 build(name)
 with open('sector/'+name+'.txt','x') as f:subprocess.run(['/tmp/r7build/'+name,'19','0','18','0','1'],stdout=f,check=True)
