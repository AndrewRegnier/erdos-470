from maprows import *
s=Path('outside.cpp').read_text()
s=s[:s.index('   if(k==2&&!f')]+s[s.index('   if(k==2&&ticket'):]
s=s.replace('dfs({{3,9,1},{7,7,1},{13,13,1},{19,19,1}});','dfs({{3,2187,0},{7,343,0},{13,28561,0},{19,6859,0}});').replace('if(F%q==0)continue;', 'if(k==3&&q<1196000)continue; if(F%q==0)continue;')
t=Path('outcheck.cpp').read_text()
t=t[:t.index('   if(k==2&&f[0]')]+t[t.index('   if(k==2&&ticket'):]
t=t.replace('search({{3,-9},{7,-7},{13,-13},{19,-19}});','search({{3,2187},{7,343},{13,28561},{19,6859}});').replace('auto add=[&](N q){','auto add=[&](N q){if(k==3&&q<1196000)return;')
for name,src in [('middle',s),('midcheck',t)]:
 Path(name+'.cpp').write_text(src)
 build(name)
