"""Check the support masks missing from a saved cutoff-37 cofactor traversal."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
import subprocess
import sys
from pathlib import Path

from density_upper import primes_to


OLD_DIGEST = '30fc8d8b1dd19de3541cb9ef99e8a72be980f7d77a189e364adaa6bbe16f19f8'
NEW_DIGEST = '18f24988376379e5e1373f4e0a8efb5694d167db831623ed83976ca6f079d4f1'
SOURCES = ('symbolic_last_prime.py','proper_box.py','smooth_odd.py','omega_eight.py',
           'density_upper.py','cofactor_box.py','variable_digit_box.py')


def verify(snapshot, directory):
    base=json.loads(snapshot.read_bytes())
    assert (base['P'],base['sector'],base.get('required_prime'),base['digest'])==(37,None,None,OLD_DIGEST)
    assert not base['stats'].get('unresolved',0)
    source=Path(__file__).resolve().parent
    if sha256(b''.join((source/f).read_bytes() for f in SOURCES)).hexdigest()!=NEW_DIGEST:
        source=Path.home()/'.cache/lefttosolve470'/'symbolic-sources'/NEW_DIGEST
    assert sha256(b''.join((source/f).read_bytes() for f in SOURCES)).hexdigest()==NEW_DIGEST
    domain={m for m in range(1,1<<(len(primes_to(37))-1)) if bin(m).count('1')>=6}
    saved=set(base['finished'])
    assert saved<=domain and len(saved)==len(base['finished'])
    directory.mkdir(exist_ok=True)
    counts=Counter()
    for mask in sorted(domain-saved):
        dest=directory/f'{mask}.json'
        cmd=[sys.executable,str(source/'symbolic_last_prime.py'),'37','--mask',str(mask),
             '--cofactor','--variable-digits','--checkpoint',str(dest)]
        log=subprocess.check_output(cmd,text=True)
        record=json.loads(dest.read_bytes())
        assert (record['P'],record['sector'],record['required_prime'],record['digest'])==(37,mask,None,NEW_DIGEST)
        assert record['finished']==[mask] and not record['stats'].get('unresolved',0)
        assert log.strip().endswith('open 0')
        counts.update(record['stats'])
        print('verified',mask,flush=True)
    print('complete',len(saved),'+',len(domain-saved),'=',len(domain),
          'supplementary counts',dict(counts),'open 0',flush=True)


if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('snapshot',type=Path)
    cli.add_argument('sector_directory',type=Path)
    args=cli.parse_args()
    verify(args.snapshot,args.sector_directory)
