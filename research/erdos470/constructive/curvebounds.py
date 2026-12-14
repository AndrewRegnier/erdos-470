from bounded2 import *
assert __debug__
ts=[t for t in range(S//(2*M-S)+1,1196000) if fmpz(t).is_prime()]
assert len(ts)==152
for t in ts:
 for a in range(1,6):
  if a<5 and gcd(M*t**a,S*((t**(a+1)-1)//(t-1)))>1:continue
  lo,hi,vmax,A,B=bounds(t,a,int(a==5))
  assert A<=32 and B<=23 and vmax<=(t*lo)**2
  print(t,a,lo,hi,vmax,A,B)
print("complete",len(ts))
