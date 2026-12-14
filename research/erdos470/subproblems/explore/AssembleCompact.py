"""Build a single-file compact candidate for the official at-least-six target."""

from argparse import ArgumentParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = (
    "PrimitiveDivisor", "CoprimeThree", "SearchBounds", "PrimeCoordinates", "SearchRules",
    "SearchReplay", "SquarefreeRange", "RangeSearch", "IntervalReplay", "WitnessSearch",
    "IntervalSearch", "SweepReplay", "WideReplay", "BulkPilot", "NineDivisor", "ReplayArithmetic",
    "LiteralReplay", "CompactCodec", "SparseDivisors", "HintedSweep", "ReplayGrowth", "StreamReplay",
    "PointBitCertificate", "GuidedPoint", "IntervalLift", "LayeredGap", "LiftedInterval", "LiftedSweep",
)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("certificates", type=Path, nargs=4)
    args = parser.parse_args()
    sources = [(ROOT / f"{name}.lean").read_text() for name in SOURCES]
    sources.extend(path.read_text() for path in args.certificates)
    sources.append((ROOT / "explore/CompactTargetRoot.lean").read_text())
    imports = sorted({line for source in sources for line in source.splitlines()
                      if line.startswith("import Mathlib.")})
    with args.output.open("w") as f:
        print("import FormalConjectures.ErdosProblems.«470»", *imports, sep="\n", file=f)
        print("\n/-! Check the number of distinct prime divisors of odd weird numbers. -/\n", file=f)
        for source in sources:
            print("\n".join(line for line in source.splitlines() if not line.startswith("import ")).strip(),
                  end="\n\n", file=f)
