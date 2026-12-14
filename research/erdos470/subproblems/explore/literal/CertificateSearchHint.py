"""Check how often one cofactor and shift suffice for the ordinary witness generator."""
from CertificateSearchBlock import unpack, factors, n_s, coordinates, varint
from CertificateSearchSparse import cs, compress
from collections import Counter
from pathlib import Path
import bz2
import re
import json
import sys
import zlib

SRC=Path.home()/'.cache/lefttosolve470/subproblem-build/BulkFallback-body.lean'
fallback={}
for row in SRC.read_text().splitlines():
    m=re.match(r'  \| (\d+) => pickedDivisors .* (0x[0-9a-f]+)$',row)
    if m: fallback[int(m[1])]=int(m[2],16)

def hints(n, s, f):
    offset=s-2*n
    for i in reversed(range(len(f))):
        q=f[i][0]
        rests=tuple(f[:i]+f[i+1:])
        ds=tuple(cs.divisors(rests))
        shifts=(0,1,*(p for p,*_ in rests))
        for j,h in enumerate(shifts):
            target=offset-h*q
            sel=cs.interval_subset(ds,target)
            if sel is not None:
                yield i,j,len(ds),len(sel)


def save(out,n):
    varint(out,n)


def pack_ranks(out,layout,ds):
    rks=sorted(coordinates(ds,layout))
    save(out,len(rks))
    for k,j in zip(rks,[-1]+rks):
        save(out,k-j)


def run(loc):
    stats=Counter()
    max_ds=0
    max_sel=0
    max_ds_data=None
    max_sel_data=None
    point_ranks=bytearray()
    point_hints=bytearray()
    sweeps_ranks=bytearray()
    sweeps_hints=bytearray()
    points_seen=set()
    sweeps_seen=set()
    rows=[]
    for row in open(loc):
        key,wit,acts=json.loads(row)
        p,r,lay=unpack(key)
        f=factors(lay)
        n,s=n_s(f)
        if wit and n not in points_seen:
            points_seen.add(n)
            stats['point']+=1
            pack_ranks(point_ranks,lay,wit)
            cand=list(hints(n,s,f))
            if not cand:
                stats['fallback']+=1
                if n not in fallback:
                    print('fallback absent',n,file=sys.stderr)
                point_hints.append(0)
                pack_ranks(point_hints,lay,wit)
                rows.append((key, None, wit))
            else:
                # Minimize number of divisors in the chosen cofactor.
                # Among tied cofactors prefer the shortest reconstructed witness.
                i,j,d,w=min(cand,key=lambda q:q[2:])
                stats['autogen_divisors']+=d
                stats['autogen_witness']+=w
                if d>max_ds:
                    max_ds=d
                    max_ds_data=(key,i,j,d,w)
                if w>max_sel:
                    max_sel=w
                    max_sel_data=(key,i,j,d,w)
                point_hints.append(1+8*i+j)
                rows.append((key, (i,j,d,w), wit))
        if acts and (n,p) not in sweeps_seen:
            sweeps_seen.add((n,p))
            stats['sweep']+=1
            save(sweeps_ranks,len(acts))
            save(sweeps_hints,len(acts))
            for kind,*payload in acts:
                for out in (sweeps_ranks,sweeps_hints):
                    out.append('dicp'.index(kind))
                if kind=='d':
                    i,end=payload
                    p=end
                elif kind=='i':
                    end,(_,growth,_,_,h,sft)=payload
                    j=(0,1,*(q for q,_,_ in lay)).index(h)
                    keybyte=j*2+(sft!=0)
                    for out in (sweeps_ranks,sweeps_hints):
                        save(out,keybyte)
                    pack_ranks(sweeps_ranks,lay,growth)
                    p=end
                elif kind=='c':
                    end,=payload
                    for out in (sweeps_ranks,sweeps_hints):
                        save(out,end-p)
                    p=end
                else:
                    ds,=payload
                    for out in (sweeps_ranks,sweeps_hints):
                        pack_ranks(out,lay+((p,1,0),),ds)
                    p+=1
    for label,out in (('point-ranks',point_ranks),('point-hints',point_hints),('sweep-ranks',sweeps_ranks),('sweep-hints',sweeps_hints)):
        print(label,len(out),len(zlib.compress(out,9)),len(bz2.compress(out)),flush=True)
        loc.with_suffix('.'+label).write_bytes(out)
    print(stats,'largest cofactor',max_ds_data,'largest witness',max_sel_data)
    with loc.with_suffix('.hints.jsonl').open('w') as target:
        for row in rows: target.write(json.dumps(row,separators=(',',':'))+'\n')


if __name__=='__main__':
    run(Path(sys.argv[1]))
