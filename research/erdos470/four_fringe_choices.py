"""Low digit rows for four primes of diameter at most 40 at a covered core."""
from itertools import combinations,product
from collections import Counter
from math import prod

# Missing full-core sums are m+j inside the central band.
holes={-23,-20,-8,-5,-4,-3,-2,-1,2,14,17}
digits=(0,1,3,4)
def check():
    counts=Counter()
    exceptional=[]
    for ds in combinations(range(2,41,2),3):
        offsets=(0,)+ds
        if any(len({v%p for v in offsets})==p for p in (3,5,7)):
            continue
        counts['admissible diameters and offsets']+=1
        for t in range(2,24):
            # t=22,23 represent both parities for all t>=22, using placements of at most 4
            # units away from the first prime. At most 17 can be missing.
            moves={sum(v*d for v,d in zip(vs,ds)) for vs in product(digits,repeat=3)
                   if sum(vs)<=4 and t>=sum(vs) and t-sum(vs) not in (2,14,17)}
            assert moves
            # e is even, P and m are odd: v-m = e-tP-m is of parity t+1.
            bad={min(moves)+j for j in holes}
            for move in moves:bad.intersection_update(move+j for j in holes)
            if bad:
                assert all((v-t-1)%2 for v in bad)
                exceptional.append((offsets,t,tuple(sorted(bad))))
                counts['odd-target exceptions']+=1
                continue
            counts['covered rows']+=1
    assert exceptional==[((0,4,16,22),2,(18,)),((0,6,18,22),2,(20,))]
    print(dict(counts))

if __name__=='__main__':check()
