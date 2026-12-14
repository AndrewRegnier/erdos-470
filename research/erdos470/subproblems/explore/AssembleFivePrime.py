"""Assemble a candidate for the exact Left to Solve six-prime lower bound.

The caller supplies an independent Lean declaration nineFiveRootClosed which
proves the last root and whose dependencies are listed in the given file.
"""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CORE = (
    "PrimitiveDivisor", "SearchBounds", "SearchRules", "SearchReplay",
    "PrimeCoordinates", "PrimeFloor", "CoprimeThree", "ThreeOnceCertificate",
    "ThreeOnceReplay", "NineDivisor", "NineThroughFourCertificate", "SupportSplit",
    "BoundedSearch", "SquarefreeRange", "RangeSearch", "IntervalReplay",
    "WitnessSearch", "IntervalSearch", "SweepReplay", "WideReplay",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--literal", action="store_true")
    args = parser.parse_args()
    names = (*CORE, "LiteralReplay") if args.literal else CORE
    parts = [(ROOT / f"{name}.lean").read_text() for name in names]
    parts += [args.certificate.read_text(), (ROOT / "explore/FinalIntegration.lean").read_text()]
    imports = sorted({line for part in parts for line in part.splitlines()
                      if line.startswith("import Mathlib.")})
    with args.output.open("w") as file:
        file.write("import FormalConjectures.ErdosProblems.«470»\n")
        file.write("\n".join(imports) + "\n\n")
        file.write("/-! The distinct prime divisor lower bound for odd weird numbers. -/\n\n")
        for part in parts:
            file.write("\n".join(line for line in part.splitlines()
                                 if not line.startswith("import ")).strip() + "\n\n")


if __name__ == "__main__":
    main()
