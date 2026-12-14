from pathlib import Path
from hashlib import sha256
from collections import Counter
import sys
assert __debug__
root=Path('sector')
complete='--final' in sys.argv
def lines(path):return path.read_text().splitlines()
def check(x):
 if complete:assert x,x
 return x
for name,n in [('main618',5),('check618',4)]:
 totals=Counter()
 c=Counter()
 for i in range(n):
  path=root/f'small{name}-{i}-{n}.log'
  rows=lines(path)
  if not check(rows and rows[-1].startswith('complete')):continue
  part=rows[-2].split()
  assert part[:3]==['partition',str(i),str(n)]
  assert int(part[3])==[5645978,6057218][n-4]
  c['parts']+=1;c['nodes']+=int(rows[-1].split()[4 if n==5 else 1]);c['cpu']+=float(rows[-1].split()[-1])
 print('small',name,c)
 for mode in ['med','big']:
  rows=lines(root/(name+'.'+mode));d=root/(mode+name)
  count=Counter();expected=0
  for j in range(64 if mode=='med' else len(rows)):
   subset=rows[j::64] if mode=='med' else [rows[j]]
   w=sum(int(r.split()[1])-int(r.split()[0])+1 for r in subset)
   expected+=w
   if mode=='big' and list(map(int,rows[j].split()[2:15]))==[3,19683,0,7,343,0,13,4826809,0,19,361,0,1251247]:
    assert 'audit618 verified four groups' in lines(Path('phase2/verified.log')) and 'cross verified four groups' in lines(Path('phase2/verified.log'))
    count['prior']+=1;count['prior_span']+=w
    continue
   path=d/str(j)
   if not check(path.exists()):continue
   x=lines(path)[-1].split()
   assert x[:3]==['done',str(len(subset)),str(w)]
   count['files']+=1;count['rows']+=len(subset);count['span']+=w;count['nodes']+=int(x[-2]);count['cpu']+=float(x[-1])
  if complete:assert count['rows']+count['prior']==len(rows) and count['span']+count['prior_span']==expected
  print(mode,name,len(rows),expected,count)
  totals[mode]=expected
 assert (totals['med'],totals['big'])==[(15727779980621,25998845050372),(16133663753869,26706741611431)][n-4]
if complete:print('all partitions complete')
