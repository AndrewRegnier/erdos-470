from maprows import Path,build,subprocess
src=Path('maprows.cpp').read_text().replace('total+=width;','''if(width>=10000000){
 cout<<width<<" "<<l<<" "<<h;for(auto [p,w,j]:f)cout<<" "<<p<<" "<<w<<" "<<j;
 cout<<"\\n";
}total+=width;''')
Path('top2.cpp').write_text(src)
build('top2')
subprocess.run(['/tmp/r7build/top2','13','19','2'],check=True)
