"""Run restartable rank-seven searches and disjoint odd-part intervals."""
import argparse
from collections import Counter
from datetime import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent.parent
sys.path.insert(0, str(SOURCE))
import seven_distinct as seven
import oddpart_inverse as inverse


def save(path, data):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as out:
        json.dump(data, out)
    Path(out.name).replace(path)


def rank(sector, deadline, state):
    b = int(sector[-1])
    root = ((3,13,9,True),(b,b+1,b,True))
    args = (11,5,root)
    checkpoint = HERE / (sector + ".stack")
    meta = dict(sector=sector, sources=seven.source_digests(), root="9+second;next=11;five slots")
    pending = seven.read_checkpoint(checkpoint, meta) if checkpoint.exists() else None
    while time.time() < deadline and (pending is None or pending):
        pending = seven.tree(*args, pending=pending, max_nodes=10000,
                             two_prime_scan=seven.scan, skip_anchors=True, all_parity_moduli=True)
        seven.write_checkpoint(checkpoint, meta, pending)
        state.update(nodes=seven.stats["nodes"], stack=len(pending), stats=dict(seven.stats))
        publish(state)
    return pending == []


def oddparts(deadline, state):
    import math
    from array import array
    # Keep only one segment's least odd factors; trial divide by primes through sqrt(end).
    class Segment:
        def __init__(self, lo, hi):
            self.lo = lo
            size = (hi-lo+1)//2
            self.data = array('I', [0])*size
            for p in range(3, math.isqrt(hi)+1, 2):
                if not inverse.prime(p):
                    continue
                first = max(p*p, ((lo+p-1)//p)*p)
                if first%2 == 0:
                    first += p
                for i in range((first-lo)//2, size, p):
                    if not self.data[i]:
                        self.data[i] = p

        def __getitem__(self, idx):
            n = idx*2+1
            if n < self.lo:
                return small[idx]
            return self.data[(n-self.lo)//2]

    # Use the original sieve for all smaller residuals within this 100M block.
    lo = state.get('through', 10000000) + 1
    while time.time() < deadline:
        hi = ((lo-1)//100000000+1)*100000000
        if hi > 3000000000:
            return True
        search = inverse.Search(hi)
        small = inverse.odd_sieve(hi//3+2)
        while lo <= hi and time.time() < deadline:
            end = min(lo+199999,hi)
            sieve = Segment(lo,end)
            for t in range(lo,end+1,2):
                search.inverse(t, inverse.divisor_info(t,sieve))
            counts = Counter(state.get('stats',{}))
            counts.update(search.counts)
            state.update(through=end,stats=dict(counts),hits=sorted(search.hits))
            publish(state)
            if search.hits:
                raise RuntimeError("Candidate found. Preserve replay for verification.")
            search.counts.clear()
            lo = end+1
    return False


def publish(state):
    state['updated'] = time.time()
    save(HERE/(state['lane']+'.json'), state)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('lane',choices=['rank5','rank7','oddparts'])
    parser.add_argument('--until',required=True)
    args = parser.parse_args()
    deadline = datetime.fromisoformat(args.until).timestamp()
    os.nice(10)
    lock = (HERE/(args.lane+'.lock')).open('a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    path = HERE/(args.lane+'.json')
    state = json.loads(path.read_text()) if path.exists() else dict(lane=args.lane,started=time.time())
    if args.lane=='oddparts':
        digest = hashlib.sha256((SOURCE/'oddpart_inverse.py').read_bytes()).hexdigest()
        if state.get('source',digest)!=digest or state.get('hits'):
            raise RuntimeError('Check earlier replay before continuing')
        state['source']=digest
    state.update(status='running',deadline=deadline,pid=os.getpid())
    publish(state)
    try:
        done = oddparts(deadline,state) if args.lane=='oddparts' else rank(args.lane,deadline,state)
        state['status'] = 'complete' if done else 'paused'
    except BaseException:
        state.update(status='interrupted',error=traceback.format_exc()[-1200:])
        raise
    finally:
        publish(state)
