from pathlib import Path
import csv
assert __debug__
base=Path('finals')
def row(name,p,e,count,primary):
 names=[f'{name}-{p}-{e}'] if count==1 else [f'{name}-{i}-{count}' for i in range(count)]
 tickets=set()
 totals=[0,0,0]
 for i,key in enumerate(names):
  lines=(base/(key+'.log')).read_text().strip().splitlines()
  line=lines[-1].split()
  assert line[0]=='complete',key
  if count>1:
   parts=lines[-2].split()
   assert parts[:3]==['partition',str(i),str(count)]
   tickets.add(int(parts[3]))
  if primary:
   assert int(line[2])==e
   indices=(4,7,11)
  else:indices=(1,2,3)
  totals=[x+int(line[j]) for x,j in zip(totals,indices)]
 if count>1:assert len(tickets)==1 and min(tickets)>count
 return totals
records=[]
for p,e in [(11,2),(11,22),(13,2),(23,2),(23,22),(29,2),(29,22),(19,2)]:
 a=row('nineteen' if p==19 else 'fastfive',p,e,8 if p==19 else 1,True)
 b=row('second19' if p==19 else 'checkfive',p,e,9 if p==19 else 1,False)
 records.append([p,e,*a,*b])
with (base/'closures.csv').open('w') as f:
 c=csv.writer(f);c.writerow(['third','E','primary_nodes','primary_trials','primary_sieved_span','audit_nodes','audit_trials','audit_sieved_span']);c.writerows(records)
print([sum(r[j] for r in records) for j in range(2,8)])
