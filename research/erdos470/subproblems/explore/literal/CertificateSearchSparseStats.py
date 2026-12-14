from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from pathlib import Path
import bz2,json,sys,zlib
from CertificateSearchBlock import unpack, factors, n_s, coordinates, varint, cs

@lru_cache(maxsize=4096)
def divisor_data(f):
    ds=cs.divisors(f)
    total=0
    bits=1
    seed=[]
    for d in ds:
        if total+d>1024:
            break
        seed.append(d)
        total+=d
        bits|=bits<<d
    return ds,total,bits,sum(ds)


def witness(ds, seed_sum, bits, target):
    cap=ds[-1]
    for fuel in range(64):
        if target <= seed_sum and (bits >> target) & 1:
            return fuel,target
        i=bisect_right(ds,min(cap,target))
        if not i or ds[i-1]<=seed_sum:
            return None
        d=ds[i-1]
        cap=d-1
        target-=d
    return None


def explicit_witness(f, target, hint):
    steps, _, slot, h, _, reflected, seed_target = hint
    assert not reflected
    q = f[slot][0]
    rest = f[:slot] + f[slot + 1:]
    ds, total, bits, _ = divisor_data(rest)
    cap = ds[-1]
    target -= h * q
    chosen = [h * q] if h else []
    for _ in range(steps):
        d = ds[bisect_right(ds, min(cap, target)) - 1]
        chosen.append(d)
        cap = d - 1
        target -= d
    assert target == seed_target and (bits >> target) & 1
    seed = []
    remaining = total
    for d in ds:
        if not remaining:
            break
        assert d <= remaining
        seed.append(d)
        remaining -= d
    assert not remaining
    return sorted(chosen + list(cs.interval_subset(tuple(seed), target)))


def trial(f,target,allow_reflection,arr):
    for i in reversed(range(len(f))):
        p,_,_,_=f[i]
        rest=f[:i]+f[i+1:]
        ds,seed_sum,bits,total=divisor_data(rest)
        for j,h in enumerate((0,1,*(q for q,*_ in rest))):
            x=target-h*p
            if x<0 or x>total: continue
            for ref in range(1+allow_reflection):
                v=(total-x) if ref else x
                candidate=witness(ds,seed_sum,bits,v)
                if candidate is not None:
                    arr.append((candidate[0],len(ds),i,h,j,ref,candidate[1]))


def main(loc):
    stats=Counter()
    failures=[]
    results=[]
    greedfails=[]
    enc=[bytearray() for _ in range(2)]
    for line in open(loc):
        key,wit,acts=json.loads(line)
        if not wit:
            continue
        p,r,layout=unpack(key)
        f=factors(layout)
        n,s=n_s(f)
        x=s-2*n
        cand=[]
        trial(f,x,True,cand)
        stats['points']+=1
        with_comp=min(cand,default=None)
        direct=min((x for x in cand if not x[5]),default=None)
        for label,c in enumerate((direct,with_comp)):
            if c is not None:
                stats['success'+str(label)]+=1
                stats['greedy_steps'+str(label)]+=c[0]
                enc[label].append(1+16*c[2]+2*c[4]+c[5])
            else:
                enc[label].append(0)
                if label:
                    failures.append((key,n,s,wit))
                else:
                    greedfails.append((key,n,s,wit,with_comp))
                ids=sorted(coordinates(wit,layout))
                varint(enc[label],len(ids))
                for k,j in zip(ids,[-1]+ids):
                    varint(enc[label],k-j)
        results.append((key,direct,with_comp))
        if stats['points']%5000==0:
            print(stats,flush=True)
    print(stats,len(failures),flush=True)
    for i,e in enumerate(enc):
        print(i,len(e),len(zlib.compress(e,9)),len(bz2.compress(e)),flush=True)
    for name,rows in [('sparse-both-fallback',failures),('sparse-direct-fallback',greedfails),('sparse-selected',results)]:
        with loc.with_suffix('.'+name+'.jsonl').open('w') as out:
            for row in rows: out.write(json.dumps(row,separators=(',',':'))+'\n')

    with loc.with_suffix('.sparse-witnesses.jsonl').open('w') as out:
        for key, direct, _ in results:
            if direct is None:
                continue
            _, _, layout = unpack(key)
            f = factors(layout)
            n, s = n_s(f)
            ds = explicit_witness(f, s - 2 * n, direct)
            assert len(ds) == len(set(ds)) and sum(ds) == s - 2 * n
            assert all(0 < d < n and n % d == 0 for d in ds)
            out.write(json.dumps((key, ds), separators=(',', ':')) + '\n')


if __name__=='__main__':
    main(Path(sys.argv[1]))
