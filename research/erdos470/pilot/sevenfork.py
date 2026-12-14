from pathlib import Path
import ast,sys
base=Path('sevencont.py').read_text()
s=Path('sevencont.log').read_text().splitlines()[-1]
assert s.startswith('progress 5000000 ')
base=base.replace('target=ast.literal_eval(rows[-2].split(\' \',2)[2])', 'target=ast.literal_eval(s.split(" ",2)[2])')
base=base.replace('exec(src)','''src=src.replace("        count+=1",repr_early)
frontier=[]
exec(src)''')
repr_early='''        if resumed:
            frontier.append(f)
            return
        count+=1'''
exec(base)
assert len(frontier)>2 and len(frontier[-1])==len(frontier[-2])==4 and all(len(f)>4 for f in frontier[:-2])
print(len(frontier),frontier[-2:],flush=True)
idx=int(sys.argv[1])
roots=(frontier[:-2],[frontier[-2]],[frontier[-1]])[idx]
src=Path('sevennewpair2.py').read_text().split("if __name__")[0]
src=src.replace('        visit(((3,3**x,1),(7,7**y,1),(p,p,1),(r,r,1)))','        for root in roots:visit(root)')
src=src.replace('        if not left and len(choices)==1:', '''        if not left and F%9==0 and F%27!=18 and not any(f[i][0]%3==1 for _,i in choices):return
        if not left and len(choices)==1:''')
exec(src)
t=monotonic()
cnt,status=solve(13,19,2,1,18,13000000)
print("part",idx,cnt,status,monotonic()-t)
