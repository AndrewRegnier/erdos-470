"""Split generated Fang root blocks into sequential Lean kernel checkpoints."""

from argparse import ArgumentParser
from pathlib import Path
import re


def split(source, directory, blocks_per_module):
    text = source.read_text()
    root = re.search(r"^theorem (\w+_closed) ", text, re.M)
    if root is None:
        raise ValueError("Missing root theorem")
    stem = root[1][:-len("_closed")].removesuffix("Root")
    first_match = re.search(r"^private theorem (\w+)Block0 ", text, re.M)
    if first_match is None:
        raise ValueError("Missing first replay block")
    first = first_match.start()
    header = text[:first]
    declarations = text[first:root.start()].replace("private theorem ", "theorem ")
    blocks = re.split(rf"(?=^theorem {first_match[1]}Block\d+ )", declarations, flags=re.M)[1:]
    if not blocks:
        raise ValueError("Missing block declarations")
    directory.mkdir(parents=True, exist_ok=True)
    previous = None
    for index, start in enumerate(range(0, len(blocks), blocks_per_module)):
        stop = start + blocks_per_module
        module = f"{stem[0].upper()}{stem[1:]}Part{index:03d}"
        imports = f"import {previous}\n" if previous else ""
        body = "".join(blocks[start:stop])
        if stop >= len(blocks):
            ending = text[root.start():]
        else:
            ending = "end OddWeirdSubproblems\n"
        (directory / f"{module}.lean").write_text(imports + header + body + ending)
        print(module)
        previous = module


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--blocks-per-module", type=int, default=8)
    args = parser.parse_args()
    if args.blocks_per_module < 1:
        parser.error("expected a positive block count")
    split(args.source, args.directory, args.blocks_per_module)
