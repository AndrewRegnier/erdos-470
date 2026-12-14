from maprows import *
src=Path('maprows.cpp').read_text().replace('total+=width;', '''if(width>=1000000000){
 cout<<width<<" "<<l<<" "<<h;for(auto [p,w,j]:f)cout<<" "<<p<<" "<<w<<" "<<j;cout<<"\\n";
}total+=width;''')
Path('transport.cpp').write_text(src)
build('transport')
for p,r,e in [(13,19,6),(13,19,18),(17,0,2)]:
 with Path(f'phase2/tr-{e}.log').open('w') as f:subprocess.run(['/tmp/r7build/transport',str(p),str(r),str(e)],stdout=f,check=True)
