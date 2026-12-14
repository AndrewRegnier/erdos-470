import gzip,json,sys
from math import prod

def divisors(fs):
    ds=[1]
    for p,w,g,o in fs:
        old=ds[:]
        q=p
        while q<=w:
            ds.extend(d*q for d in old)
            q*=p
    return sorted(ds)

rows={}
for path in sys.argv[1:]:
    for e in map(json.loads,gzip.open(path,'rt')):
        if e[0]=='node':
            _,_,_,fs=e
            factors=list(fs)
        elif e[0]=='squarefreePrime':
            _,q=e
            factors=fs+[[q,q,q+1,False]]
        elif e[0]=='fixedLast':
            _,fq=e
        elif e[0]=='fixedLastPower':
            _,w,g=e
            factors=fs+[[fq,w,g,False]]
        elif e[0]=='witnessBits' and e[3] is None:
            _,n,s,_,h,mask=e
            ds=divisors(factors)[:-1]
            assert prod(f[1] for f in factors)==n
            bits=int(mask,16)
            selected=[d for i,d in enumerate(ds) if bits>>i&1]
            assert sum(selected)==s-2*n
            coordinates=[]
            for p,w,_,_ in factors:
                e=0
                while w>1:
                    w, rem = divmod(w,p)
                    assert rem==0
                    e += 1
                coordinates.append((p,e))
            rows[n]=(coordinates,mask)
print('import WitnessSearch\n\nnamespace OddWeirdSubproblems\n')
print('def pickedDivisors (fs : Coordinates) (mask : ℕ) : List ℕ :=')
print('  (((sortedDivisors fs).dropLast.zipIdx).filterMap fun (d, i) =>')
print('    if mask.testBit i then some d else none)\n')
print('def fallbackWitness : Nat → List Nat')
for n,(fs,mask) in sorted(rows.items()):
    print(f'  | {n} => pickedDivisors {fs} {mask}')
print('  | _ => []\n\nend OddWeirdSubproblems')
