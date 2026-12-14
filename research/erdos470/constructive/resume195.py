from pathlib import Path
import fcntl,subprocess,sys,time,hashlib,os
assert __debug__
root=Path('last17')
def locked(name):
 f=(root/name).open('a')
 fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
 return f
guard=locked('resume.lock')
locks=[locked(x+'.lock') for x in ['mesh','full']]
def idle():
 cmds=subprocess.check_output(['ps','-axo','command='],text=True).splitlines()
 assert not any(x.startswith(('/tmp/r7build/tiny','/tmp/r7build/mesh','/tmp/r7build/far')) or x.endswith((' pool17.py',' full17.py',' runtiny17.py')) for x in cmds)
idle()
subprocess.run([sys.executable,'-B','validate17.py'],check=True)
tmp=list(root.glob('*/*.partial'))
for p in tmp:
 assert not p.with_suffix('').exists()
 if p.parent.name in ['fullP','fullA']:
  row=(root/('united'+p.parent.name[-1].lower()+'100000000')).read_bytes().splitlines()[int(p.stem)]
  assert p.read_text()==hashlib.sha256(row).hexdigest()+'\n'
 else: assert p.parent.name in ['meshP','meshA'] and p.stat().st_size==0
tiny=[]
for k in 'PA':
 for i in range(6):
  p=root/f'tiny{k}17-{i}.log'
  if p.exists() and p.read_text().splitlines()[-1].startswith('complete '):continue
  if p.exists():
   assert not p.stat().st_size or p.read_text().splitlines()[-1].startswith('running ')
   tmp.append(p)
  tiny.append((k,i,p))
archive=root/time.strftime('interrupted-%Y%m%d-%H%M%S')
archive.mkdir()
for p in tmp:p.rename(archive/(p.parent.name+'-'+p.name))
def launch(args,out,err):
 with out.open('ab') as f,err.open('ab') as e:
  proc=subprocess.Popen(['/usr/bin/nohup',*args],stdout=f,stderr=e,stdin=subprocess.DEVNULL,start_new_session=True)
 print(proc.pid,args,flush=True)
for k,i,p in tiny:launch(['/tmp/r7build/tiny'+k+'17','17','0','2',str(i),'6'],p,archive/'tiny.err')
for lock,name in zip(reversed(locks),['full','pool']):
 lock.close()
 if not (root/(name+'.log')).read_text().endswith('complete\n'):
  launch([sys.executable,'-B',name+'17.py'],root/(name+'.log'),root/(name+'.err'))
  time.sleep(1)
