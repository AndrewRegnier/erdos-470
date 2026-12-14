from pathlib import Path
src=Path("size18.py").read_text().split("if __name__")[0].replace("1693","23").replace("1692","22").replace("(3,6),(7,3),(13,2),(19,2)","(3,1),(7,1),(13,1),(19,1)")
exec(src)
limit=10**int(sys.argv[1])
c=Counter()
for row in rows(limit,c):
    a,b,D,g,lo,B=row
    c['rows']+=1
    if len(sys.argv)==2:
        if B>=6*(b//g):
            c['split']+=1
            if lo**3<=B:
                c['cost']+=min((4*a-1)//D-lo+1,int(B**(1/3))-lo+2)
            c['sums']+=(4*a//D+min(B//lo,b*(lo+1)//(D*lo-b)))//(D//g)+1
    else:solve(*row,c)
print('estimate' if len(sys.argv)==2 else 'complete',limit,c)
