from maprows import *
s=Path('maprows.cpp').read_text().replace('int E;', '#include <map>\nmap<unsigned long,pair<unsigned long,unsigned long>> census;\nint E;')
s=s.replace('total+=width;','''auto &item=census[f[4].p.get_ui()];item.first+=width.get_ui();item.second++;total+=width;''').replace('cost>h*h*(k==2?16:1)','cost>h*h*(k==2?Z(h):Z(1))')
s=s.replace('cout<<"census "', 'for(auto [p,z]:census)cout<<p<<" "<<z.first<<" "<<z.second<<"\\n";cout<<"census "')
Path('profile19.cpp').write_text(s)
build('profile19')
subprocess.run(['/tmp/r7build/profile19','19','0','2'],check=True)
