"""Emit kernel replay proof blocks from the compressed ratio manifest."""

from argparse import ArgumentParser
import json
from pathlib import Path

from PackLiddyHuffman import unbase85le32
from PackHintedBlocks import lean_box


def emit(blocks, out):
    names = {block["root"]: f"ratioBlock{i}" for i, block in enumerate(blocks)}
    print("import RatioReplay\n\nnamespace OddWeirdSubproblems\n", file=out)
    for block in blocks:
        name = names[block["root"]]
        prime, term = lean_box(block["root"])
        link = ".nil"
        for cut in reversed(block["cuts"]):
            link = f"(.cons {names[cut]} {link})"
        payload = int.from_bytes(unbase85le32(block["payload"]), "little")
        print("set_option maxRecDepth 64000 in\nset_option maxHeartbeats 0 in", file=out)
        print(f"private theorem {name} : ({term} : Box).Closed :=", file=out)
        print("  checkRatioCuts (dictionary := liddyRatioTable) (book := liddyBlockBook)", file=out)
        print(f"    {link} {block['fuel']} {block['decodedBytes']} {payload:#x}", file=out)
        print(f"    (by decide) ⟨{prime // 2}, rfl⟩ (by decide +kernel)\n", file=out)
    root = blocks[-1]["root"]
    _, term = lean_box(root)
    print(f"theorem nineFiveRootClosed : ({term} : Box).Closed := {names[root]}\n", file=out)
    print("end OddWeirdSubproblems", file=out)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--blocks", type=int)
    args = parser.parse_args()
    blocks = json.loads(args.manifest.read_text())["blocks"][:args.blocks]
    with args.output.open("w") as output:
        emit(blocks, output)
