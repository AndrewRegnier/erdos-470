from maprows import *
s=Path('fastfive.cpp').read_text().replace('vector<L> list;', 'if(k==2){span+=Z(h-l+1).get_ui();terms++;return;}vector<L> list;').replace('stats("complete")','stats("estimate")')
Path('/tmp/r7build/spe.cpp').write_text(s.replace('"fastpair.hpp"','"'+str(Path("fastpair.hpp").resolve())+'"'))
subprocess.run(['sh'],input=Path('buildbox.sh').read_text().replace('sevenbox.cpp','/tmp/r7build/spe.cpp').replace('/solver','/spe').encode(),check=True)
for p,r,e in rows[10:20]:
 if p in (17,31):continue
 print(p,e,flush=True)
 subprocess.run(['/tmp/r7build/spe',str(p),'0',str(e)],check=True)
