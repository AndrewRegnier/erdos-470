from maprows import *
for name in ('main618','check618'):
 audit=name=='check618'
 src=Path('med'+name+'.cpp').read_text()
 src='#include <sys/mman.h>\n#include <fcntl.h>\n#include <unistd.h>\n'+src
 if audit:
  src=src[:src.index(' Z p=q,x=1')]+'''
 Z p=q,w=p*p,t=2*V-g;
 if(possible(m*p,s*(p+1),t*(p+1),V*p,p)
  ||possible(m*w,s*(w+p+1),t*(w+p+1),V*w,p)
  ||possible(m*w*p,s*(w*p+w+p+1),t*p,V*(p-1),p)){
   kept++;visit(q);
 }
}
'''+src[src.index('void read()'):]
 start=src.index('  assert(d>0&&g>0&&l<=h);')
 src=src[:start]+'''  assert(d>0&&g>0&&l<=h);
 }
const L* bits;
void sieve(){
 int fd=open("/tmp/r7build/sieve36",O_RDONLY);assert(fd>=0);
 assert(lseek(fd,0,SEEK_END)==(1UL<<32));
 bits=static_cast<const L*>(mmap(nullptr,1UL<<32,PROT_READ,MAP_SHARED,fd,0));
 assert(bits!=MAP_FAILED);close(fd);
}
W pack(Z x){
 assert(x>=0&&x<(Z(1)<<128));
 return (W(Z(x>>64).get_ui())<<64)|x.get_ui();
}
'''+src[src.index('void scan()'):]
 src=src.replace('unit=1UL<<32','unit=1UL<<27').replace('h<(1UL<<31)&&l>1000000','h<(1UL<<36)&&l>(1UL<<30)').replace('L tol=c.get_ui();','''L tol=c.get_ui();
 constexpr L fine=1UL<<44;
 W a=pack(2*m*fine/d),b=pack(2*V*fine/g+1);''')
 src=src.replace('(unit>>(63-__builtin_clzl(q)))','1UL')
 src=src[:src.index('  confirm(q);')]+'''
  if(W(q)*fine>b){
   for(L i=0;i<2;i++){
    W y=(b*(q-i))/(W(q+1-i)*fine-b);
    if(y<=q)continue;
    W lower=W(q)*fine-a+(i?fine/q+1:fine);
    if(y>(~W(0)-tol*fine)/lower||y*lower+tol*fine>=a*(q-i)){confirm(q);return;}
   }
  }else confirm(q);
 };
 for(L i=l>>7;i<=h>>7;i++){
  L v=bits[i];
  while(v){
   L q=i*128+2*__builtin_ctzl(v)+1;
   if(q>=l&&q<=h)probe(q);
   v&=v-1;
  }
 }
}
'''+src[src.index('void execute()'):]
 dest='wide'+name
 Path(dest+'.cpp').write_text(src)
 build(dest)
