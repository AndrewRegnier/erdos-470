"""Replay the exact polynomial certificates for the four-tail finiteness chain."""
import argparse
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
ALGEBRA = (
    ('balanced_four.py',),
    ('exceptional_conic.py',),
    ('bounded_unit_cores.py', '2516063023'),
    ('affine_gap_slopes.py',),
    ('affine_pade_cubics.py',),
    ('affine_pade_low.py',),
    ('affine_four_two_curve.py',),
    ('affine_power_curve.py',),
    ('affine_middle_curve.py',),
)
ADDITIONAL = (
    ('affine_gap_resonance.py',),
    ('affine_squarefree_effective.py', '--all-offsets'),
    ('affine_power_two_effective.py',),
    ('balanced_four_small.py',),
    ('close_four_small.py',),
    ('close_four_small.py', '--wider'),
    ('far_four_seed.py',),
    ('far_four_small.py',),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extended', action='store_true',
                        help='also repeat the small-core traversals and the separate exact exclusions')
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit('Run this checker with Python assertions enabled.')
    for row in ALGEBRA + (ADDITIONAL if args.extended else ()):
        print('Running', *row, flush=True)
        subprocess.run([sys.executable, *row], cwd=ROOT, check=True)
    print('All selected certificates passed. See four_tail_finiteness.md for their hypotheses and the ordinary proof.')


if __name__ == '__main__':
    main()
