"""Assemble the four proof steps for the unsubmitted valuation reduction."""

from argparse import ArgumentParser
from pathlib import Path

from AssembleRankedTarget import ROOT, dependency_sources, flatten, namespace_section, scope_ranked_options

TARGET = "Erdos470.erdos_470.variants.odd_weird_prime_div.R2.H2.R1"
NAMESPACE = "OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1"
IMPORT = "import OMAReductions." + NAMESPACE.removeprefix("OMA.")


def small_proof(prior):
    sources = dependency_sources("NineDivisor", "StreamReplay")
    sources.append(namespace_section(prior, "private theorem nineSmallBlock1", "theorem nineSmallComputed2"))
    sources.append(namespace_section(prior, "private def nineFourBlock0", "theorem nineFourRootClosed"))
    sources.append(f"""open OddWeirdSubproblems

theorem OMA.solution : {NAMESPACE}.H1 := by
  intro n ho ha hc hp h9
  by_contra hpp
  apply noPrimitiveWeird_nine_of_roots (k := 3) _ ho ⟨ha, hpp⟩ hc hp h9
  intro r hr
  interval_cases r
  · exact nineSmallComputed0
  · exact nineSmallComputed1
  · exact nineSmallComputed2
  · exact nineFourRootClosed
""")
    return flatten(sources, IMPORT)


def valuation_proof(step, roots, exponents):
    sources = dependency_sources("NineDivisor", "UnboundedRankedCertificate")
    sources.append((ROOT / "explore/RankFiveValuationAdapter.lean").read_text())
    sources.extend(scope_ranked_options(path.read_text()) for path in roots)
    header = f"""open OddWeirdSubproblems

theorem OMA.solution : {NAMESPACE}.H{step} := by
"""
    if exponents:
        branches = [header, "  intro n ho ha hc hp hlo hhi\n"]
        cases = " ∨ ".join(f"n.factorization 3 = {k}" for k in exponents)
        branches.append(f"  have he : {cases} := by omega\n")
        branches.append("  rcases he with " + " | ".join("he" for _ in exponents) + "\n")
        for k in exponents:
            branches.append(
                f"  · exact primitiveAbundant_five_pseudoperfect_of_three_root threeFixed{k}Root_closed"
                " ho ha hc hp (by decide) (by omega) (by omega)\n"
            )
        sources.append("".join(branches))
    else:
        sources.append(header + """  intro n ho ha hc hp hval
  exact primitiveAbundant_five_pseudoperfect_of_three_root threeAtLeast9Root_closed
    ho ha hc hp (by decide) hval (by simp)
""")
    return flatten(sources, IMPORT)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("prior", type=Path)
    parser.add_argument("roots", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / f"{TARGET}.H1.lean").write_text(small_proof(args.prior.read_text()))
    for step, exponents in [(2, range(2, 6)), (3, range(6, 9)), (4, ())]:
        roots = [args.roots / f"ThreeFixed{k}.lean" for k in exponents] if exponents else [
            args.roots / "ThreeAtLeast9.lean"
        ]
        (args.output / f"{TARGET}.H{step}.lean").write_text(valuation_proof(step, roots, exponents))
