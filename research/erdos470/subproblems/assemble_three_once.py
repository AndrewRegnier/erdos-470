"""Assemble the single-file proof for the merged R2.H1 reduction step."""

from argparse import ArgumentParser
from pathlib import Path

from GenerateThreeOnce import write


MODULE = "OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2"
DECL = "OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2.H1"


def assemble(output, root):
    from io import StringIO

    certificate = StringIO()
    write(certificate, 150)
    sources = [
        (root / name).read_text()
        for name in ("SearchBounds.lean", "SearchRules.lean", "SearchReplay.lean",
                     "PrimeCoordinates.lean")
    ] + [certificate.getvalue(), (root / "ThreeOnceReplay.lean").read_text()]
    extra_imports = sorted({
        line for source in sources for line in source.splitlines()
        if line.startswith("import Mathlib.")
    })
    output.write(f"import {MODULE}\n")
    output.write("\n".join(extra_imports) + "\n\n")
    output.write("/-! Certified exclusion for the valuation-one branch of Erdős 470. -/\n\n")
    for source in sources:
        output.write("\n".join(line for line in source.splitlines()
                               if not line.startswith("import ")).strip() + "\n\n")
    output.write(f"theorem OMA.solution : {DECL} := by\n"
                 "  exact OddWeirdSubproblems.primitiveAbundant_fifteen_not_nine\n")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.output.open("w") as output:
        assemble(output, Path(__file__).resolve().parent)
