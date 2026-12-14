from pathlib import Path
from math import prod
from fractions import Fraction
for name in ['main618','check618']:
 a=[]
 for row in Path(f'sector/{name}.big').read_text().splitlines():
  l,h,*z=map(int,row.split());f=list(zip(z[::3],z[1::3],z[2::3]))
  n=prod(z[1::3]);s=prod((p*x-1)//(p-1) for p,x,j in f)
  v=prod(p-1 if j else x for p,x,j in f);u=prod(p if j else (p*x-1)//(p-1) for p,x,j in f)
  d=2*n-s;g=2*v-u
  a.append((Fraction(2*v,g)-Fraction(2*n,d),18*h//d,h,l))
 print(name,len(a),float(max(a)[0]),max(k[1] for k in a),min(k[3] for k in a))
