from fiveeven import *
for line in open('fiveeven2.log'):
    p,k,ts,verdict,*_=line.split()
    if verdict!='open' or int(p)<37:continue
    counts,status=search(int(p),tuple(map(int,ts.split(','))),int(k),5000000)
    print(p,k,ts,status,counts,flush=True)
