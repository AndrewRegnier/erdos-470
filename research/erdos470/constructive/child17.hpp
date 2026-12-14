struct Child{
 L first,last;
 W top,diff;
};
vector<Child> children;
bool child_possible(L X,const Child& c){
 L q=(X-1)|1UL;
 if(q<c.first||q>c.last)return false;
 L I=L(c.top>>52),F=L(c.top)&(T-1);
 if(X<=I+(1UL<<21))return true;
 L v=X-I;
 W j=W(I)*(X-1),z=j/v;
 W rem=(j%v)*T+W(F)*(X-1+z);
 W den=W(v)*T-F;
#ifdef REPLAY17
 W y=z+rem/den;
 if(y<=q)return false;
 W err=c.diff*(X-1+y)+W(allow)*T;
 if(X&1)err+=y*(T/q+1);
 return rem%den<=err;
#else
 // Fix exponent two separately. For exponent >=3 the correction is below one grid unit.
 auto possible_shift=[&](L lower,L upper){
  if(rem<z*lower)return true;
  W numer=rem-z*lower,D=den+lower;
  W y=z+numer/D;
  if(y<=q)return false;
  W err=c.diff*(X-1+y)+W(allow)*T+(upper-lower)*y;
  return numer%D<=err;
 };
 if(!(X&1))return possible_shift(0,0);
 if(q%3!=1){
  W sq=W(q)*q;
  L left=L((c.top-c.diff-T)/sq),right=L((c.top-T+sq-1)/sq);
  if(possible_shift(left,right))return true;
 }
 return possible_shift(0,1);
#endif
}
