"""Measure long sieve intervals only. No solution tests or exclusions."""
from pathlib import Path
s=Path('sevenbox.cpp').read_text()
a=s.index(' auto &out=it->second;')
b=s.index('void terminal(')
s=s[:a]+'''
 if(fresh){
  Z width=2*bb/scale-aa/scale+1;
  assert(width.fits_ulong_p());
  span+=width.get_ui();scans++;
  largest=max(largest,width.get_ui());
 }
 return it->second;
}
'''+s[b:]
s=s.replace('if(k==2&&hi-lo>48){','if(k==2&&hi-lo<=48)return; if(k==2&&hi-lo>48){')
s=s.replace('stats("complete")','stats("census")')
Path('/tmp/r7build/census.cpp').write_text(s)
