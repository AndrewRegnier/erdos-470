"""Assemble the standalone at-least-six proof from replay certificates."""

from argparse import ArgumentParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Select the declarations used by the submission. Keep the other checker
# variants in their Lean modules for local experiments and checkpoint replay.
SOURCES = (
    "PrimitiveDivisor", "CoprimeThree", "SearchBounds", "PrimeCoordinates", "SearchRules",
    "SearchReplay", "SquarefreeRange", "RangeSearch", "IntervalReplay", "WitnessSearch",
    "SweepReplay", "WideReplay", "NineDivisor", "ReplayArithmetic", "LiteralReplay",
    "CompactCodec", "SparseDivisors", "HintedSweep", "ReplayGrowth", "StreamReplay",
    "HuffmanReplay", "RatioReplay", "NineThroughFourCertificate",
)
OMIT = {
    "SearchReplay": (("def replayWithCuts", "end OddWeirdSubproblems"),),
    "SquarefreeRange": (("/-- Complementing within", "/-- A proper-divisor interval"),),
    "RangeSearch": (("theorem headRange_empty_of_composites", "theorem headRange_squarefree"),
                    ("theorem headRange_nondeficient_prefix", "theorem decrement_append_left")),
    "IntervalReplay": (("theorem cover_of_verified_divisor_interval", "theorem cover_mono"),
                       ("theorem cover_of_validated_bits", "theorem cover_of_validated_growth"),
                       ("theorem sum_toFinset_of_nodup", "end OddWeirdSubproblems")),
    "WitnessSearch": (("def growPrefix", "def highestPresent"),
                      ("def peelGrowth", "end OddWeirdSubproblems")),
    "SweepReplay": (("def minimumAutoOk", "def bestDeletionBound"),
                    ("def sweepStep", "end OddWeirdSubproblems")),
    "WideReplay": (("theorem sweep_threshold_closes", "def chooseWideSlot"),
                   ("def wideReplay", "end OddWeirdSubproblems")),
    "NineDivisor": (("theorem noPrimitiveWeird_nine_of_roots", "theorem atLeastSix_of_threeRoots"),),
    "LiteralReplay": (("def literalSweepOk", "end OddWeirdSubproblems"),),
    "CompactCodec": (("def decodeInterval", "end OddWeirdSubproblems"),),
    "SparseDivisors": (("def sparseHintedWitnessOk", "end OddWeirdSubproblems"),),
    "HintedSweep": (("/-- Recover a short interval proof", "def packedIndexWitness"),),
    "StreamReplay": (("theorem checkUnpackedBlock", "def checkPacked"),),
    "NineThroughFourCertificate": (("private theorem nineSmallBlock4", "end OddWeirdSubproblems"),),
}


def selected_module(name, lifted):
    source = (ROOT / f"{name}.lean").read_text()
    for first, following in OMIT.get(name, ()):
        if lifted and first in ("/-- Complementing within", "theorem sum_toFinset_of_nodup"):
            continue
        begin = source.index(first)
        end = source.index(following, begin)
        source = source[:begin] + source[end:]
    return source


def assemble(output, certificates, lifted, palette):
    modules = SOURCES
    if lifted:
        modules = tuple(name for name in SOURCES if name not in ("HuffmanReplay", "RatioReplay"))
        modules += ("PointBitCertificate", "GuidedPoint", "IntervalLift", "LayeredGap",
                    "LiftedInterval", "LiftedSweep", "LiftedPoint")
    if palette:
        modules += ("DivisorGap", "CentralDensity", "ExistingPrimeLift", "ExistingExponentGrowth",
                    "FreshPrimeBudget", "FreshIntervalLift", "PaletteModulus", "BoxPalette", "PaletteReplay")
    sources = [selected_module(name, lifted) for name in modules]
    sources.extend(path.read_text() for path in certificates)
    wrapper = (ROOT / "explore/CompactTargetRoot.lean").read_text()
    wrapper = wrapper.replace("    by_cases hs : r ≤ 2\n    · exact nineDivisible_throughThreeRoots r hs\n"
                              "    · interval_cases r\n      · exact nineFourRootClosed\n"
                              "      · exact nineFiveRootClosed",
                              "    interval_cases r\n    · exact nineSmallComputed0\n"
                              "    · exact nineSmallComputed1\n    · exact nineSmallComputed2\n"
                              "    · exact nineFourRootClosed\n    · exact nineFiveRootClosed")
    if "nineDivisible_throughThreeRoots" in wrapper:
        raise ValueError("the final wrapper still refers to the standalone pilot")
    sources.append(wrapper)
    imports = sorted({line for source in sources for line in source.splitlines()
                      if line.startswith("import Mathlib.")})
    with output.open("w") as file:
        print("import FormalConjectures.ErdosProblems.«470»", *imports, sep="\n", file=file)
        for source in sources:
            text = "\n".join(line for line in source.splitlines() if not line.startswith("import "))
            print(text.strip(), end="\n\n", file=file)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("certificates", type=Path, nargs="+")
    parser.add_argument("--lifted", action="store_true")
    parser.add_argument("--palette", action="store_true")
    args = parser.parse_args()
    lifted = args.lifted or args.palette
    if len(args.certificates) != (4 if lifted else 6):
        parser.error("provide the four root certificates and, for ratio mode, the two codec tables")
    assemble(args.output, args.certificates, lifted, args.palette)
