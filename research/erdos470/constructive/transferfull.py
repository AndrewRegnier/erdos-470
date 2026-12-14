from pathlib import Path
proof=Path('phase2/edge.log').read_text().splitlines()
assert proof==['checking 1399072933','finished edge 143 0 0 '+proof[1].split()[-1],'checking 4294901753','finished edge 51 0 0 '+proof[3].split()[-1]]
src=Path('transfer.py').read_text().replace('good=False;break','''assert E==2 and q in (1399072933,4294901753)
     assert line in Path('phase2/exceptions-2').read_text().splitlines()
     continue''').replace("f'phase2/exceptions-{E}'","f'phase2/after-{E}'")
exec(src)
