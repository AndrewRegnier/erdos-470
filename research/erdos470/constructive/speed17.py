from maprows import *
for mode in ['A','P']:
 s=Path('far'+mode+'17.cpp').read_text()
 # Approximate the quotient, correcting with an exact signed residual.
 fast='''
inline W rounded(W a,W b){
  // a/b fits below 2^80 here. Computing one correction suffices in normal cases.
  W j=W(double(a)/double(b));
  if(j*b>a){
   W d=j*b-a;
   j-=d<=b?1:1+(d-1)/b;
  }else if(a-j*b>=b){
   W d=a-j*b;
   j+=d<2*b?1:d/b;
  }
  return j;
}
inline W scaled(W a,W b,L mod){
  W j=rounded(a,b);
  W rem=(a-j*b)*mod;
  L k=L(double(rem)/double(b));
  if(k*b>rem)--k;
  else if((k+1)*b<=rem)++k;
  return j*mod+k;
}
'''
 s=s.replace('struct Search{',fast+'struct Search{')
 s=s.replace('return a/b*mod+((a%b)*mod)/b;','return scaled(a,b,mod);').replace('return (num/den)*F+((num%den)*F)/den;','return scaled(num,den,F);')
 # Scale the chord length by 2; exact chord sag increased to 2/L
 s=s.replace('beta+24*b','beta+80*b').replace('ceilB+24*root','ceilB+80*root')
 s=s.replace('(x-beta)/b','(x-beta)*2/b').replace('(x-ceilB)/root','(x-ceilB)*2/root')
 s=s.replace('60000','90000')
 s=s.replace('(F+L-1)/L','(2*F+L-1)/L').replace('(mod+n-1)/n','(2*mod+n-1)/n')
 # Exact chord phase before coordinate recovery.
 s=s.replace('points++;probe(x+pos);','points++;if((U(y)-pos*k)%F<=err||(U(y)-pos*k+2)%F<=err)probe(x+pos);')
 # For decreasing slope rounded down, true chord minus affine interpolant is <=1/F.
 s=s.replace('if((U(y)-pos*k)%F<=err||(U(y)-pos*k+2)%F<=err)','if(((U(y)-pos*k+2)&(F-1))<=err+3)')
 s=s.replace('W y=high*(X-1)/den;', 'W y=rounded(high*(X-1),den);')
 s=s.replace('if(y<((~W(0)-slack*scale)/lower)&&y*lower+slack*scale<low*(X-1))return;', 'if(y*lower+slack*scale<low*(X-1))return;')
 # Above the pole low denominator differs from upper by at most 2 scale units. Retain guard near pole.
 s=s.replace('if(y*lower+slack*scale<low*(X-1))return;', 'if(den>4*scale&&y*lower+slack*scale<low*(X-1))return;')
 # Tight upper bound on variation from the endpoint radius via derivative.
 if mode=='A':
  s=s.replace('W lower=val(x,low-(scale/(x-1)+1));','''L j=L((W(x)*scale)/(W(x)*scale-high))+1;
  W bound=(high-low+scale/(x-1)+1)*j*j;
  W lower=left-(bound*mod/scale+2);''')
 else:
  s=s.replace('W z=value(A-delta,x);','''U j=U(W(x)*unit/(W(x)*unit-B))+1;
  W bound=(B-A+delta)*j*j;
  W z=y-(bound*F/unit+2);''')
 # Use a substantially larger near segment to avoid re-initializing all sieve primes.
 s=s.replace('262144','4194304').replace('262143','4194303').replace('1048576','4194304').replace('1048575','4194303')
 dest='speed'+mode+'17'
 Path(dest+'.cpp').write_text(s);build(dest)
