from maprows import *
h=Path('pair19.hpp').read_text().replace('q%19!=18','q%17!=16').replace('1050000000UL','10000000UL')
Path('fast17.hpp').write_text(h)
for audit in (False,True):
 name='tinyA17' if audit else 'tinyP17'
 s=Path('second19.cpp' if audit else 'nineteen.cpp').read_text().replace('pair19.hpp','fast17.hpp').replace('520000001','10000001')
 s=s.replace('if(k==2&&ticket++%parts!=part)return;', 'if(k==2&&'+('b' if audit else 'h')+'>=8388608)return;\n   if(k==2&&ticket++%parts!=part)return;')
 if not audit:
  s=s.replace('for(int a=step;a<=2;a++){','for(int a=step;a<=3;a++){').replace('Z w=a==1?q:Z(q*q),','Z w=a==1?q:(a==2?Z(q*q):Z(q*q*q)),').replace('J=a==1?','J=a!=3?').replace('K=a==1?Z(V*q)','K=a!=3?Z(V*w)')
 else:
  s=s.replace('!possible(M*q*q,S*(q*q+q+1),Upp*q,Low*(q-1),q)', '''!possible(M*q*q,S*(q*q+q+1),Upp*(q*q+q+1),Low*q*q,q)&&
        !possible(M*q*q*q,S*(q*q+1)*(q+1),Upp*q,Low*(q-1),q)''')
 Path(name+'.cpp').write_text(s)
 build(name)
