from pathlib import Path
import subprocess
for t in [1193833,1193839,1193869,1193887,1193911]:
 with Path(f'phase2/relaxed-{t}.log').open('x') as f:subprocess.run(['/tmp/r7build/relaxed'],input=f'{t}\n'.encode(),stdout=f,check=True)
