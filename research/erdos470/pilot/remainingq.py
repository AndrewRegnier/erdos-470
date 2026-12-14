from pathlib import Path
seen=set()
for name in ['cycleextra1','cycleextra2','cycleextra3']:
    for l in Path(name+'.log').read_text().splitlines():
        if l.split()[0]!='9':seen.add(tuple(l.split()[:3]))
for name in ['evenextra','oddextra','oddextra2']:
    for l in Path(name+'.log').read_text().splitlines():
        t=l.split()
        if t[0]=='hit' and tuple(t[1:4]) not in seen:print(*t[1:])
