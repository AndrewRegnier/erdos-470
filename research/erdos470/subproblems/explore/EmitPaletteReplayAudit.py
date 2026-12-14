"""Emit a local executable audit of every palette certificate block."""

from argparse import ArgumentParser
import json
from pathlib import Path

from PackHintedBlocks import lean_box


def emit(source, rows, output):
    print("import PaletteReplay\nopen OddWeirdSubproblems", file=output)
    print("set_option maxHeartbeats 0\nset_option maxRecDepth 32000", file=output)
    print("private def blocks : List (Box × List Box × Nat × Nat × Nat) := [", file=output)
    for i, (root, cuts, fuel, offset, length, _) in enumerate(rows):
        box = lean_box(root)[1]
        frontier = "[" + ", ".join(lean_box(cut)[1] for cut in cuts) + "]"
        value = int.from_bytes(source[offset:offset + length], "little")
        ending = "]" if i + 1 == len(rows) else ","
        print(f"  ({box}, {frontier}, {fuel}, {length}, {value:#x}){ending}", file=output)
    print("""#eval blocks.zipIdx.filterMap (fun ((b, cuts, fuel, count, value), i) =>
  let actual := streamReplay guidedBitPoint liftedSweep palettePruning (fun q => cuts.any (boxEqual q))
    fuel b (bytesFromNat count value)
  if actual == some [] then none else some i)""", file=output)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("stream", type=Path)
    parser.add_argument("index", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.output.open("w") as output:
        emit(args.stream.read_bytes(), json.loads(args.index.read_text()), output)
