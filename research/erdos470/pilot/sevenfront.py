from pathlib import Path
base=Path('sevencont.py').read_text()
base=base.replace("exec(src)","""src=src.replace("        count+=1","""+repr('''        if resumed:
            frontier.append(f)
            return
        count+=1''')+""")
frontier=[]
exec(src)""")
exec(base)
from collections import Counter
print(len(frontier),Counter(len(f) for f in frontier))
for i,f in enumerate(frontier):
 if i<10 or i>=len(frontier)-20:print(i,f)
