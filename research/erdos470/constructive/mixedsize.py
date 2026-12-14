"""Measure pair widths without any inference about solutions at the pair stage."""
from pathlib import Path
import subprocess
src=Path('mixed.cpp').read_text()
src=src.replace('for(Z q=next(l-1);','''if(k==2){
    static Z wide=0;
    if(h-l>wide){
     wide=h-l;cout<<wide;
     for(auto [p,w,j]:f)cout<<" "<<p<<":"<<w<<":"<<j;
     cout<<endl;
    }
    Z width=h-l+1;
    assert(width.fits_ulong_p()&&trials<=~L(0)-width.get_ui());
    trials+=width.get_ui();terms++;return;
   }
   for(Z q=next(l-1);''').replace('stats("complete")','stats("census")')
Path('/tmp/r7build/widemix.cpp').write_text(src)
script=Path('buildbox.sh').read_text().replace("sevenbox.cpp","/tmp/r7build/widemix.cpp").replace("/solver","/widemix")
subprocess.run(['sh'],input=script.encode(),check=True)
subprocess.run(['/tmp/r7build/widemix','18'],check=True)
