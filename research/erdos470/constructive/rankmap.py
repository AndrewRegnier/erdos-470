from maprows import Path,rows
import csv
assert __debug__ and len(set(rows))==21
sums=[0,0,0,0]
with open('rankmap.csv','w') as f:
 out=csv.writer(f)
 out.writerow(['support','E','census_nodes','pair_boxes','span','max_width','status','primary_nodes','audit_nodes','modular_rejects'])
 for p,r,e in rows:
  suffix=f'{p}-{r}-{e}.log'
  def read(prefix):
   return (Path('maps')/(prefix+suffix)).read_text().splitlines()
  line=read('')[-1].split()
  assert line[0]=='census'
  data=[f'3 7 {p} {r}' if r else f'3 5 {p}',e,*line[1:]]
  if r and (p,r)!=(13,19) or p==31:
   main=read('batch-' if r else 'fivebatch-')
   audit=read('auditbatch-' if r else 'fiveaudit-')[-1].split()
   assert main[-1].startswith(f'complete E {e} ') and audit[0]=='complete'
   vals=[int(main[-1].split()[4]),int(audit[1]),int(main[-2].split()[2])]
   sums=[x+y for x,y in zip(sums,vals+[1])]
   out.writerow(data+['excluded',*vals])
  else:out.writerow(data+['open','','',''])
assert sums[-1]==9
print(sums)
