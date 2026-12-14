from jump2 import *
assert __debug__
def read(name):
 out={}
 for line in Path('finals',name).read_text().splitlines():
  t,a,z=line.split();key=int(t),int(a)
  assert key not in out and 0<int(z,16)<1<<529
  out[key]=int(z,16)
 return out
last=None
for name in ['patterns2','filtered2','masked2']:
 current=read(name)
 if last is not None:assert all(z&last[key]==z for key,z in current.items())
 print(name,len(current),sum(z.bit_count() for z in current.values()))
 last=current
remaining=set(last)
boxes=span=0
for w,t,a,j in data():
 keys={(t,i) for i in range(a,33,j or 100)}
 if any(key in last for key in keys):
  boxes+=1;span+=w
 remaining.difference_update(keys)
assert not remaining
print('survivors',boxes,span)
