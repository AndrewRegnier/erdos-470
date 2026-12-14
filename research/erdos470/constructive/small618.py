from maprows import *
for name in ['main618','check618']:
 s=Path(name+'.cpp').read_text()
 start=s.index('   if(k==2){cout')
 s=s[:start]+'   if(k==2&&'+('h' if name=='main618' else 'b')+'>=8388608)return;\n'+s[s.index('   if(k==2&&ticket',start):]
 if name=='main618':
  s=s.replace('sector.hpp','small618.hpp')
  h=Path('sector.hpp').read_text().replace('bool large=d>=hi;', 'bool large=d>=hi;L tol=d>=18*hi?2:19;').replace('+19*unit','+tol*unit')
  Path('small618.hpp').write_text(h)
 else:
  s=s.replace('&&E==2);','&&E==18);').replace('U cap=d>h?h:d.get_ui();','U cap=d>h?h:d.get_ui(),tol=d>=18*h?2:19;').replace('?3*scale:3*den/cap','?tol*scale:tol*den/cap').replace('55000001','8388617')
 s=s.replace('if(k==2&&ticket++%parts!=part)return;', 'if(k==2&&ticket++%parts!=part)return;')
 Path('small'+name+'.cpp').write_text(s)
 build('small'+name)
