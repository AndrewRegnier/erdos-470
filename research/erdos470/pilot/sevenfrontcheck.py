from pathlib import Path
from math import prod
exec(Path('sevenfork.py').read_text().split('idx=int')[0])
M=3**6*7**3*13**2*19**2
assert len(frontier)==15046 and all(prod(w for q,w,o in f)%M==0 for f in frontier)
print('common factor',M)
print('first group product',min(prod(w for q,w,o in f) for f in frontier[:-2]))
print('last two roots',frontier[-2:])
print('first group smallest t',min(f[4][0] for f in frontier[:-2]))
for m,s in [(45765352269,91476576000),(2578114844487,5153941381200)]:
    print(nextp(s//(2*m-s)), m*(3*s)**3//(2*m-s+1)**3)
