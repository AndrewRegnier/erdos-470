from pathlib import Path
import sys,subprocess,fcntl,os
root=Path('last17')
assert (root/'bitcheck.log').read_text().endswith('sieve36: OK\n')
def process(k,i):
 src=root/(k.lower()+'17')
 dst=root/('mesh'+k);dst.mkdir(exist_ok=True)
 path=dst/str(i)
 batch=(src/str(i)).read_bytes()
 rows=batch.splitlines()
 expected=sum(int(r.split()[1])-int(r.split()[0])+1 for r in rows)
 assert len(rows)>0
 if not path.exists():
  tmp=path.with_suffix('.partial')
  with tmp.open('x') as f:subprocess.run(['/tmp/r7build/mesh'+k+'17'],input=batch,stdout=f,check=True)
  assert tmp.read_text().splitlines()[-1].startswith(f'done {len(rows)} {expected} ')
  tmp.rename(path)
 data=path.read_text().splitlines()[-1]
 assert data.startswith(f'done {len(rows)} {expected} ')
 return data
if __name__=='__main__':
 k=sys.argv[1]
 for j in sys.argv[2:]:print(k,j,process(k,int(j)),flush=True)
