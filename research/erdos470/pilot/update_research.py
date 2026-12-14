"""Refresh consolidated research notes after verified search rows."""
from pathlib import Path
from subprocess import check_output
import sys
assert __debug__
lines=check_output([sys.executable,'-B','sevennewaudit.py'],text=True).splitlines()
pairs=len(lines)-1
assert pairs<=6 and 'pairs remaining' in lines[-1]
targets=set()
import ast
for l in lines[:-1]:
    p,r,t=l.split(maxsplit=2);targets.update(ast.literal_eval(t))
assert targets<={2,6,18}
alltargets=sorted(targets|{2,7,11,22})
excesses=', '.join(map(str,alltargets))
p=Path("rankseven.md")
s=p.read_text()
s=s[:s.index('∈ {')]+ '∈ {'+excesses+'}.'+s[s.index('\n\nThis statement'):]
s=s.split('## Refined small excesses')[0].rstrip()+'\n\n'
s+='''## Refined small excesses

The original eight-value list followed from the two sectors above. The [subsequent exact searches](sevennew.md) eliminate 14 and 26 and further restrict the remaining pairs. These refinements apply after primitivity has been deduced using the original list. The opening statement includes the refinements.

With 7 present the remaining third prime, fourth prime and possible excesses are

'''+'\n'.join('    '+l for l in lines[:-1])+'''

Use sevennewaudit.py to reconcile the supplied search logs. A row remaining here is an open necessary condition.

## Nearly balanced powers

The [small quotient result](quotient.md) also applies to these squares. For each exact power Q=p^a with p≤10⁷ or a≤40, the complementary factor m satisfies 2m>103Q. The extension beyond p=10⁷ uses the ranked prime bounds. The general result for p≤10⁷ does not use this seven-prime argument.
'''
p.write_text(s)
p=Path('report470.py');s=p.read_text()
s=s[:s.index("publish('rankseven'")]+f"""publish('rankseven','Seven prime factors · {len(alltargets)} possible excesses','conditional computational result',
    'Under the earlier exclusions, any odd weird number with at most seven distinct prime factors is primitive and has excess in {{{excesses}}}.',
    'Eliminate the remaining exact equations with unbounded exponents.',excess_values={len(alltargets)},extra_deficiency_boxes=565696)
"""+s[s.index("publish('fiveodd'"):]
s=s[:s.index("publish('sevennew'")]+f"""publish('sevennew','Second prime 7 · support pairs','partial exclusion',
    'Under the stated prime bounds, {pairs} of 49 pairs remain. Excesses 14 and 26 are excluded.',
    'Test the remaining exact equations.',initial_pairs=49,remaining_pairs={pairs},remaining_targets={lines[-1].split()[-1]})
"""+s[s.index("publish('openroute'"):]
p.write_text(s)
