"""Read-only inventory of the Run 216 package. --require-head checks clone contents."""
from pathlib import Path
from hashlib import sha256
import argparse
import re
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--require-head', action='store_true',
                    help='fail if any input is missing from HEAD or differs from it')
args = parser.parse_args()
here = Path(__file__).resolve().parent

def git(*argv):
    return subprocess.check_output(['git','--no-optional-locks', *argv],cwd=here)

repo = Path(git('rev-parse','--show-toplevel').decode().strip()).resolve()
base = repo / 'research' / 'erdos470'
if here != base / 'constructive':
    raise SystemExit('Unexpected path for the research checkout')
head = git('rev-parse','HEAD').decode().strip()
tree = set(git('ls-tree','--full-tree','-r','--name-only','-z','HEAD').decode().split('\0'))
names = re.search(r'^sources=\(([^)]+)\)$',(here/'check216.sh').read_text(), re.M)[1].split()
src = {Path(n).stem:n for n in names}
if len(src) != len(names) or len(names)!=28:
    raise SystemExit('Run 216 module count or name mismatch')
hashes = {f:h for h,f in (x.split() for x in (here/'run216.sha256').read_text().splitlines())}
missing = []
print('HEAD', head)
for name in [*names,'check216.sh','axioms216.py']:
    path = here / name
    real = path.resolve(strict=True)
    if path.is_symlink() or not real.is_file() or base not in real.parents:
        raise SystemExit('Source outside research/erdos470 or not a regular file: '+name)
    data = real.read_bytes()
    if sha256(data).hexdigest()!=hashes[name]:
        raise SystemExit('Manifest mismatch: '+name)
    if name in names:
        for dep in re.findall(r'^import\s+([\w.]+)',data.decode(), re.M):
            if dep.split('.')[0] not in {'Mathlib','Lean','Init','Std'} and dep not in src:
                raise SystemExit('Missing local dependency '+dep+' from '+name)
    key = real.relative_to(repo).as_posix()
    state = 'absent' if key not in tree else ('same' if git('show','HEAD:'+key)==data else 'changed')
    if state != 'same':
        missing.append(name)
    print(state,key)
print('Verified local hashes for',len(src),'modules and two build helpers')
print('Inputs absent or different at HEAD:',len(missing))
if args.require_head and missing:
    raise SystemExit(1)
