from bisect import bisect_right
from collections import Counter
import argparse
import bz2
import json
import re
import zlib
from math import prod
from pathlib import Path
import sys
from CertificateSearchSparse import cs, candidates

rootdir = Path.home()/'.cache/lefttosolve470/subproblem-build'


def unpack(key):
    p,r,slots = key.split(';')
    return int(p),int(r),tuple(tuple(map(int,s.split(','))) for s in slots.split(':'))


def slot(t):
    q,e,fixed = t
    return f'⟨{q},{e},{str(bool(fixed)).lower()}⟩'


def box(k):
    p,r,f = unpack(k)
    return f'⟨[{",".join(map(slot,f))}],{p},{r}⟩'


def factors(layout):
    return tuple((q,q**e,(q**(e+1)-1)//(q-1),not fixed) for q,e,fixed in layout)


def n_s(f):
    return prod(w for _,w,_,_ in f),prod(g for _,_,g,_ in f)


def greedy_growth(ds, a, b, count, target):
    pool=ds[count:]
    growth=[]
    while b < target:
        j=bisect_right(pool, b-a+1)-1
        if j < 0:
            return None
        d=pool.pop(j)
        growth.append(d)
        b+=d
    return sorted(growth)


def exact_witness(f, n, s):
    if s == 2*n:
        return []
    for p,w,g,_ in f:
        if s//g*(g-w)>=2*(n//p):
            return []
    coords = []
    for p,w,_,_ in f:
        e = 0
        while w>1:
            w//=p
            e+=1
        coords.append((p,e))
    ds=min((sorted(ds) for ds,c,i,h in candidates(coords) if not c),key=len,default=None)
    if ds is None:
        if n in FALLBACK:
            m = FALLBACK[n]
            ds = [d for i,d in enumerate(cs.divisors(f)[:-1]) if m >> i & 1]
        else:
            ds=sorted(cs.leaf_subset(f,s-2*n)[0])
    assert sum(ds)==s-2*n and len(ds)==len(set(ds))
    assert all(0<v<n and n%v==0 for v in ds)
    return ds


def sweep(key,stop):
    lo,r,layout=unpack(key)
    f=factors(layout)
    n,s=n_s(f)
    delta=2*n-s
    assert r==1
    bound,i=max((min(stop, (t//(2*z-t)+1) if 2*z>t else stop),i) for i,(q,w,g,_) in enumerate(f) for z,t in [(n//q,s//g*(g-w))])
    result=[]
    first=lo
    if first<bound:
        result.append(('d', i, bound))
        first=bound
    if first>=stop:
        return result
    proper=cs.divisors(f)[:-1]
    a,b,bits,_=cs.interval_data(tuple(proper))
    small=proper[:len(bits)-1]
    seed_b=sum(small)-a
    while first < stop:
        eligible=[]
        for h in (0,1,*(q for q,*_ in f)):
            for shift in (0,n):
                x=s-shift-(delta+h)*first
                if a<=x<=b:
                    endpoint=min(stop,(s-shift-a)//(delta+h)+1)
                    eligible.append((endpoint,-x,h,shift))
        if eligible:
            endpoint,negative_x,h,shift=max(eligible)
            x=-negative_x
            assert endpoint>first and s-shift-(delta+h)*(endpoint-1)>=a
            growth=greedy_growth(proper,a,seed_b,len(small),x)
            assert growth is not None
            result.append(('i', endpoint, (small,growth,a,seed_b,h,shift)))
            stats['growth_values']+=len(growth)
            stats['seed_values']+=len(small)
            stats['intervals']+=1
            first=endpoint
        else:
            if first%2==0 or not cs.prime(first):
                endpoint=first+1
                while endpoint<stop and (endpoint%2==0 or not cs.prime(endpoint)):
                    endpoint+=1
                result.append(('c', endpoint))
                first=endpoint
            else:
                ds=exact_witness(f+((first,first,first+1,True),), n*first,s*(first+1))
                result.append(('p', ds))
                stats['sweep_point_divisors']+=len(ds)
                stats['sweep_point']+=1
                first+=1
    return result


def plan(key):
    p,r,layout=unpack(key)
    f=factors(layout)
    n,s=n_s(f)
    ks=tree[key]
    if not ks:
        if r == 0 and s>2*n:
            ds = REPLACEMENTS.get(key)
            if ds is None and REUSED is not None:
                ds = REUSED.get(key, (None, None))[0]
                if ds is None:
                    return None, None
            if ds is None:
                ds = exact_witness(f,n,s)
            else:
                assert len(ds) == len(set(ds)) and ds == sorted(ds)
                assert s == 2 * n + sum(ds) and all(0 < d < n and n % d == 0 for d in ds)
            if ds:
                stats['point_divisors']+=len(ds)
                stats['point']+=1
                return ds,None
    elif len(ks)==1 and r==1 and p < 2 * (((s // (2*n-s)) + 1) // 2) + 1:
        stop=(unpack(ks[0])[0])
        if REUSED is None:
            act = sweep(key, stop)
        else:
            act = REUSED.get(key, (None, None))[1]
        if act:
            return None, act
    return None,None


def format_action(act):
    typ,*payload=act
    if typ=='d':
        return '.nonprimitive {} {}'.format(*payload)
    if typ=='c':
        return '.composite {}'.format(*payload)
    if typ=='p':
        return '.point {}'.format(*payload)
    limit,(small,growth,a,b,h,shift)=payload
    return f'.interval {limit} ⟨{small},{growth},{a},{b},{h},{shift}⟩'


def coordinates(ds,layout):
    out=[]
    for d in ds:
        i=0
        for p,e,_ in layout:
            j=0
            while d%p == 0:
                d//=p
                j+=1
            assert j<=e
            i=i*(e+1)+j
        assert d==1
        out.append(i)
    return out


def varint(out,n):
    assert n>=0
    while n>=128:
        out.append((n&127)|128)
        n>>=7
    out.append(n)


def ranks(out,ds,layout):
    rr=coordinates(ds,layout)
    varint(out,len(rr))
    for i in rr:
        varint(out,i)


def pack(index,key,wit,acts,table):
    p,r,layout=unpack(key)
    if wit is not None:
        varint(table,2*index)
        ranks(table,wit,layout)
    if acts is not None:
        varint(table,2*index+1)
        varint(table,len(acts))
        first=p
        n,s=n_s(factors(layout))
        for action in acts:
            kind,*payload=action
            table.append('dicp'.index(kind))
            if kind=='d':
                i,end=payload
                varint(table,i)
                varint(table,end-first)
                first=end
            elif kind=='i':
                end,(small,growth,a,b,h,sh)=payload
                multidx=(0,1,*(q for q,_,_ in layout)).index(h)
                assert sh in (0,n)
                varint(table,multidx*2+(sh==n))
                stop=2 * (((s // (2*n-s)) + 1) // 2) + 1
                assert end==min(stop,(s-sh-a)//(2*n-s+h)+1)
                ranks(table,growth,layout)
                first=end
            elif kind=='c':
                end,=payload
                varint(table,end-first)
                first=end
            else:
                ds,=payload
                ranks(table,ds,layout+((first,1,0),))
                first+=1


def emit(key,quota,tactic):
    global counter, node_index
    pending = [(key,1)]
    block_nodes = []
    depth=1
    for _ in range(quota):
        if not pending:
            break
        k,at=pending.pop()
        block_nodes.append(k)
        depth=max(depth,at)
        pending.extend((kk,at+1) for kk in reversed(tree[k]))
    frontier=[(k,emit(k,quota,tactic)) for k,_ in pending]
    depth=max([depth]+[d for _,d in pending])
    counter+=1
    name=f'block{counter}'
    points=[]
    sweeps=[]
    for k in block_nodes:
        w,a=plan(k)
        node_index+=1
        if w is not None:
            points.append((k,w))
        if a is not None:
            sweeps.append((k,a))
        if w is not None or a is not None:
            data.write(json.dumps((k,w,a),separators=(',',':'))+'\n')
            pack(node_index,k,w,a,encoded)
    for suffix,ty,rows in [('point','List ℕ',points),('sweep','List SweepAction',sweeps)]:
        head=f'private def {name}_{suffix} : Box → {ty}'
        if not rows:
            print(head+' := fun _ => []')
            continue
        print(head)
        for k,row in rows:
            values=str(row) if suffix=='point' else '['+',\n      '.join(map(format_action,row))+']'
            print(f'  | {box(k)} => {values}')
        print('  | _ => []')
    point_name=f'{name}_point'
    sweep_name=f'{name}_sweep'
    p=unpack(key)[0]
    cut=' || '.join(f'boxEqual b {child}' for _,child in frontier)
    cut=(f'fun b => {cut}') if cut else 'fun _ => false'
    print(f'private def {name} : Box := {box(key)}')
    print(f'private theorem {name}Closed : {name}.Closed := by')
    print(f'  apply literalReplay_closes (inputs := ⟨{point_name},{sweep_name}⟩) (cut := {cut}) (fuel := {depth})')
    if frontier:
        print('  · intro b hb')
        if len(frontier)==1:
            print(f'    have eq := (boxEqual_iff_eq _ _).mp hb\n    subst b\n    exact {frontier[0][1]}Closed')
        else:
            print('    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb')
            cases='rfl'
            for _ in frontier[1:]:
                cases=f'({cases} | rfl)'
            print(f'    rcases hb with {cases}')
            for _,child in frontier:
                print(f'    · exact {child}Closed')
    else:
        print('  · simp')
    print(f'  · exact (show 1 < {p} by decide)\n  · exact ⟨{p//2},rfl⟩\n  · {tactic}\n')
    if counter%25==0:
        print(f'blocks={counter} nodes={node_index}',file=sys.stderr,flush=True)
    return name


if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Emit literal witness and sweep blocks for the Lean wide replay tree')
    parser.add_argument('root',nargs='?',default='5;4;3,2,0')
    parser.add_argument('--quota',type=int,default=800)
    parser.add_argument('--tree',type=Path,default=rootdir/'nine-five.tree')
    parser.add_argument('--fallback',type=Path,default=rootdir/'BulkFallback-body.lean')
    parser.add_argument('--reuse-data', type=Path,
                        help='Reuse literal JSON Lines records from an earlier generation')
    parser.add_argument('--replacement-witnesses', type=Path,
                        help='Optional JSON Lines pairs of box keys and shorter explicit divisor lists')
    parser.add_argument('--tactic',default='decide +kernel')
    parser.add_argument('--prefix',type=Path,default=Path('/tmp/CertificateSearchFull'))
    args=parser.parse_args()
    tree={}
    for row in args.tree.read_text().splitlines():
        k,*ks=row.split('|')
        tree[k]=tuple(filter(None,ks))
    FALLBACK={}
    for row in args.fallback.read_text().splitlines():
        m=re.match(r'  \| (\d+) => pickedDivisors .* (0x[0-9a-f]+)$',row)
        if m: FALLBACK[int(m[1])]=int(m[2],16)
    REPLACEMENTS = {}
    if args.replacement_witnesses:
        with args.replacement_witnesses.open() as source:
            REPLACEMENTS = dict(map(json.loads, source))
    REUSED = None
    if args.reuse_data:
        with args.reuse_data.open() as source:
            REUSED = {key: (point, sweep) for key, point, sweep in map(json.loads, source)}
    stats=Counter()
    counter=node_index=0
    encoded=bytearray()
    print('import LiteralReplay\n\nnamespace OddWeirdSubproblems\n\nset_option maxRecDepth 80000\nset_option maxHeartbeats 0\n')
    with args.prefix.with_suffix('.jsonl').open('w') as data:
        name=emit(args.root,args.quota,args.tactic)
    print(f'theorem nineFiveRootClosed : ({box(args.root)} : Box).Closed := {name}Closed')
    print('\nend OddWeirdSubproblems\n#print axioms OddWeirdSubproblems.nineFiveRootClosed')
    args.prefix.with_suffix('.rank').write_bytes(encoded)
    args.prefix.with_suffix('.rank.bz2').write_bytes(bz2.compress(encoded))
    args.prefix.with_suffix('.rank.zlib').write_bytes(zlib.compress(encoded,9))
    print(counter,node_index,dict(stats),file=sys.stderr)
