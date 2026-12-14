"""List and verify the source and run evidence from the joint traversal."""
from pathlib import Path
import hashlib,sys
assert __debug__
def digest(f):
 h=hashlib.sha256()
 with f.open('rb') as stream:
  for block in iter(lambda:stream.read(1024*1024),b''):h.update(block)
 return h.hexdigest()
manifest=Path('sector618.sha256')
if '--check' in sys.argv:
 rows=manifest.read_text().splitlines()
 for line in rows:
  key,name=line.split('  ',1)
  assert digest(Path(name))==key,name
 print('verified',len(rows))
else:
 root=Path('sector')
 assert (root/'verified.log').read_text().splitlines()[-1]=='all partitions complete'
 assert (root/'integrity.log').read_text().splitlines()[-1]=='Verified all 29 queued shard exits and all expected data files'
 inputs='''sector618.md threecases.md threecases.sha256 fourrows.md squareclosure.md seven.md outside.cpp outside.hpp outcheck.cpp buildbox.sh maprows.py paircontrols.py phase2/verified.log phase2/tr-2.log
 sector.py sector.hpp small618.py small618.hpp runtier.py tierinput.py largegen.py medgen.py widegen.py dualsieve.cpp
 bigjobs.py medjobs.py sectorpool.py trialwide.py switchwide.py assistwide.py endwide.py
 control618.py rangecheck.py verifysector.py integrity618.py manifest618.py forecast.py forecast_tight.py pairedtiming.py pairedtiming.cpp prefixcost.py splittrial.py'''.split()
 paths=set(map(Path,inputs))
 for suff in ('main618','check618'):
  for pre in ('','small','med','wide','big','forecastbig','tightbig'):paths.add(Path(pre+suff+'.cpp'))
  for ext in ('txt','med','big'):paths.add(root/(suff+'.'+ext))
  for pre in ('med','big'):paths.update((root/(pre+suff)).iterdir())
 for glob in ('*.sample','small*.log','big*.log','med*.log','splittrial*.log'):
  paths.update(root.glob(glob))
 for f in 'verified integrity sourcecheck split sieve resieve controls pool assist end trialwide prefixcost'.split():paths.add(root/(f+'.log'))
 paths.add(root/'sieve.sha256')
 assert all(p.stat().st_size and p.is_file() and p.suffix!='.tmp' for p in paths)
 manifest.write_text(''.join(f'{digest(p)}  {p}\n' for p in sorted(paths)))
 print('hashed',len(paths))
