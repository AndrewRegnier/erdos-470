// Evaluate the upper rational function with 52 fractional bits by integer-part extraction.
// fineTop=floor(beta*T)+1, fineDiff=fineTop-floor(alpha*T). No floating point.
constexpr L T=1UL<<52;
W fineTop,fineDiff;
L allow,nearcount=0,exactprime=0,exactsent=0,stride=1,segment=1,seed=0;
double nearsecs=0;
void prepare(){
 fineTop=pack(2*V*T/g+1);
 fineDiff=fineTop-pack(2*m*T/d);
 assert(fineDiff<T && (fineTop>>52)<(1UL<<46));
 Z e=3+2*h/d;assert(e<100000);allow=e.get_ui();
}
inline bool admissible(L X){
 L q=(X-1)|1UL;
 return q>=l&&q<=h&&(q%3!=0)&&(q%5!=0)&&(q%7!=0)&&(q%11!=0)&&(q%13!=0)&&(q%17!=0)
  &&((X&1)||(q%3==1&&q%5!=4&&q%17!=16));
}
inline void precise(L X){
 L q=(X-1)|1UL;
 L I=L(fineTop>>52),F=L(fineTop)&(T-1);
 if(X>I+(1UL<<21)){
  L v=X-I;
  W j=W(I)*(X-1);
  W z=j/v;
  W r=(j%v)*T+W(F)*(X-1+z);
  W den=W(v)*T-F;
  W y=z+r/den;
  if(y<=q)return;
  // upper remainder must be within radius, q-power and last-power uncertainty
  W err=fineDiff*(X-1+y)+W(allow)*T;
  if(X&1)err+=y*(T/q+1);
  if(r%den>err)return;
 }
 ++exactsent;
 if(!mpz_probab_prime_p(Z(q).get_mpz_t(),10))return;
 ++exactprime;
 confirm(q);
}
