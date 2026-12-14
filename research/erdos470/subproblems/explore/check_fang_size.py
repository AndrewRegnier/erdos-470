"""Compare the pilot and official cutoffs on the simple executable tree.

This script invokes the pinned Lean interpreter. Its counts are measurements,
not mathematical proof certificates.
"""

from argparse import ArgumentParser
import os
from pathlib import Path
import subprocess

PIN = "0df444a360eaa60ab8c11dca51a86af692955474"

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cutoff", type=int)
    parser.add_argument("floor", type=int, help="Limit on visited states per root")
    args = parser.parse_args()
    cache = Path.home() / ".cache" / "lefttosolve470"
    mathlib = Path(os.environ.get("ERDOS470_MATHLIB", cache / f"mathlib4-{PIN}"))
    environment = dict(os.environ, LEAN_PATH=str(cache / "subproblem-build"))
    source = Path(__file__).with_name("MeasureFang.lean").resolve()
    subprocess.run([str(Path.home() / ".elan/bin/lake"), "env", "lean", "--run",
                    str(source), str(args.cutoff), str(args.floor)],
                   cwd=mathlib, env=environment, check=True)
