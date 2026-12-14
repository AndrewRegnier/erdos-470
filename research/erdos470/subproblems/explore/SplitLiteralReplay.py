"""Split a generated literal certificate into checkpointable Lean modules."""

from argparse import ArgumentParser
from pathlib import Path
import re


BLOCK_START = re.compile(r"(?m)^private def block[0-9]+_point\b")
MAIN = re.compile(r"(?m)^theorem (?:nineFiveRootClosed|literalBlockClosed)\b")


def split(source, directory, per_module):
    text = source.read_text()
    start = [match.start() for match in BLOCK_START.finditer(text)]
    main = MAIN.search(text)
    if not start or main is None:
        raise ValueError("expected output from CertificateSearchBlock.py")
    steps = [text[a:b] for a, b in zip(start, start[1:] + [main.start()])]
    tail = text[main.start():].splitlines()[0]
    tail = tail.replace("literalBlockClosed", "nineFiveRootClosed", 1)
    previous = None

    directory.mkdir(parents=True, exist_ok=True)
    for i in range(0, len(steps), per_module):
        stem = f"NineFiveLiteral{i // per_module:03d}"
        pieces = ["import LiteralReplay" if previous is None else f"import {previous}",
                  "", "namespace OddWeirdSubproblems", "",
                  "set_option maxRecDepth 80000", "set_option maxHeartbeats 0", ""]
        for step in steps[i:i + per_module]:
            pieces.append(re.sub(r"(?m)^private (def|theorem) ", r"\1 ", step).rstrip())
            pieces.append("")
        if i + per_module >= len(steps):
            pieces += [tail, ""]
        pieces += ["end OddWeirdSubproblems", ""]
        (directory / f"{stem}.lean").write_text("\n".join(pieces))
        previous = stem
        print(stem)
    return previous


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--blocks-per-module", type=int, default=40)
    args = parser.parse_args()
    split(args.source, args.directory, args.blocks_per_module)
