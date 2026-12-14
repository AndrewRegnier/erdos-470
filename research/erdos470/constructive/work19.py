from maprows import *
src=Path('maprows.cpp').read_text().replace('int E;', '#include <map>\nmap<unsigned long,pair<unsigned long,unsigned long>> census;\nint E;')
src=src.replace('total+=width;','''auto &item=census[f[3].p.get_ui()];item.first+=width.get_ui();item.second++;total+=width;''')
src=src.replace('cout<<"census "', 'for(auto [p,z]:census)cout<<p<<" "<<z.first<<" "<<z.second<<endl;cout<<"census "')
Path('work19.cpp').write_text(src)
build("work19")
subprocess.run(['/tmp/r7build/work19','19','0','2'],check=True)
