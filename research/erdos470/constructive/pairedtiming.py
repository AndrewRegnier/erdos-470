from pathlib import Path
exec(Path('forecast.py').read_text().split("for name in ['bigmain618'")[0])
t=Path('forecastbigmain618.cpp').read_text().replace('if(y<(1UL<<47) || y<(1UL<<47)){','if(y<(1UL<<47) || ((den+2*unit)>>(64+__builtin_clzl(y+1)))==0){').replace('slack=sl;', 'slack=sl;assert(be-al<unit);')
dest='pairedtiming'
Path(dest+'.cpp').write_text(t)
build(dest)
with open('sector/pairedtiming.sample','x') as out:
 for args in [rows,[(l,h,a,b,a+(b==2**32-1),(b+1)%2**32,e) for l,h,a,b,c,d,e in rows]]:
  subprocess.run(['/tmp/r7build/'+dest,'32768'],input=''.join(' '.join(map(str,r))+'\n' for r in args).encode(),stdout=out,check=True)
