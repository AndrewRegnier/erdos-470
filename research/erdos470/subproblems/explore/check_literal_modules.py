"""Kernel-check a literal replay with reusable per-module checkpoints."""

from argparse import ArgumentParser
import hashlib
import os
from pathlib import Path
import subprocess
import sys

from SplitLiteralReplay import split

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from check import ALLOWED, LAKE, MATHLIB, build


def signature(files):
    digest = hashlib.sha256()
    for file in files:
        digest.update(file.name.encode())
        digest.update(file.read_bytes())
    return digest.hexdigest()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--blocks-per-module", type=int, default=40)
    args = parser.parse_args()

    source = args.source.resolve()
    directory = args.directory.resolve()
    final = split(source, directory, args.blocks_per_module)
    env = dict(os.environ, LEAN_PATH=str(directory))

    def run(command, **options):
        return subprocess.run([str(LAKE), "env", "lean", *command], cwd=MATHLIB,
                              env=env, check=True, text=True, **options)

    build("LiteralReplay", directory, set(), run)
    math_sources = sorted(ROOT.glob("*.lean"))
    key = signature([source, *math_sources])
    for file in sorted(directory.glob("NineFiveLiteral*.lean")):
        out = file.with_suffix(".olean")
        stamp = file.with_suffix(".checked")
        token = f"{key}/{signature([file])}"
        if out.exists() and stamp.exists() and stamp.read_text() == token:
            print(f"{file.stem} reused", flush=True)
            continue
        run(["--root", str(directory), "-o", str(out), str(file)])
        stamp.write_text(token)
        print(f"{file.stem} checked", flush=True)
    audit = run(["--stdin"], input=(f"import {final}\n"
                                   "#print axioms OddWeirdSubproblems.nineFiveRootClosed\n"),
                stdout=subprocess.PIPE).stdout
    print(audit, end="")
    if "depends on axioms: [" not in audit:
        raise SystemExit("missing root axiom report")
    axioms = audit.split("depends on axioms: [", 1)[1].split("]", 1)[0].split(",")
    if set(map(str.strip, axioms)) - ALLOWED:
        raise SystemExit("disallowed axiom in root")


if __name__ == "__main__":
    main()
