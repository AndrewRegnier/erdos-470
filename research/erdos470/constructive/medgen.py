from maprows import *
for name in ['main618','check618']:
 audit=name=='check618'
 src=Path('big'+name+'.cpp').read_text()
 src=src[:src.index('void confirm')]+r'''
// Refine the repeated class into two and at least three near the pole.
void confirm(L q){
 ++candidates;
 Z p=q,x=1,H=1,top=2*V-g;
 for(int e=1;e<=3;e++){
  x*=p;H+=x;
  Z S=s*H,D=2*m*x-S;
  if(D<=0)break;
  Z a=top*(e==3?p:H),b=2*V*(e==3?Z(p-1):x)-a;
  if(b>0){
   Z r=(a-1)/b;
   if(r<=p||D*r+18<S){
    ++r;
    if(r<=p||D*r<=S||S+r*(S-D*r)>18)continue;
   }
  }
  kept++;visit(q);return;
 }
}
''' + src[src.index('void read()'):src.index('void execute()')]
 src+=r'''
constexpr L limit=1UL<<31;
vector<L> bits;
void sieve(){
 bits.assign(limit/128,~0UL);
 for(L p=3;p*p<limit;p+=2){
  if(!(bits[p>>7]&(1UL<<((p>>1)&63))))continue;
  for(L i=p*p;i<limit;i+=2*p)bits[i>>7]&=~(1UL<<((i>>1)&63));
 }
}
''' if not audit else r'''
vector<unsigned> table;
void sieve(){
 vector<bool> mark(50000);
 for(L i=3;i<50000;i+=2)if(!mark[i]){
  primes.push_back(i);for(L j=i*i;j<50000;j+=2*i)mark[j]=true;
 }
 table.reserve(106000000);
 for(L start=3;start<(1UL<<31);start+=524288){
  vector<unsigned char> b(262144);
  for(L p:primes){
   if(p*p>=start+524288)break;
   for(L j=max(p*p,((start+p-1)/p|1UL)*p);j<start+524288;j+=2*p)b[(j-start)/2]=1;
  }
  for(L i=0;i<b.size();i++)if(!b[i])table.push_back(start+2*i);
 }
}
'''
 src+=r'''
void scan(){
 constexpr L unit=1UL<<32;
 assert(h<(1UL<<31)&&l>1000000);
 L A=Z(2*m*unit/d).get_ui(),B=Z(2*V*unit/g+1).get_ui();
 Z c=2+18*h/d;
 assert(A<=B&&B<(1UL<<63)&&c<100000);
 L tol=c.get_ui();
 auto probe=[&](L q){
  L Q=q*unit;
  if(Q>B){
   auto fit=[&](L i){
    L den=Q-B+(i?0:unit);
    double y=double(B)*double(q-i)/double(den);
    if(y>=0x1p62)return true;
    L r=L(y);
    if(W(r+1)*den<=W(B)*(q-i))return true;
    if(r<=q)return false;
    L lower=Q-A+(i?CORRECTION:unit);
    return W(r)*lower+tol*unit>=W(A)*(q-i);
   };
   if(!fit(1)&&!fit(0))return;
  }
  confirm(q);
 };
'''.replace('CORRECTION','unit/q+1' if audit else '(unit>>(63-__builtin_clzl(q)))')
 src+=r'''
 for(auto it=lower_bound(table.begin(),table.end(),l);it!=table.end()&&*it<=h;++it)probe(*it);
''' if audit else r'''
 for(L i=l>>7;i<=h>>7;i++){
  L v=bits[i];
  while(v){
   L q=i*128+2*__builtin_ctzl(v)+1;
   if(q>=l&&q<=h)probe(q);
   v&=v-1;
  }
 }
'''
 src+='}\nvoid execute(){E=18;parts=1;part=0;sieve();\n'+('smallprimes.push_back(2);' if audit else '')+'''
 while(cin>>l>>h){read();scan();rows++;width+=h-l+1;
 if(rows%10000==0)cout<<"progress "<<rows<<" "<<width<<" "<<candidates<<" "<<kept<<" "<<nodes<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 assert(cin.eof());
 cout<<"done "<<rows<<" "<<width<<" "<<candidates<<" "<<kept<<" "<<nodes<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);layer::execute();}
'''
 dest='med'+name
 Path(dest+'.cpp').write_text(src)
 build(dest)
