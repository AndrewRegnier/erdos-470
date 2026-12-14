from pathlib import Path
from collections import Counter
assert __debug__
path=Path('phase2')
for name in ['outside','outcheck','middle','midcheck']:
 tickets=set();nodes=trials=0
 for i in range(4):
  part,last=(path/f'{name}-{i}-4.log').read_text().splitlines()[-2:]
  assert part.split()[:3]==['partition',str(i),'4'] and last.startswith('complete ')
  tickets.add(int(part.split()[3]))
  t=last.split()
  nodes+=int(t[4 if t[1]=='E' else 1]);trials+=int(t[7 if t[1]=='E' else 2])
 assert len(tickets)==1
 print(name,*tickets,nodes,trials)
ts=sorted({int(l.split()[0]) for l in (path/'bounds').read_text().splitlines() if l[0].isdigit()})
assert len(ts)==152 and (path/'bounds').read_text().splitlines()[-1]=='complete 152'
for name in ('curve','euclid'):
 sums=Counter()
 for t in ts:
  prog='relaxed' if name=='curve' and t in [1193833,1193839,1193869,1193887,1193911] else name
  row=(path/f'{prog}-{t}.log').read_text().strip().split()
  assert row[:2]==['done',str(t)] and row[-2]=='cpu'
  sums.update({x:int(y) for x,y in zip(row[2:-2:2],row[3:-2:2])})
 print(name,dict(sums))
for prefix in ['audit618','cross']:
 for a in (1,3,4,5):
  name=prefix+'fix' if a>1 and prefix=='cross' and (path/f'crossfix-{a}.log').exists() else prefix
  assert (path/f'{name}-{a}.log').read_text().startswith('done 1251247 ')
 print(prefix,'verified four groups')
