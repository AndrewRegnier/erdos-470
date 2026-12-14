"""Cross-check all native pair rejections by exact Python geometry on every prime."""
from math import isqrt
from rank7 import solve
import rank7
from collections import Counter
stats=Counter()
def primes(n):
 a=bytearray([1])*(n+1)
 for p in range(2,isqrt(n)+1):
  if a[p]:a[p*p::p]=bytes((n-p*p)//p+1)
 return [i for i in range(2,n+1) if a[i]]
small=primes(262144)
def exact(lo,hi,n,s,u,v,e):
 assert hi<2**36
 stats['span']+=hi-lo+1
 bits=bytearray([1])*(hi-lo+1)
 for p in small:
  if p*p>hi:break
  j=max(p*p,(lo+p-1)//p*p)-lo
  if j<len(bits):bits[j::p]=bytes((len(bits)-1-j)//p+1)
 stats['primes']+=bits.count(1)
 j=bits.find(1)
 while j!=-1:
  r=lo+j
  S=s*(r*r+r+1);D=2*n*r*r-S
  # Only discard if even the maximum last prime cannot make the
  # minimum index small enough. Integer upper endpoints retained.
  den=2*v*(r-1)-u*r
  if D>0:
   if den<=0:yield r
   else:
    q=2*v*(r-1)//den
    if q>r and 2*n*(r*q)**2+e>=S*(q*q+q+1):yield r
  j=bits.find(1,j+1)
rank7.candidates=exact
solve(11,7,500000)
print(stats)
