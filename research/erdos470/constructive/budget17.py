"""Indicative CPU projections. Samples never count as exclusion evidence."""
from pathlib import Path
root=Path('last17')
wall=0
for k in 'AP':
 base=k.lower()+'17'
 prefix=(root/(base+'.txt')).open('rb')
 prefix.seek(-1024,2)
 lines=prefix.read().decode().splitlines()
 census=[list(map(int,r.split()[1:])) for r in lines if r.startswith('tier ')]
 pref=float(lines[-1].split()[-1])
 # startup prefix overhead on all six tiny parts. First observed pairs counted with that overhead too.
 tiny=[]
 for path in root.glob('tiny'+k+'17-*.log'):
  x=path.read_text().splitlines()[-1].split()
  tiny.append((int(x[11 if k=='P' else 3]),float(x[-1])))
 rate=sum(x[1] for x in tiny)/sum(x[0] for x in tiny)
 small=census[0][-1]*rate
 medium=sum(int(r.split()[2]) for r in (root/base/'summary').read_text().splitlines())
 logs=[p.read_text().splitlines()[-1].split() for p in (root/('mesh'+k)).iterdir() if p.suffix!='.partial']
 rate2=sum(float(x[-1]) for x in logs)/sum(int(x[2]) for x in logs)
 med=rate2*medium
 print(k,'prefix s',pref,'small cpu',int(small),'mesh samples',len(logs),'mesh span',medium,'mesh cpu',int(med))
 for D in [10**6,10**7,10**8]:
  z=[r.split() for r in (root/f'speed{k.lower()}{D}.log').read_text().splitlines()]
  assert sum(int(r[1]) for r in z)==len((root/f'huge{k.lower()}{D}').read_text().splitlines())
  far=sum(float(r[-1])-float(r[-2]) for r in z)*16384
  print(k,D,'far cpu',round(far))
 # Calibrate exact callbacks by allocating entire stratified run time to them. Includes overhead.
 z=[r.split() for r in (root/f'price{k}17-100000000.log').read_text().splitlines()]
 elapsed=float(z.pop()[-1]);num=sum(int(r[6]) for r in z)
 exact=sum(int(r[2])*int(r[6])/(2*int(r[3])) for r in z)
 near=sum(int(r[2]) for r in z)
 # 4MiB segment base cost from individual production runs with sparse callbacks.
 sieve=near*(2.3e-9 if k=='P' else 1.9e-9)
 callbacks=exact*elapsed/num
 print(k,'near span',near,'near estimated GMP primes',int(exact),'near sieve cpu',round(sieve),'near callbacks cpu proxy',round(callbacks))
 wall+=pref+small+med+far+sieve+callbacks
print('idealized 12-core hours',round(wall/43200,2))
