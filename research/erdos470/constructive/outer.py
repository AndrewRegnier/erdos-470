from maprows import Path,build
h=Path('pair19.hpp').read_text().replace('q%5!=4','q%7!=6&&q%13!=12').replace('1050000000UL','80000000UL')
Path('outside.hpp').write_text(h)
s=Path('nineteen.cpp').read_text().replace('pair19.hpp','outside.hpp').replace('dfs({{3,9,1},{5,25,2},{p,p,1}});','assert(E==2);dfs({{3,9,1},{7,7,1},{13,13,1},{19,19,1}});')
s=s.replace('if(k==2&&ticket++', '''if(k==2&&!f[0].step&&!f[1].step&&!f[2].step&&!f[3].step&&f[0].w==2187&&f[1].w==343&&f[2].w==28561&&f[3].w==6859)return;
   if(k==2&&ticket++''')
t=Path('second19.cpp').read_text().replace('search({{3,-9},{5,-25},{p,-p}});','assert(E==2);search({{3,-9},{7,-7},{13,-13},{19,-19}});').replace('520000001','55000001')
t=t.replace('if(k==2&&ticket++','''if(k==2&&f[0].second==2187&&f[1].second==343&&f[2].second==28561&&f[3].second==6859)return;
   if(k==2&&ticket++''')
for name,src in [('outside',s),('outcheck',t)]:
 Path(name+'.cpp').write_text(src)
 build(name)
Path('runout.py').write_text(Path('run19.py').read_text().replace("'finals'","'phase2'"))
