"""Stage the low-valuation support-eleven and support-twelve prime splits."""

from argparse import ArgumentParser
from pathlib import Path
import re

from AssembleRankedTarget import scope_ranked_options
from PruneRankedTarget import reachable, split_commands, strip_comments, tidy
from StageFangFiveValuationLeaves import BASE, DIRECTORY, body, checker_prefix


def stage_reduction(desk, parent, support, cutoff):
    step = f"{parent}.H3.R1"
    parent_namespace = "R_" + parent.replace(".", "_")
    namespace = "R_" + step.replace(".", "_")
    lines = [f"import OMAReductions.{parent_namespace}", "", f"namespace OMA.{namespace}", ""]
    for i, d11, d13 in ((1, "¬ ", "¬ "), (2, "¬ ", ""), (3, "", "¬ "), (4, "", "")):
        lines.extend([
            f"def H{i} : Prop :=",
            "  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →",
            f"    ¬ 3 ∣ n → n.primeFactors.card = {support} → n.factorization 5 < {cutoff} →",
            f"    7 ∣ n → {d11}11 ∣ n → {d13}13 ∣ n → n.Pseudoperfect",
            "",
        ])
    lines.extend([
        f"theorem main : H1 → H2 → H3 → H4 → OMA.{parent_namespace}.H3 := by",
        "  intro h1 h2 h3 h4 n hn ho ha hp h3nd hc he h7",
        "  by_cases d11 : 11 ∣ n",
        "  · by_cases d13 : 13 ∣ n",
        "    · exact h4 n hn ho ha hp h3nd hc he h7 d11 d13",
        "    · exact h3 n hn ho ha hp h3nd hc he h7 d11 d13",
        "  · by_cases d13 : 13 ∣ n",
        "    · exact h2 n hn ho ha hp h3nd hc he h7 d11 d13",
        "    · exact h1 n hn ho ha hp h3nd hc he h7 d11 d13",
        "",
        f"end OMA.{namespace}",
        "",
    ])
    (desk / "reductions" / f"{step}.lean").write_text("\n".join(lines))
    return step, namespace


def stage_no_thirteen_reduction(desk, parent, support, cutoff):
    step = f"{parent}.H3.R1"
    parent_namespace = "R_" + parent.replace(".", "_")
    namespace = "R_" + step.replace(".", "_")
    source = f"""import OMAReductions.{parent_namespace}

namespace OMA.{namespace}

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = {support} → n.factorization 5 < {cutoff} →
    7 ∣ n → 11 ∣ n → ¬ 13 ∣ n → ¬ 17 ∣ n → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = {support} → n.factorization 5 < {cutoff} →
    7 ∣ n → 11 ∣ n → ¬ 13 ∣ n → 17 ∣ n → n.Pseudoperfect

theorem main : H1 → H2 → OMA.{parent_namespace}.H3 := by
  intro h1 h2 n hn ho ha hp h3nd hc he h7 h11 h13
  by_cases d17 : 17 ∣ n
  · exact h2 n hn ho ha hp h3nd hc he h7 h11 h13 d17
  · exact h1 n hn ho ha hp h3nd hc he h7 h11 h13 d17

end OMA.{namespace}
"""
    (desk / "reductions" / f"{step}.lean").write_text(source)
    return step, namespace


def stage_core_valuation_reduction(desk, parent, support, cutoff):
    step = f"{parent}.H4.R1"
    parent_namespace = "R_" + parent.replace(".", "_")
    namespace = "R_" + step.replace(".", "_")
    bounds = ["n.factorization 5 = 3", "n.factorization 5 = 4", "n.factorization 5 ≤ 2"]
    if support == 11:
        bounds.append("5 ≤ n.factorization 5")
    lines = [f"import OMAReductions.{parent_namespace}", "", f"namespace OMA.{namespace}", ""]
    for i, bound in enumerate(bounds, 1):
        lines.extend([
            f"def H{i} : Prop :=",
            "  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →",
            f"    ¬ 3 ∣ n → n.primeFactors.card = {support} → n.factorization 5 < {cutoff} →",
            f"    7 ∣ n → 11 ∣ n → 13 ∣ n → {bound} → n.Pseudoperfect",
            "",
        ])
    hypotheses = " → ".join(f"H{i}" for i in range(1, len(bounds) + 1))
    names = " ".join(f"h{i}" for i in range(1, len(bounds) + 1))
    lines.extend([
        f"theorem main : {hypotheses} → OMA.{parent_namespace}.H4 := by",
        f"  intro {names} n hn ho ha hp h3nd hc he h7 h11 h13",
        "  by_cases he3 : n.factorization 5 = 3",
        "  · exact h1 n hn ho ha hp h3nd hc he h7 h11 h13 he3",
        "  by_cases he4 : n.factorization 5 = 4",
        "  · exact h2 n hn ho ha hp h3nd hc he h7 h11 h13 he4",
    ])
    if support == 11:
        lines.extend([
            "  by_cases hlo : n.factorization 5 ≤ 2",
            "  · exact h3 n hn ho ha hp h3nd hc he h7 h11 h13 hlo",
            "  · exact h4 n hn ho ha hp h3nd hc he h7 h11 h13 (by omega)",
        ])
    else:
        lines.append("  exact h3 n hn ho ha hp h3nd hc he h7 h11 h13 (by omega)")
    lines.extend(["", f"end OMA.{namespace}", ""])
    (desk / "reductions" / f"{step}.lean").write_text("\n".join(lines))
    return step, namespace


def stage_leaf(desk, prefix, step, namespace, replay, leaf, tail_prefix, shared,
               binders="_ h7 h11 h13", dtests="h7, h11, h13", head_exponent=1,
               fixed=False):
    first = re.sub(r"^import FormalConjectures[^\n]+", f"import OMAReductions.{namespace}",
                   prefix, count=1, flags=re.M)
    sources = [first]
    if shared:
        sources.extend(body(DIRECTORY / f"{module}.lean")
                       for module in ("FangSharedExponentBudget", "FangSharedExponentReplay"))
        if replay.stem.endswith("AllReplay"):
            sources.insert(1, "open scoped BigOperators\n")
            sources.extend(body(DIRECTORY / f"{module}.lean") for module in
                           ("FangMultiplicativeMean", "FangPrimitiveTailMean", "FangTailMeanReplay"))
    else:
        sources.extend(body(DIRECTORY / f"{module}.lean")
                       for module in ("FangJointExponentCap", "FangJointExponentReplay"))
    sources.extend((body(DIRECTORY / "FangFiveSupportPrefix.lean"),
                    scope_ranked_options(body(replay))))
    theorem = replay.stem.removesuffix("Replay")
    ps = ", ".join(map(str, tail_prefix))
    slot = f"⟨5, {head_exponent}, {str(fixed).lower()}⟩"
    if fixed:
        fit_exponent = "he.ge, fun _ => he.symm"
    elif head_exponent == 1:
        fit_exponent = "hprime.factorization_pos_of_dvd ho.pos.ne' h5, by simp"
    else:
        fit_exponent = "hlo, by simp"
    sources.append(f"""
open OddWeirdSubproblems

theorem OMA.solution : OMA.{namespace}.H{leaf} := by
  intro n hn ho ha hp h3 hc {binders}
  have h5 : 5 ∣ n := (smallOddAbundant_has_three_or_five hn ho ha).resolve_left h3
  have hprime : (5 : ℕ).Prime := by decide
  have hfit : Slot.Fits {slot} (5, n.factorization 5) :=
    ⟨hprime, rfl, {fit_exponent}⟩
  refine pseudoperfect_of_fangSupportPrefix (head := {slot})
    (ps := [{ps}]) {theorem}_closed hn ho ha hp hfit (by decide) hc (by decide) ?_
  apply fangSupportPrefix_of_divisibility ho (by decide) (by decide)
  intro p hm hlt
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hm
  rcases hm with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    norm_num at hlt <;> simp [h3, h5, {dtests}]
""")
    commands = split_commands(tidy(strip_comments("\n".join(sources))))
    retained = reachable(commands, ["OMA.solution"])
    proof = tidy("".join(text for i, (_, text) in enumerate(commands) if i in retained))
    output = desk / "proofs" / f"{step}.H{leaf}.lean"
    output.write_text(proof)
    print(output.name, len(proof.encode()))


def stage_ten(build, desk, prefix, band_prefix):
    ten_step = f"{BASE}.H3.R1.H2.R1"
    ten_namespace = "R_" + ten_step.replace(".", "_")
    (desk / "reductions" / f"{ten_step}.lean").write_text(
        (DIRECTORY / "FangFiveTenWithElevenReduction.lean").read_text())
    for leaf, ps, binders, dtests in (
        (1, (), "h11 h7", "h7"),
        (2, (7, 11), "h11 h7 h13 h17", "h7, h11, h13, h17"),
        (3, (7, 11, 17), "h11 h7 h13 h17", "h7, h11, h13, h17"),
    ):
        replay = build / f"FangFive10WithElevenLeaf{leaf}.lean"
        shared = build / f"FangFive10WithElevenLeaf{leaf}SharedReplay.lean"
        if band_prefix and shared.is_file():
            stage_leaf(desk, band_prefix, ten_step, ten_namespace, shared, leaf, ps, True, binders, dtests)
        elif replay.is_file():
            stage_leaf(desk, prefix, ten_step, ten_namespace, replay, leaf, ps, False, binders, dtests)


def stage_nine(build, desk, prefix):
    step = f"{BASE}.H2.R1.H2.R1.H3.R1"
    namespace = "R_" + step.replace(".", "_")
    (desk / "reductions" / f"{step}.lean").write_text(
        (DIRECTORY / "FangFiveNineMiddleReduction.lean").read_text())
    for leaf, ps, names in ((1, (7,), ("h7", "h11")), (2, (7, 11), ("h7", "h11", "h13"))):
        replay = build / f"FangFive9MiddleLeaf{leaf}.lean"
        if replay.is_file():
            stage_leaf(desk, prefix, step, namespace, replay, leaf, ps, False,
                       "hlo _ " + " ".join(names), ", ".join(names), head_exponent=2)


def stage(build, desk, band_prefix, all_prefix=None):
    prefix = checker_prefix(build)
    for support, cutoff, parent_suffix in (
        (11, 7, "H3.R1.H3.R1"), (12, 5, "H4.R1.H1.R1"),
    ):
        step, namespace = stage_reduction(desk, f"{BASE}.{parent_suffix}", support, cutoff)
        core_step, core_namespace = stage_core_valuation_reduction(desk, step, support, cutoff)
        for leaf, exponent in ((1, 3), (2, 4)):
            proof = build / f"FangFive{support}CoreVal{exponent}.lean"
            if proof.is_file():
                stage_leaf(desk, prefix, core_step, core_namespace, proof, leaf,
                           (7, 11, 13), False, "_ h7 h11 h13 he",
                           head_exponent=exponent, fixed=True)
        if support == 11 and all_prefix:
            high_step = f"{core_step}.H4.R1"
            high_namespace = "R_" + high_step.replace(".", "_")
            parent_module = "R_" + core_step.replace(".", "_")
            source = f"""import OMAReductions.{parent_module}

namespace OMA.{high_namespace}

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ∣ n → 11 ∣ n → 13 ∣ n →
    n.factorization 5 = 5 → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ∣ n → 11 ∣ n → 13 ∣ n →
    n.factorization 5 = 6 → n.Pseudoperfect

theorem main : H1 → H2 → OMA.{parent_module}.H4 := by
  intro h1 h2 n hn ho ha hp h3 hc hlt h7 h11 h13 hlo
  by_cases he : n.factorization 5 = 5
  · exact h1 n hn ho ha hp h3 hc h7 h11 h13 he
  · exact h2 n hn ho ha hp h3 hc h7 h11 h13 (by omega)

end OMA.{high_namespace}
"""
            (desk / "reductions" / f"{high_step}.lean").write_text(source)
            for leaf, exponent in ((1, 5), (2, 6)):
                replay = build / f"FangFive11CoreVal{exponent}AllReplay.lean"
                if replay.is_file():
                    stage_leaf(desk, all_prefix, high_step, high_namespace, replay, leaf,
                               (7, 11, 13), True, "h7 h11 h13 he",
                               head_exponent=exponent, fixed=True)
        no13_step, no13_namespace = stage_no_thirteen_reduction(desk, step, support, cutoff)
        replay = build / f"FangFive{support}LowNo13No17SharedReplay.lean"
        if band_prefix and replay.is_file():
            stage_leaf(desk, band_prefix, no13_step, no13_namespace, replay, 1, (7, 11), True,
                       "_ h7 h11 h13 h17", "h7, h11, h13, h17")
        for leaf, ps in ((1, (7,)), (2, (7, 13)), (3, (7, 11)), (4, (7, 11, 13))):
            stem = f"FangFive{support}LowLeaf{leaf}"
            shared = build / f"{stem}SharedReplay.lean"
            plain = build / f"{stem}.lean"
            if band_prefix and shared.is_file():
                stage_leaf(desk, band_prefix, step, namespace, shared, leaf, ps, True)
            elif plain.is_file():
                stage_leaf(desk, prefix, step, namespace, plain, leaf, ps, False)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path)
    parser.add_argument("desk", type=Path)
    parser.add_argument("--band-prefix", type=Path)
    parser.add_argument("--all-prefix", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--support-ten", action="store_true")
    mode.add_argument("--support-nine", action="store_true")
    args = parser.parse_args()
    band_prefix = args.band_prefix.read_text() if args.band_prefix else None
    if args.support_ten:
        stage_ten(args.build, args.desk, checker_prefix(args.build), band_prefix)
    elif args.support_nine:
        stage_nine(args.build, args.desk, checker_prefix(args.build))
    else:
        stage(args.build, args.desk, band_prefix,
              args.all_prefix.read_text() if args.all_prefix else None)
