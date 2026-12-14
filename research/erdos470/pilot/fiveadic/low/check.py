"""Verify the k=360 certificate and all smaller admissible k independently."""
from pathlib import Path
import sys,os
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent.parent))
from padecheck import check
from oddnew import factors
assert __debug__
allowed=[k for k in range(24,480,24) if all(p%8 in (1,7) for p in factors(k-1)+factors(2*k+1))]
print('allowed',allowed)
assert allowed==[24,48,120,168,264,288,360,384]
for k in allowed[:-1]:
    os.chdir(folder if k==360 else folder.parent.parent)
    check(k)
