"""Independent lower bounds on the four fixed exponents in the slow E=15 row."""
from replay import jobs,solve,metadata
import json,hashlib
from pathlib import Path
assert __debug__
key,base,floors=jobs[197]
assert key==('signed7',7,13,19,15) and base==[(3,2),(7,1),(13,1),(19,1)]
# Odd sigma implies N square. Each forbidden exponent gives either an
# absent square residue mod a local sigma factor or a common divisor not dividing 15.
limits=[(3,4),(7,6),(13,4),(19,6)]
cert={(3,2):13,(7,2):19,(7,4):2801,(13,2):61,(19,2):127,(19,4):911}
for p,limit in limits:
    for a in range(2,limit,2):
        z=cert[p,a]
        assert sum(p**j for j in range(a+1))%z==0
        assert (z in (3,7,13,19) and 15%z) or all((x*x+30)%z for x in range(z))
m=metadata()
m['square197']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
r=solve((key,limits,floors))
assert r[0]=='complete' and r[1]['nodes']>0
print(json.dumps(dict(key=key,meta=m,result=r)))
