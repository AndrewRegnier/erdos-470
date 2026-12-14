"""Assemble the bounded support-eleven and support-twelve small sectors."""

from argparse import ArgumentParser
from pathlib import Path
import re

from AssembleRankedTarget import scope_ranked_options
from PruneRankedTarget import reachable, split_commands, strip_comments, tidy


DIRECTORY = Path(__file__).resolve().parent
BASE = "Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1"
MARKER = "namespace OddWeirdSubproblems"


def body(source):
    source = source.read_text()
    return re.sub(r"^#.*\n", "", source[source.index(MARKER):], flags=re.M)


def checker_prefix(build):
    prefix = (build / "FangLastPrimeCheckerPrefix.lean").read_text()
    cap = body(DIRECTORY.parent / "FangExponentCap.lean")
    start = prefix.rindex(MARKER, 0, prefix.index("def exponentBudget"))
    stop = prefix.index("end OddWeirdSubproblems", prefix.index("theorem freezeSizeSlots_closes"))
    return prefix[:start] + cap.rstrip() + prefix[stop + len("end OddWeirdSubproblems"):]


def make_proof(prefix, build, group, sector, step, leaf, replay_kind=""):
    namespace = "R_" + step.replace(".", "_")
    first = re.sub(r"^import FormalConjectures[^\n]+", f"import OMAReductions.{namespace}",
                   prefix, count=1, flags=re.M)
    name = f"FangFive{group}{sector}"
    if replay_kind:
        modules = ("FangSharedExponentBudget", "FangSharedExponentReplay")
        if replay_kind == "All":
            modules += ("FangMultiplicativeMean", "FangPrimitiveTailMean", "FangTailMeanReplay")
            first += "\nopen scoped BigOperators\n"
        replay = f"{name}{replay_kind}Replay.lean"
        theorem = f"{'f' if replay_kind == 'Shared' else 'F'}{name[1:]}{replay_kind}_closed"
    else:
        modules = ("FangJointExponentCap", "FangJointExponentReplay")
        replay = f"{name}.lean"
        theorem = f"{name}_closed"
    sources = [first, *(body(DIRECTORY / f"{module}.lean") for module in modules),
               scope_ranked_options(body(build / replay))]
    if sector == "Raised":
        adapter = f"""  by_contra hnp
  exact noPrimitiveWeird10Pow21_coprimeThree_of_exponentRoot {theorem}
    hn ho h3 hc hp hlast (by simp) ⟨ha, hnp⟩
"""
    else:
        sources.append(body(DIRECTORY / "FangFiveSupportPrefix.lean"))
        adapter = f"""  have h5 : 5 ∣ n := (smallOddAbundant_has_three_or_five hn ho ha).resolve_left h3
  have hprime : (5 : ℕ).Prime := by decide
  have hfit : Slot.Fits ⟨5, 1, false⟩ (5, n.factorization 5) :=
    ⟨hprime, rfl, hprime.factorization_pos_of_dvd ho.pos.ne' h5, by simp⟩
  refine pseudoperfect_of_fangSupportPrefix
    (head := ⟨5, 1, false⟩) (ps := []) {theorem}
    hn ho ha hp hfit (by decide) hc (by decide) ?_
  apply fangSupportPrefix_of_divisibility ho (by decide) (by decide)
  intro p hm hlt
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hm
  rcases hm with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    norm_num at hlt <;> simp [h3, h5, hlast]
"""
    sources.append(f"""
open OddWeirdSubproblems

theorem OMA.solution : OMA.{namespace}.H{leaf} := by
  intro n hn ho ha hp h3 hc hlast
{adapter}
""")
    commands = split_commands(tidy(strip_comments("\n".join(sources))))
    retained = reachable(commands, ["OMA.solution"])
    return tidy("".join(text for index, (_, text) in enumerate(commands) if index in retained))


def stage(build, desk, support_nine=False):
    prefix = checker_prefix(build)
    cases = (("Eleven", "H3.R1.H3.R1", "Eleven"), ("Twelve", "H4.R1.H1.R1", "Twelve"))
    if support_nine:
        cases = (("Nine", "H2.R1.H2.R1", "NineRaised"),)
    for group, suffix, reduction_name in cases:
        step = f"{BASE}.{suffix}"
        reduction = DIRECTORY / f"FangFive{reduction_name}Reduction.lean"
        (desk / "reductions" / f"{step}.lean").write_text(reduction.read_text())
        for leaf, sector in enumerate(("Raised", "NoSeven"), 1):
            proof = make_proof(prefix, build, group, sector, step, leaf)
            output = desk / "proofs" / f"{step}.H{leaf}.lean"
            output.write_text(proof)
            print(output.name, len(proof.encode()))


def stage_raised_twelve(build, desk, band_prefix, replay_kind):
    step = f"{BASE}.H4.R1.H1.R1"
    proof = make_proof(band_prefix.read_text(), build, "Twelve", "Raised", step, 1, replay_kind)
    output = desk / "proofs" / f"{step}.H1.lean"
    output.write_text(proof)
    print(output.name, len(proof.encode()))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path)
    parser.add_argument("desk", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--shared-raised-twelve", type=Path, metavar="BAND_PREFIX")
    mode.add_argument("--all-raised-twelve", type=Path, metavar="GROUPED_PREFIX")
    parser.add_argument("--support-nine", action="store_true")
    args = parser.parse_args()
    if args.shared_raised_twelve:
        stage_raised_twelve(args.build, args.desk, args.shared_raised_twelve, "Shared")
    elif args.all_raised_twelve:
        stage_raised_twelve(args.build, args.desk, args.all_raised_twelve, "All")
    else:
        stage(args.build, args.desk, args.support_nine)
