"""Search the new supports for the fourth-largest prime bound at 17."""
from argparse import ArgumentParser
from itertools import combinations
from math import prod
from pathlib import Path
from fourth_largest13 import run

def supports():
    small=(3,5,7,11,13,17)
    result=[]
    for k in range(4,len(small)+1):
        for ps in combinations(small,k):
            if 17 not in ps or prod(q+1 for q in ps)>=2*prod(ps):
                continue
            total=ps+(23,47,53)
            if prod(total)>2*prod(q-1 for q in total):
                result.append(ps)
    return result

if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('directory',type=Path)
    cli.add_argument('--max-nodes',type=int)
    cli.add_argument('--index',type=int)
    args=cli.parse_args()
    args.directory.mkdir(parents=True,exist_ok=True)
    for idx,ps in enumerate(supports()):
        if args.index is not None and idx!=args.index:continue
        run(ps,args.directory/f'support-{idx}.json',args.max_nodes,use_stride=False,pair_digits=True)
