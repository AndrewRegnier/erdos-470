"""Stage the support-eleven low valuation leaf without 17 and 19."""

from argparse import ArgumentParser
from pathlib import Path
import re

from AssembleRankedTarget import scope_ranked_options
from PruneRankedTarget import reachable, split_commands, strip_comments, tidy
from StageFangFiveLowValuation import stage_leaf
from StageFangFiveValuationLeaves import BASE, DIRECTORY, body


def sector_input(desk, sector):
    step = f"{BASE}.H3.R1.H3.R1.H3.R1.H4.R1.H3.R1"
    if sector == 1:
        reduction = DIRECTORY / "FangFiveElevenCoreLowReduction.lean"
        (desk / "reductions" / f"{step}.lean").write_text(reduction.read_text())
        return step, "FangFive11CoreLowLateAt", 21, (7, 11, 13)
    prime = 19 if sector == 2 else 17
    parent = "R_" + step.replace(".", "_")
    step = f"{step}.H{sector}.R1"
    namespace = "R_" + step.replace(".", "_")
    d17, d19 = ("¬ ", "") if sector == 2 else ("", "¬ ")
    common = f"""  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ∣ n → 11 ∣ n → 13 ∣ n →
    n.factorization 5 ≤ 2 → {d17}17 ∣ n → {d19}19 ∣ n"""
    source = f"""import OMAReductions.{parent}

namespace OMA.{namespace}

def H1 : Prop :=
{common} → ¬ 23 ∣ n → n.Pseudoperfect

def H2 : Prop :=
{common} → 23 ∣ n → n.Pseudoperfect

theorem main : H1 → H2 → OMA.{parent}.H{sector} := by
  intro h1 h2 n hn ho ha hp h3nd hc h7 h11 h13 hval h17 h19
  by_cases d23 : 23 ∣ n
  · exact h2 n hn ho ha hp h3nd hc h7 h11 h13 hval h17 h19 d23
  · exact h1 n hn ho ha hp h3nd hc h7 h11 h13 hval h17 h19 d23

end OMA.{namespace}
"""
    (desk / "reductions" / f"{step}.lean").write_text(source)
    return step, f"FangFive11CoreWith{prime}No23At", 25, (7, 11, 13, prime)


def stage(build, desk, checker, sector=1):
    step, base, cutoff, tail = sector_input(desk, sector)
    namespace = "R_" + step.replace(".", "_")
    header = re.sub(r"^import FormalConjectures[^\n]+", f"import OMAReductions.{namespace}",
                    checker.read_text(), count=1, flags=re.M)
    helpers = ("FangSharedExponentBudget", "FangSharedExponentReplay", "FangMultiplicativeMean",
               "FangPrimitiveTailMean", "FangTailMeanReplay", "FangFiveSupportPrefix")
    sources = [header, "open scoped BigOperators",
               *(body(DIRECTORY / f"{module}.lean") for module in helpers)]
    for exponent in (1, 2):
        replay = build / f"{base}{exponent}AllReplay.lean"
        sources.append(scope_ranked_options(body(replay)))
    data = ", ".join(map(str, (5, *tail)))
    tail_list = ", ".join(map(str, tail))
    slots = ", ".join(f"⟨{prime}, 1, false⟩" for prime in tail)
    remaining = 10 - len(tail)
    extra_binder = " h23" if sector != 1 else ""
    extra_simp = ", h23" if sector != 1 else ""
    sources.append(f"""
open OddWeirdSubproblems

theorem OMA.solution : OMA.{namespace}.H1 := by
  intro n hn ho ha hp h3 hc h7 h11 h13 hv h17 h19{extra_binder}
  have h5 : 5 ∣ n := (smallOddAbundant_has_three_or_five hn ho ha).resolve_left h3
  have hprime : (5 : ℕ).Prime := by decide
  have hlo := hprime.factorization_pos_of_dvd ho.pos.ne' h5
  have hprefix : n.primeFactors.filter (· < {cutoff}) = ([{data}] : List ℕ).toFinset := by
    apply fangSupportPrefix_of_divisibility ho (by decide) (by decide)
    intro p hm hlt
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hm
    rcases hm with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num at hlt <;> simp [h3, h5, h7, h11, h13, h17, h19{extra_simp}]
  have close (e : ℕ) (he : n.factorization 5 = e)
      (root : (⟨[⟨5, e, true⟩, {slots}],
        {cutoff}, {remaining}⟩ : Box).ClosedBelow (10 ^ 21)) : n.Pseudoperfect := by
    have hfit : Slot.Fits ⟨5, e, true⟩ (5, n.factorization 5) :=
      ⟨hprime, rfl, he.ge, fun _ => he.symm⟩
    have hsorted : ([{data}] : List ℕ).Pairwise (· < ·) := by decide
    exact pseudoperfect_of_fangSupportPrefix (head := ⟨5, e, true⟩)
      (ps := [{tail_list}]) root hn ho ha hp hfit (by decide : 2 < {cutoff}) hc hsorted hprefix
  by_cases he : n.factorization 5 = 1
  · exact close 1 he {base}1All_closed
  · exact close 2 (by omega) {base}2All_closed
""")
    commands = split_commands(tidy(strip_comments("\n".join(sources))))
    retained = reachable(commands, ["OMA.solution"])
    proof = tidy("".join(text for i, (_, text) in enumerate(commands) if i in retained))
    path = desk / "proofs" / f"{step}.H1.lean"
    path.write_text(proof)
    print(path.name, len(proof.encode()))


def stage_both(build, desk, checker):
    step = f"{BASE}.H3.R1.H3.R1.H3.R1.H4.R1.H3.R1.H4.R1"
    namespace = "R_" + step.replace(".", "_")
    reduction = DIRECTORY / "FangFiveElevenBothReduction.lean"
    (desk / "reductions" / f"{step}.lean").write_text(reduction.read_text())
    replay = build / "FangFive11CoreWith17And19At2AllReplay.lean"
    stage_leaf(desk, checker.read_text(), step, namespace, replay, 2,
               (7, 11, 13, 17, 19), True, "h7 h11 h13 h17 h19 he",
               "h7, h11, h13, h17, h19", head_exponent=2, fixed=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path)
    parser.add_argument("desk", type=Path)
    parser.add_argument("checker", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--sector", type=int, choices=(1, 2, 3), default=1)
    mode.add_argument("--both", action="store_true")
    args = parser.parse_args()
    if args.both:
        stage_both(args.build, args.desk, args.checker)
    else:
        stage(args.build, args.desk, args.checker, args.sector)
