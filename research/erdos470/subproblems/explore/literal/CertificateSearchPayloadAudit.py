"""Independently replay the merged sparse byte stream with exact integers."""

import argparse
import json
from bisect import bisect_right
from pathlib import Path
from CertificateSearchBlock import factors,n_s,unpack,cs
from CertificateSearchHintPayload import read_tree,walk
from CertificateSearchSparseStats import divisor_data
from CertificateSearchSparseSweep import proper_divisors

def read_varints(data,pos=0):
    x=s=0
    while True:
        a = data[pos]
        pos+=1
        x|=(a&127)<<s
        s+=7
        if a<128:return x,pos

def rank_divisor(rank,fs):
    y=1
    for p,e,_ in reversed(fs):
        rank,k=divmod(rank,e+1)
        y*=p**k
    assert rank==0
    return y

def rank_list(data,i,fs):
    cnt,i=read_varints(data,i)
    old=-1
    vals=[]
    for _ in range(cnt):
        gap,i=read_varints(data,i)
        assert gap>0
        old+=gap
        vals.append(rank_divisor(old,fs))
    return sorted(vals),i

def seed_from_ds(ds):
    vals=[]
    bits=1
    total=0
    for d in ds:
        if total+d>1024:break
        vals.append(d);bits|=bits<<d;total+=d
    return vals,total,bits

def grow(ds,seed,lo,hi,target):
    ws=[]
    prev=seed[-1]
    while hi<target:
        d=ds[bisect_right(ds,hi+1-lo)-1]
        assert d>prev
        ws.append(d)
        hi+=d
        prev=d
    assert len(ws)<96
    return ws

def check_witness(vals,n,s):
    assert len(vals)==len(set(vals)) and all(0<d<n and n%d==0 for d in vals)
    assert s==2*n+sum(vals)

def check_point(data,idx,key,pivot):
    hint=data[idx]
    idx+=1
    slot, j=divmod(hint,8)
    _,_,fs=unpack(key)
    f=factors(fs)
    n,s=n_s(f)
    rest=f[:slot]+f[slot+1:]
    co=fs[:slot]+fs[slot+1:]
    q=f[slot][0]
    h=(0,1,*(p for p,*_ in rest))[j]
    x=s-2*n-h*q
    ds,tot,bits,_=divisor_data(rest)
    vals=[h*q] if h else []
    cap=ds[-1]
    k=max(range(len(co)),key=lambda i:co[i][1])
    p,e,_=co[k]
    base=co[:k]+co[k+1:]
    if pivot:
        cnt,idx=read_varints(data,idx)
    else:
        cnt=63
    for j in range(cnt):
        if not pivot and x<=tot and bits>>x&1:
            break
        b=min(x,cap)
        if pivot:
            r,idx=read_varints(data,idx)
            u=rank_divisor(r,base)
            d=u*p**max(i for i in range(e+1) if u*p**i<=b)
            assert d==ds[bisect_right(ds,b)-1]
        else:
            d=ds[bisect_right(ds,b)-1]
        assert d>tot
        cap=d-1
        x-=d
        vals.append(d)
    assert x<=tot and bits>>x&1
    seed,_,_=seed_from_ds(ds)
    vals.extend(cs.interval_subset(tuple(seed),x))
    check_witness(vals,n,s)
    return idx

def check_sweep(data,idx,key):
    first,_,fs=unpack(key)
    f=factors(fs)
    n,s=n_s(f)
    d=2*n-s
    top=2*((s//d+1)//2)+1
    cut=max(min(top,t//(2*z-t)+1) if t<2*z else top
        for p,w,g,_ in f for z,t in [(n//p,s//g*(g-w))])
    first=max(first,cut)
    count,idx=read_varints(data,idx)
    ds=proper_divisors(f)
    seed,tot,bits=seed_from_ds(ds)
    low=(((1<<(tot//2+1))-1)&~bits).bit_length()
    high=tot-low
    for _ in range(count):
        assert first<top
        tag,idx=read_varints(data,idx)
        if tag==0:
            gap,idx=read_varints(data,idx)
            for q in range(first,first+gap):
                assert q%2==0 or not cs.prime(q)
            first+=gap
        elif tag==1:
            vals,idx=rank_list(data,idx,fs+((first,1,0),))
            if vals:
                check_witness(vals,n*first,s*(first+1))
            else:
                assert s*(first+1)==2*n*first or any(
                    s//g*(g-w)*(first+1)>=2*(n//q)*first for q,w,g,_ in f
                )
            first+=1
        else:
            selector,explicit=divmod(tag-2,2)
            j,sh=divmod(selector,2)
            h=(0,1,*(p for p,_,_ in fs))[j]
            shift=sh*n
            slope=d+h
            stop=min(top,(s-shift-low)//slope+1)
            target=s-shift-slope*first
            if explicit:
                growth,idx=rank_list(data,idx,fs)
                assert all(w in ds and w>seed[-1] for w in growth)
                assert len(growth)==len(set(growth))
            else:
                growth=grow(ds,seed,low,high,target)
            hi=high
            for w in growth:
                assert w+low<=hi+1
                hi+=w
            assert first<stop and target<=hi and s-shift-slope*(stop-1)>=low
            first=stop
    assert first>=top
    return idx

def main(prefix,tree_file,raw_actions,pivot):
    tree=read_tree(tree_file)
    payload=prefix.with_suffix('.bin').read_bytes()
    index=json.loads(prefix.with_suffix('.merged.blocks.json').read_text())
    keys={key:bool(wit) for key,wit,acts in map(json.loads,raw_actions.open())}
    i=0
    points=sweeps=0
    for root, cuts, fuel, offset, length, count in index:
        assert i==offset
        c=0
        for key,depth in walk(tree,root,set(cuts)):
            assert depth<=fuel
            c+=1
            if key in keys:
                if keys[key]:
                    i=check_point(payload,i,key,pivot)
                    points+=1
                else:
                    i=check_sweep(payload,i,key)
                    sweeps+=1
        assert c==count and i==offset+length
    assert i==len(payload)
    print(len(index),points,sweeps,i)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prefix", type=Path, help="Prefix of the merged .bin and .merged.blocks.json files")
    parser.add_argument("data", type=Path, help="Literal exporter JSON Lines data")
    parser.add_argument("--tree", type=Path, default=Path.home() /
                        ".cache/lefttosolve470/subproblem-build/nine-five.tree")
    parser.add_argument("--pivot-points", action="store_true")
    args = parser.parse_args()
    main(args.prefix, args.tree, args.data, args.pivot_points)
