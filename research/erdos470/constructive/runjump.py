from jump2 import *
from concurrent.futures import ThreadPoolExecutor
import subprocess
def run(t):
 path=Path('finals')/f'tail-{t}'
 try:
  with path.open('x') as f:subprocess.run([sys.executable,'-B','jump2.py',str(t)],timeout=60,stdout=f,check=True)
 except subprocess.TimeoutExpired:print('partial',t,flush=True)
targets=list(dict.fromkeys(t for w,t,a,j in sorted(data(),reverse=True)))[:32]
with ThreadPoolExecutor(2) as pool:list(pool.map(run,targets))
