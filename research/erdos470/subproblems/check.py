"""Build and audit the local Erdős 470 subproblem proofs with pinned Mathlib."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
PIN = "0df444a360eaa60ab8c11dca51a86af692955474"
MATHLIB = Path(os.environ.get(
    "ERDOS470_MATHLIB", Path.home() / ".cache" / "lefttosolve470" / f"mathlib4-{PIN}"
))
LAKE = Path(os.environ.get("ERDOS470_LAKE", Path.home() / ".elan" / "bin" / "lake"))
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
TARGETS = {
    "primitive": ("PrimitiveDivisor", ["primitiveWeirdDivisor", "atLeastSixOfPrimitive",
                                      "noOddWeirdBelowOfPrimitive"]),
    "coprime": ("CoprimeThree", ["deficient_of_odd_of_primeFactors_card_le_five_of_not_three_dvd",
                                 "abundancyIndex_le_of_odd_of_primeFactors_sdiff_card_le"]),
    "three-once": ("ThreeOnceReplay", ["primitiveAbundant_fifteen_not_nine"]),
    "pilot": ("BoundedPilot", ["replayBelow_closes", "noOddWeirdBelow10000"]),
    "bulk": ("BulkPilot", ["wideReplay_closes", "closeSweepOk_sound",
                           "broadLastPrimeSweep", "nineDivisible_throughThreeRoots"]),
    "nine": ("NineDivisor", ["noPrimitiveWeird_nine_of_roots"]),
    "floor": ("PrimeFloor", ["smallOddAbundant_has_three_or_five",
        "oddBelow10Pow21_primeFactors_card_le_sixteen",
        "coprimeThreeOddBelow10Pow21_primeFactors_card_le_fifteen",
        "oddCoprimeThreeAtMostFive_abundancyIndex_le",
        "coprimeThree_oddAbundant_primeFactors_card_ge_seven"]),
    "split": ("SupportSplit", ["fifteen_dvd_of_not_nine", "oddWeird_primeDivisorNcard_ge_five"]),
    "fang": ("FangPruning", ["bounded_append_prune"]),
    "fang-seven": ("FangFiveSevenResult", ["fangFiveSevenRoot_closed",
        "noOddWeird10Pow21_coprimeThree_throughSeven"]),
    "fang-high": ("FangHighSupport", ["fangThreeFifteenRoot_closed", "fangThreeSixteenRoot_closed",
        "fangFiveFifteenRoot_closed"]),
    "fang-five-sectors": ("FangFiveHigher", ["fangFiveHigherLateHead_closed",
        "fangFiveHigherLargeExponent_closed", "fangFiveElevenLateHead_closed",
        "fangFiveFixedFiveLateHead_closed", "fangFiveEightFixedFive_closed",
        "fangFiveRoot_closed_of_fixed_and_seven",
        "fangFiveEightRoot_closed_of_seven_after_fiveRaised",
        "fangFiveElevenRoot_closed_of_seven"]),
    "bounded-stream": ("BoundedStreamPilot", ["boundedStream_closes",
        "noOddWeirdBelow10000_by_boundedStream"]),
    "fang-certificates": ("FangBoundedCertificate", ["prefixPaletteOk_closes",
        "sizeFixedSlot_closes", "checkBoundedBlock_closes", "checkBoundedBlockWith_closes",
        "freezeSizeSlots_closes", "exponentCapOk_closes", "cover_fresh_tail_of_twoCaseBudget",
        "prefixSweepOk_closes"]),
    "fang-parity": ("FangParityCertificate", ["checkParityBoundedBlock_closes"]),
    "odd-palette": ("OddExponentPalette", ["oddSlotModulus_dvd_append", "oddPrefixPaletteOk_excludes"]),
    "unbounded-ranked": ("UnboundedRankedCertificate", ["unboundedRankedStream_closes",
        "checkUnboundedRankedBlock_closes"]),
    "stream": ("StreamReplay", ["streamReplay_closes", "checkPackedBlock"]),
    "lifted-sweep": ("LiftedSweep", ["cover_raise_coprime_prime_power_add",
        "layeredGapBound_sound", "liftCoverOk_sound", "liftedSweepStep_closes"]),
    "palette": ("PaletteReplay", ["cover_fresh_tail", "paletteOk_closes", "checkPackedCuts"]),
    "fang-roots": ("FangIntegration", ["fangRoots_cover",
        "noOddWeird10Pow21_of_support_and_fangRoots"]),
    "literal": ("LiteralReplay", ["literalReplay_closes"]),
    "rough-nine": ("NineRough", ["noPrimitiveWeird_nine_coprime35"]),
}


def build(module, out, built, run):
    if module in built:
        return
    source = ROOT / f"{module}.lean"
    for dependency in re.findall(r"^import (\w+)$", source.read_text(), re.M):
        if (ROOT / f"{dependency}.lean").is_file():
            build(dependency, out, built, run)
    run(["--root", str(ROOT), "-o", str(out / f"{module}.olean"), str(source)])
    built.add(module)


def check(selected):
    with tempfile.TemporaryDirectory(prefix="erdos470-proof-") as temp:
        out = Path(temp)
        env = os.environ.copy()
        env["LEAN_PATH"] = str(out)

        def run(args, **options):
            return subprocess.run([str(LAKE), "env", "lean", *args], check=True,
                                  cwd=MATHLIB, env=env, text=True, **options)

        built = set()
        for target in selected:
            module, names = TARGETS[target]
            build(module, out, built, run)
            namespace = "OddWeird" if module == "CoprimeThree" else "OddWeirdSubproblems"
            audit = f"import {module}\n\n"
            audit += "\n".join(f"#print axioms {namespace}.{name}" for name in names)
            output = run(["--stdin"], input=audit, stdout=subprocess.PIPE).stdout
            print(output, end="", flush=True)
            for name in names:
                expected = f"'{namespace}.{name}'"
                if f"{expected} does not depend on any axioms" in output:
                    continue
                match = re.search(re.escape(expected) + r" depends on axioms: \[(.*?)\]", output, re.S)
                if not match or set(map(str.strip, match[1].split(","))) - ALLOWED:
                    raise SystemExit(f"axiom audit did not pass for {namespace}.{name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("targets", nargs="*", choices=TARGETS)
    args = parser.parse_args()
    check(args.targets or TARGETS)
