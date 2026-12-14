from pathlib import Path
import ast,sys
src=Path('sevennewpair2.py').read_text().split("if __name__")[0]
rows=Path('sevennewfinal18.log').read_text().splitlines()
target=ast.literal_eval(rows[-2].split(' ',2)[2])
assert rows[-2].startswith('progress 80000000 ') and rows[-1].endswith('80000001 open budget')
def contains(f):
    return all(a==b and (v==w and j==0 if not i else w%v==0) for (a,v,i),(b,w,j) in zip(f,target))
src=src.replace('        count+=1','''        global resumed,skipped
        if not resumed:
            if f==target:
                resumed=True
                print("Resume at",f,"skipped subtree roots",skipped,flush=True)
            elif not contains(f):
                skipped+=1
                return
        count+=1''')
resumed=False;skipped=0
exec(src)
assert __debug__
before=monotonic()
c,status=solve(13,19,2,1,18,50000000)
assert resumed
print(c,status,monotonic()-before)
