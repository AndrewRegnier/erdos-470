from pathlib import Path
from hashlib import sha256
def paths():
 for pattern in ['*17.cpp','*17.hpp','*17.py','dualsieve.cpp','maprows.py','last17/*17.txt','last17/united?100000000','last17/*controls.log','last17/bitcheck.log','last17/?17/*']:
  yield from sorted(Path('.').glob(pattern))
 for stem in ['a','p','tinyA','tinyP','meshA','meshP','farfinalA','farfinalP']:
  yield Path('/tmp/r7build',stem+'17')
if __name__=='__main__':
 with open('last17/inputs.sha256','x') as output:
  for f in paths():
   h=sha256()
   with f.open('rb') as source:
    for chunk in iter(lambda:source.read(1048576),b''):h.update(chunk)
   print(h.hexdigest(),f,sep='  ',file=output)
