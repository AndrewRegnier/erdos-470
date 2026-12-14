import variable as v, sqlite3, json,math
def examine(f,start):
 n,s,d,u=v.bounds(f)
 if s>=2*n or u*start**2<=2*d*(start-1)**2:return
 if u<2*d:
  high=(4*d-1)//(2*d-u)
  if high>v.LIMIT:
   print(f,high,'min',4*n//(2*n-s),'h',math.gcd(2*n,v.bounds(tuple(t for t in f if not t[2]))[1]),flush=True)
  return
 _,i=min((p**(e+1),i) for i,(p,e,o) in enumerate(f) if o)
 p,e,_=f[i]
 for t in ((p,e,False),(p,e+1,True)):examine(f[:i]+(t,)+f[i+1:],start)
if __name__=='__main__':
 for i,f,start in sqlite3.connect('variable.sqlite').execute("select id,factors,start from results where result='prime ceiling' or id=34861"):
  print(i);examine(tuple(map(tuple,json.loads(f))),start)
