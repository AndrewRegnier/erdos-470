"""Systematic local segments stratified by distance from the pole. Timings only."""
from maprows import *
for mode in ['A','P']:
 t=Path('speed'+mode+'17.cpp').read_text()
 t=t.replace('void run(){double started=', 'void run(){double started=')
 start=t.index('  for(L from=' if mode=='A' else '  for(U l=lo|1;')
 end=t.index('  nearsecs+=')
 text=t[start:end]
 text=text.replace('4194304','65536').replace('4194303','65535').replace('seed*65536','offset').replace('segment){','segment){')
 text=text.replace('from<cutoff;','from<cutoff&&from<l+offset+65536;').replace('l<cut;','l<cut&&l<lo+offset+65536;')
 t=t[:start]+'''
 L length='''+('cutoff-l;' if mode=='A' else 'cut-lo;')+'''
 for(L pos=0;pos<length;){
   L step=min(length-pos,max(65536UL,pos));
   L offset=pos+(step>65536?((step-65536)*37/100)&~1UL:0);
   double begin=clock()/double(CLOCKS_PER_SEC);
   L saved=kept,old=nearcount;
'''+text+'''
   double duration=clock()/double(CLOCKS_PER_SEC)-begin;
   // measured total includes repeated initialization of large prime list for every segment
   cout<<rows<<" "<<pos<<" "<<step<<" "<<nearcount-old<<" "<<kept-saved<<" "<<duration<<"\\n";
   pos+=step;
 }
''' +t[t.index(' }\n};',end):]
 dest='cost'+mode+'17';Path(dest+'.cpp').write_text(t);build(dest)
