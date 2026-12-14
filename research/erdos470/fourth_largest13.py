"""Fourth-largest prime above 13 from two anchor supports and two exact trees."""
from argparse import ArgumentParser
from itertools import combinations
from math import prod
from pathlib import Path
import json

from six_distinct import stats, tree
from ranked_stride import covers_ranked
from variable_digit_box import variable_digit_box
from fringe_equation import excludes_small_excesses

SMALL = (3,5,7,11,13)
DIRECT = ((3,5,11,13), (3,7,11,13))


def verify_suppliers():
    supports = []
    for r in (4,5):
        for ps in combinations(SMALL,r):
            if prod(p+1 for p in ps) >= 2*prod(ps):
                continue
            total = ps+(23,47,53)
            if prod(total) > 2*prod(p-1 for p in total):
                supports.append(ps)
    assert supports == [(3,5,7,11), (3,5,7,13), *DIRECT]
    for last in (11,13):
        ps = (3,5,7,last)
        for p in (3,5,7):
            assert prod(t+1 for t in ps if t!=p)*(p*p+p+1) > 2*prod(ps)*p


def covers_final_interval(lo, factors):
    upper = prod(q if op else s for q,s,w,op in factors)
    den = prod(q-1 if op else w for q,s,w,op in factors)
    if upper >= 2*den:
        return False
    hi = (2*den-1)//(2*den-upper)
    if hi-lo < 500:
        return False
    frozen, slots = [], []
    for q,_,w,op in factors:
        a, power = 0, 1
        while power < w:
            a += 1
            power *= q
        assert power == w
        if op:
            slots.append((q,a,w))
        else:
            frozen.append((q,a))
    n = prod(w for _,_,w,_ in factors)
    return variable_digit_box(n,frozen,slots,lo,hi,excludes_small_excesses)


def run(support, checkpoint, max_nodes, use_stride=True, pair_digits=False):
    stats.clear()
    pending = None
    if checkpoint.exists():
        old = json.loads(checkpoint.read_text())
        assert tuple(old['support']) == support and old.get('use_stride', True) == use_stride
        pending = [(p,r,tuple(tuple(v) for v in f)) for p,r,f in old['pending']]
        stats.update(old['stats'])
    def save(stack):
        tmp = checkpoint.with_suffix('.tmp')
        tmp.write_text(json.dumps(dict(support=support, use_stride=use_stride, pending=stack, stats=stats)))
        tmp.replace(checkpoint)
    initial = tuple((p,p+1,p,True) for p in support)
    if pending is None:
        pending=[(23,3,initial)]
    start=stats['nodes']
    while pending and (max_nodes is None or stats['nodes']-start<max_nodes):
        p,r,f=pending.pop()
        if r in (1,2):
            p=max(47,p)
        if r == 2 and pair_digits:
            from variable_digit_pair import covers_pair
            if covers_pair(p,f):
                stats['two-prime digit interval']+=1
                stats['nodes']+=1
                if stats['nodes']%50000==0:
                    save(pending)
                continue
        if r == 1 and covers_final_interval(p,f):
            stats['variable digit interval']+=1
            stats['nodes']+=1
        elif use_stride and covers_ranked(p,r,f):
            stats['ranked stride']+=1
            stats['nodes']+=1
        else:
            pending.extend(tree(p,r,f,max_nodes=1,skip_anchors=False,all_parity_moduli=True))
        if stats['nodes']%50000==0:
            save(pending)
    save(pending)
    print(support, 'pending', len(pending),dict(stats),flush=True)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('index',type=int,choices=(0,1))
    parser.add_argument('checkpoint',type=Path)
    parser.add_argument('--max-nodes',type=int)
    parser.add_argument('--without-stride',action='store_true')
    args = parser.parse_args()
    verify_suppliers()
    run(DIRECT[args.index],args.checkpoint,args.max_nodes,not args.without_stride)
