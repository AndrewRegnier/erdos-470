"""Generate simple Lean certificates for 9-divisible support through four."""

from argparse import ArgumentParser

from CertificateSearch import leaf_subset
from GenerateThreeOnce import write
from LiddyRiedl import Factor, State


def prove_excess(factors, excess):
    coords = tuple((f.prime, f.power, f.sigma, f.open) for f in factors)
    witness, _ = leaf_subset(coords, excess)
    assert witness is not None
    return sorted(witness)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output")
    args = parser.parse_args()
    roots = [State(5, r, (Factor(3, 9, 13, True),)) for r in range(4)]
    with open(args.output, "w") as output:
        write(output, 150, roots=roots, label_prefix="nineSmall", prove_excess=prove_excess)
