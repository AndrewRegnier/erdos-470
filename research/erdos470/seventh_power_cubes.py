"""Exclude prime cubes among prime-length repunits at odd prime bases through 800."""

import argparse
from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from math import gcd
from subprocess import run

from repunit_pair_thue import candidate_powers, exact_exponent, prime


MODULI = sorted(
    {n for n in range(2, 1000) if prime(n)}
    | {p**e for p in (2, 3, 5, 7, 11, 13, 17, 19) for e in range(2, 6) if p**e <= 10_000}
)


@lru_cache(None)
def unit_cubes(modulus):
    return {pow(x, 3, modulus) for x in range(1, modulus) if gcd(x, modulus) == 1}


def modular_obstruction(p, residue):
    for modulus in MODULI:
        powers = set(candidate_powers(p, modulus, 1, residue))
        if not any(((p - 1)*cube + 1) % modulus in powers for cube in unit_cubes(modulus)):
            return modulus
    return None


def check_thue(gp, p, residue):
    i = residue % 3
    coefficient, constant = p**i, p - 1
    command = (
        f'iferr(solutions = thue(thueinit({coefficient}*x^3-{constant}, 1), 1), '
        'exception, print(exception); quit(1));\n'
        'print(solutions); quit(0);\n'
    )
    process = run(
        [gp, "-s", "128M", "-fq"], input=command, capture_output=True, text=True, timeout=180
    )
    if process.returncode or process.stderr.strip():
        raise ArithmeticError((p, residue, process.stdout, process.stderr))
    solutions = literal_eval(process.stdout)
    if not isinstance(solutions, list) or any(
        not isinstance(point, list) or len(point) != 2
        or any(type(coordinate) is not int for coordinate in point)
        or coefficient*point[0]**3 - constant*point[1]**3 != 1
        for point in solutions
    ):
        raise ArithmeticError((p, residue, "invalid GP output", solutions))
    for x, q in solutions:
        if q <= 10_000:
            continue
        exponent = exact_exponent(p, x)
        if exponent is not None:
            length = 3*exponent + i
            if length >= 5 and length % 6 == residue and prime(length) and prime(q):
                raise ArithmeticError(("prime cube repunit", p, length, q))
    return len(solutions)


def verify(through, gp, jobs):
    bases = [p for p in range(3, through + 1, 2) if prime(p)]
    assert all(p*p + p + 1 < 10_001**3 for p in bases)
    remaining, moduli = [], Counter()
    for p in bases:
        for residue in (1, 5):
            modulus = modular_obstruction(p, residue)
            if modulus is None:
                remaining.append((p, residue))
            else:
                moduli[modulus] += 1
    print(f"Length-three size checks: {len(bases)}", flush=True)
    print(f"Modular exclusions: {sum(moduli.values())}, by modulus {dict(sorted(moduli.items()))}",
          flush=True)
    print(f"Remaining cases: {dict(sorted(Counter(r for _, r in remaining).items()))}", flush=True)
    assert all(residue == 1 for _, residue in remaining)

    if gp is None:
        print("Residue one closes by the cube case of Theorem NL(iv).", flush=True)
        return
    with ThreadPoolExecutor(max_workers=jobs) as workers:
        results = workers.map(lambda case: check_thue(gp, *case), remaining)
        solutions = sum(results)
    print(f"Certified cubic solves: {len(remaining)}, integer points: {solutions}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=800)
    parser.add_argument("--gp", help="also replay the remaining cubics with this PARI/GP executable")
    parser.add_argument("--jobs", type=int, default=6)
    args = parser.parse_args()
    if not 3 <= args.through <= 800:
        parser.error("--through must be between 3 and 800")
    verify(args.through, args.gp, args.jobs)
