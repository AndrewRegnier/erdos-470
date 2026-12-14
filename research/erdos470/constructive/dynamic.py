"""Scan existing literal seeds. This is a sample, not a distribution of possible witnesses."""
import csv
from math import gcd
from internal import seed
def scan():
 total=close=cert=0
 best={}
 for row in csv.DictReader(open('../pilot/sweep.csv')):
  total+=1
  B=int(row['core']);S=int(row['sigma']);D=2*B-S;h=gcd(2*B,S)
  if not (D>0 and 50*D<=B):continue
  close+=1
  if h<4 or B>10**11:continue
  a=seed(B)
  if not a:continue
  _,_,_,G,L=a
  if S<10*(G+1)*(D+2*L):continue
  k=(h-1)//(G+1)
  if k<1 or S<h*(G+1+2*L):continue
  cert+=1
  if h not in best:best[h]=(B,D,G,L,k)
 print(total,close,cert)
 print(sorted(best.items())[:8])
if __name__=='__main__':scan()
