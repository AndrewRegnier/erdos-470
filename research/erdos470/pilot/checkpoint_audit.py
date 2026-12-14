"""Reconcile local arithmetic artifacts. No search is resumed by this command."""
from pathlib import Path
from subprocess import check_output
import json,sys,hashlib,ast
assert __debug__
def check(*args):
    return check_output([sys.executable,'-B',*args],text=True)
for f,h in json.loads(Path('quotient-manifest.json').read_text()).items():
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h,f
print(check('cycleverify.py','all').strip())
print(check('quotient_reconcile.py').strip())
print(check('roughconstant.py').strip())
assert check('crossingcheck.py')==Path('crossingcheck.log').read_text()
print(check('reconcile470.py').strip())
a=check('sevenbranch_audit.py').splitlines()
assert len(a)==15
z=check('sevennewaudit.py').splitlines()
possible={2,7,11,22}
for line in z[:-1]:
    p,r,targets=line.split(maxsplit=2)
    possible.update(ast.literal_eval(targets))
assert all(e not in possible for e in (14,26))
assert '{'+', '.join(map(str,sorted(possible)))+'}' in Path('rankseven.md').read_text().splitlines()[4]
assert any(line.startswith('31 22 ') and line.endswith('7703284 complete') for line in Path('fivefresh22.log').read_text().splitlines())
print(z[-1],sorted(possible))
print('Saved rows and summaries agree. No formal proof check performed.')
