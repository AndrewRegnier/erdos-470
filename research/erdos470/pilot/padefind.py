"""Produce short polynomial certificates. Requires python-flint."""
import json,sys
from flint import fmpz_mat

def find(k,d):
    L=k+d
    # Coefficients of sqrt(G(4x)).
    a=[1]
    for i in range(1,L):
        a.append(((4**i if i%2 else 0)-sum(a[j]*a[i-j] for j in range(1,i)))//2)
    # Scale the polynomial variable by 2^28. Keep the large columns only.
    rows=[]
    for j in range(d):
        row=[(4**L << (28*j+14)) if i==j else 0 for i in range(d)]
        row.extend(a[i-j]*4**(L-i+j) << (28*(i-k+1)) for i in range(k-1,L))
        rows.append(row)
    mat=fmpz_mat(rows).lll(delta=.76)
    out=[]
    for r in mat.tolist()[:6]:
        b=[int(r[i])>>(28*i+14) for i in range(d)]
        A=[sum(b[j]*a[i-j]//4**(i-j) for j in range(min(i+1,d))) for i in range(L)]
        size=sum(abs(x)<<(28*i) for i,x in enumerate(A))+sum(abs(x)<<(28*(i+k)-13) for i,x in enumerate(b))
        if size<1<<(28*L):
            out.append([A,b])
    print(k,d,len(out),size.bit_length()-28*L,flush=True)
    if len(out)>=2:
        with open(f'pade{k}.json','w') as f:
            json.dump(out[:3],f)
if __name__=='__main__':
    for k in map(int,sys.argv[1:]):
        find(k,k//3+4)
