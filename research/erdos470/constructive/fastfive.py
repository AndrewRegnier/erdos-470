from maprows import build,Path
s=Path('fivebatch.cpp').read_text().replace('void stats(', '#include "fastpair.hpp"\nbool absent;\nvoid stats(').replace('<<" cpu "', '<<" span "<<span<<" kept "<<kept<<" cpu "')
s=s.replace('if(E%gcd(2*n,F)!=0)', 'if((absent&&F%11==0)||E%gcd(2*n,F)!=0)').replace('assert(r==0&&E==2);','assert(r==0&&(E==2||E==22)&&p>=11);absent=E==22&&p!=11;')
s=s.replace('cost>h*h*(k==2?16:1)','cost>h*h*(k==2?Z(h):Z(1))').replace('for(Z q=next(l-1);q<=h;q=next(q)){','''vector<L> list;
   bool fast=k==2&&h-l>60;
   if(fast)list=screen(n,d,V,gap,l,h);
   L i=0;
   for(Z q=fast?Z(0):next(l-1);fast?i<list.size():q<=h;q=fast?Z(0):next(q)){
    if(fast)q=list[i++];''')
Path('fastfive.cpp').write_text(s)
build('fastfive')
