from pathlib import Path
from collections import Counter
from functools import lru_cache
from math import prod
from CertificateSearchBlock import unpack, factors, n_s, coordinates, varint
import sys,json,bz2,zlib,lzma

path=Path(sys.argv[1])
raw=path.read_bytes()
print('json',len(raw), len(bz2.compress(raw)),len(zlib.compress(raw,9)),len(lzma.compress(raw,preset=9)))
rows=[]
for l in raw.splitlines():
    try:
        rows.append(json.loads(l))
    except json.JSONDecodeError:
        break


@lru_cache(maxsize=250_000)
def properties(key):
    p,r,f=unpack(key)
    n,s=n_s(factors(f))
    return p,r,f,n,s


def pack_list(ds, layout, use_delta):
    ints=coordinates(ds,layout)
    if use_delta:
        ints.sort()
        ints=[x-prev for x,prev in zip(ints,[-1]+ints)]
    return tuple(ints)


def shape(key):
    p,r,layout,n,s=properties(key)
    return [(q,e) for q,e,_ in layout]


def analyse(deltas, dictionary, keytype):
    encoded=bytearray()
    prev_n=0
    list_pool={}
    points_seen=set()
    sweeps_seen=set()
    for i,(key,wit,acts) in enumerate(rows):
        p,r,layout,n,s=properties(key)
        if wit is not None:
            if n in points_seen: continue
            points_seen.add(n)
            if keytype==1:
                varint(encoded,n)
            elif keytype==2:
                varint(encoded,(n-prev_n)*2 if n>=prev_n else (prev_n-n)*2-1)
                prev_n=n
            elif keytype==3:
                varint(encoded,i)
            pack_wit(wit,layout,deltas,encoded,list_pool if dictionary else None)
        if acts is not None:
            if (n,p) in sweeps_seen: continue
            sweeps_seen.add((n,p))
            if keytype==1:
                varint(encoded,n)
                varint(encoded,p)
            elif keytype==2:
                varint(encoded,(n-prev_n)*2 if n>=prev_n else (prev_n-n)*2-1)
                prev_n=n
                varint(encoded,p)
            elif keytype==3:
                varint(encoded,i)
            varint(encoded,len(acts))
            for kind,*payload in acts:
                encoded.append('dicp'.index(kind))
                if kind=='d':
                    i,end=payload
                    varint(encoded,i)
                    varint(encoded,end-p)
                    p=end
                elif kind=='i':
                    end,(small,growth,a,b,h,sh)=payload
                    multidx=(0,1,*(q for q,_,_ in layout)).index(h)
                    assert sh in (0,n)
                    varint(encoded,multidx*2+(sh==n))
                    pack_wit(growth,layout,deltas,encoded,list_pool if dictionary else None)
                    p=end
                elif kind=='c':
                    end,=payload
                    varint(encoded,end-p)
                    p=end
                else:
                    ds,=payload
                    pack_wit(ds,layout+((p,1,0),),deltas,encoded,list_pool if dictionary else None)
                    p+=1
    print('delta=',deltas,'dict=',dictionary,'keytype=',keytype, 'points',len(points_seen),'sweeps',len(sweeps_seen), 'unique',len(list_pool), 'bytes',len(encoded),len(bz2.compress(encoded)),len(zlib.compress(encoded,9)),len(lzma.compress(encoded,preset=9)),flush=True)


def pack_wit(ds,layout,deltas,encoded,seen):
    ints=pack_list(ds,layout,deltas)
    if seen is not None:
        old=seen.get(ints)
        if old is None:
            seen[ints]=len(seen)+1
            varint(encoded,len(ints)*2)
        else:
            varint(encoded,old*2+1)
            return
    else:
        varint(encoded,len(ints))
    for i in ints:
        varint(encoded,i)


for key_type in (0,3,1,2):
    for delta in (False,True):
        for dic in (False,True):
            analyse(delta,dic,key_type)
