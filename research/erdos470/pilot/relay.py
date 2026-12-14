"""Exact constants for relay.md, including the previous integer certificates."""
import json
from fractions import Fraction
from math import prod
from pathlib import Path
from tempfile import NamedTemporaryFile
import second
from rank import FACTORS, require

prior = second.check()
m = prod(p**a for p,a in FACTORS)
h = 2*(int(prior['minimum_new_primes'])-4)
M = 5*m
R = M-h
require(R > 2*h*h and h > 4, 'reciprocal margin')
t_min = Fraction(2*M**4,h)
require(Fraction(4,5)*t_min > 4*M, 'width loss smaller than four fifths of t')
require(t_min > 2*M and 2*R > h, 'tail and single layer')
require((h-Fraction(1,5)-3)*t_min > 4*M, 'room for proper M digits')
ratio = 2*(M-1)*M**4//(h*h)
print('ratio lower bound:',ratio)
report = dict(title='A further gap from partial divisor sums',status='conditional argument',
              summary=f'Under the support cap, a group with two or more distinct primes forces a later prime-factor ratio above 10^{len(str(ratio))-1}.',
              next='Treat a group consisting of one higher prime power, or recover coverage beyond the new gap.',
              counts=dict(ratio_floor=str(ratio),minimum_group_primes=2))
path = Path(__file__).with_suffix('.json')
with NamedTemporaryFile('w',dir=path.parent,delete=False) as out:
    json.dump(report,out,indent=2)
Path(out.name).replace(path)
