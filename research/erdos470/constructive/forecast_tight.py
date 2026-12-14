from pathlib import Path
exec(Path('forecast.py').read_text().split("for name in ['bigmain618'")[0])
for name in ['bigmain618','bigcheck618']:
 t=Path('forecast'+name+'.cpp').read_text().replace('if(y<(1UL<<47) || y<(1UL<<47)){','if(y<(1UL<<47)){').replace('if(z>=0&&z<0x1p62){','''if(z>=0x1p47){
   W y=B*(X-1)/den;
   W down=Q-A+unit/q+1;
   if(y<=q||(y<((~W(0)-slack*unit)/down)&&y*down+slack*unit<A*(X-1)))return;
   }else if(z>=0&&z<0x1p62){''')
 dest='tight'+name
 Path(dest+'.cpp').write_text(t)
 build(dest)
 with open('sector/'+dest+'.sample','x') as out:
  # Optimistic limiting cost, hypothetically reducing each earlier envelope to one dyadic bin.
  args=[(l,h,a,b,a+(b==2**32-1),(b+1)%2**32,e) for l,h,a,b,c,d,e in rows]
  subprocess.run(['/tmp/r7build/'+dest,'32768'],input=''.join(' '.join(map(str,r))+'\n' for r in args).encode(),stdout=out,check=True)
