"""Sample primes by 2-adic residue within adaptive geometric bands, cost exact callbacks separately."""
from maprows import *
from concurrent.futures import ThreadPoolExecutor
def job(mode):
 t=Path('speed'+mode+'17.cpp').read_text()
 start=t.index('  for(L from=' if mode=='A' else '  for(U l=(lo|1)')
 end=t.index('  nearsecs+=')
 t=t[:start]+'''
 L length='''+('cutoff-l;' if mode=='A' else 'cut-lo;')+'''
 for(L pos=0;pos<length;){
  L step=min(length-pos,max(1UL<<20,pos));
  L cnt=0,rounds=0,old=exactsent,prev=exactprime,save=kept;
  // 4096 odd q evenly spaced perturbed by hashed odd index.
  for(L i=0;i<4096;i++){
   L q=(l+pos+L(W(step)*(i*65536+((i*41317+rows*9151)%65536))/(4096*65536UL)))|1;
   if(q>h)continue;
   ++rounds;if(!mpz_probab_prime_p(Z(q).get_mpz_t(),10))continue;++cnt;
   '''+('consider(q);consider(q+1);' if mode=='A' else 'probe(q);probe(q+1);')+'''
  }
  cout<<rows<<" "<<pos<<" "<<step<<" "<<rounds<<" "<<cnt<<" "<<exactsent-old<<" "<<exactprime-prev<<" "<<kept-save<<"\\n";
  pos+=step;
 }
''' +t[t.index(' }\n};',end):]
 dest='price'+mode+'17';Path(dest+'.cpp').write_text(t);build(dest)
 for D in (10**8,10**10):
  if Path('last17',f'{dest}-{D}.log').exists():continue
  with Path('last17',f'{dest}-{D}.log').open('x') as f:subprocess.run(['/tmp/r7build/'+dest,'2','2','0'],input=Path(f'last17/huge{mode.lower()}{D}').read_bytes(),stdout=f,check=True)
with ThreadPoolExecutor(2) as pool:list(pool.map(job,'AP'))
