"""Redirect future launches in already running initial shard drivers, preserving native workers."""
from pathlib import Path
import os
root=Path('/tmp/r7build')
assert Path('sector/sieve.log').read_text().splitlines()[-1]==Path('sector/resieve.log').read_text().splitlines()[-1]=='complete 68719476736 2874398514'
for name in ['main618','check618']:
 dst=root/('big'+name)
 native=dst.with_suffix('.native')
 os.link(dst,native)
 temp=dst.with_suffix('.dispatch')
 temp.write_text(f'''#!/usr/bin/python3
import subprocess,sys
data=sys.stdin.buffer.read()
assert len(data.splitlines())==1
h=int(data.split()[1])
subprocess.run(['{native}' if h>=2**36 else '{root}/wide{name}'],input=data,check=True)
''')
 temp.chmod(0o755)
 temp.replace(dst)
