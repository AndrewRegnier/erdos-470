"""Encode each certified sparse replay block as one hexadecimal numeral."""

from argparse import ArgumentParser
from collections import defaultdict
import json
from pathlib import Path


def put_nat(data, n):
    while n >= 128:
        data.append((n & 127) | 128)
        n >>= 7
    data.append(n)


def encode_lz(raw):
    """Find backward copies with a bounded match table and emit literal runs."""
    links = defaultdict(list)
    encoded = bytearray()
    literal = bytearray()

    def flush_literals():
        if literal:
            encoded.append(0)
            put_nat(encoded, len(literal))
            encoded.extend(literal)
            literal.clear()

    i = 0
    while i < len(raw):
        key = raw[i:i + 3]
        start, length = i, 0
        if len(key) == 3:
            for candidate in reversed(links[key][-64:]):
                matched = 0
                while i + matched < len(raw) and raw[i + matched] == raw[candidate + matched]:
                    matched += 1
                if matched > length:
                    start, length = candidate, matched
        step = length if length >= 5 else 1
        if step == 1:
            literal.append(raw[i])
        else:
            flush_literals()
            encoded.append(1)
            put_nat(encoded, i - start)
            put_nat(encoded, length)
        for j in range(i, i + step):
            links[raw[j:j + 3]].append(j)
        i += step

    flush_literals()
    return bytes(encoded)


def lean_box(code):
    p, r, rest = code.split(";")
    rows = []
    for entry in rest.split(":"):
        q, e, fixed = entry.split(",")
        rows.append(f"⟨{q},{e},{'true' if fixed == '1' else 'false'}⟩")
    return int(p), f"⟨[{','.join(rows)}],{p},{r}⟩"


def generate(raw, blocks, output, stop, compressed, pivot, prefix, theorem_name,
             lift_sweeps=False, hybrid_points=False, lift_points=False, cut_list=False, palette=False):
    names = {root: f"{prefix}Block{i}" for i, (root, *_) in enumerate(blocks)}
    imports = ["GuidedPoint" if pivot or hybrid_points else "StreamReplay"]
    if lift_sweeps:
        imports.append("LiftedSweep")
    if lift_points:
        imports.append("LiftedPoint")
    if palette:
        imports.append("PaletteReplay")
    print("\n".join(f"import {name}" for name in imports), file=output)
    print("\nnamespace OddWeirdSubproblems\n", file=output)
    decoder = "liftedPoint" if lift_points else "hybridPoint" if hybrid_points else (
        "guidedBitPoint" if pivot else "PointReplay.ofDivisors decodePoint"
    )
    for root, cuts, fuel, offset, length, _ in blocks[:stop]:
        name = names[root]
        p, term = lean_box(root)
        payload = raw[offset:offset + length]
        packed = encode_lz(payload) if compressed else payload
        n = int.from_bytes(packed, "little")
        hs = [names[cut] for cut in cuts]
        if cut_list:
            if not compressed:
                raise ValueError("the cut-list proof expects LZ-packed input")
            certificate = ".nil"
            for dependency in reversed(hs):
                certificate = f"(.cons {dependency}Closed {certificate})"
            sweep = "liftedSweep" if lift_sweeps else "SweepVerifier.ofActions decodeStreamAction"
            print("set_option maxRecDepth 32000 in\nset_option maxHeartbeats 0 in", file=output)
            print(f"private theorem {name}Closed : ({term} : Box).Closed :=", file=output)
            print(f"  checkPackedCuts (readPoint := {decoder}) (readSweep := {sweep})", file=output)
            pruning = "palettePruning" if palette else ".none"
            print(f"    {pruning} {certificate} {fuel} {len(packed)} {n:#x}", file=output)
            print(f"    (by decide) ⟨{p // 2}, rfl⟩ (by decide +kernel)\n", file=output)
            continue
        print(f"private def {name} : Box := {term}", file=output)
        print("set_option maxRecDepth 32000 in", file=output)
        print("set_option maxHeartbeats 0 in", file=output)
        print(f"private theorem {name}Closed : {name}.Closed := by", file=output)
        if compressed:
            method = "checkPackedBlock"
        else:
            method = "checkUnpackedBlock"
        print(f"  apply {method} (readPoint := {decoder}) (fuel := {fuel}) (count := {len(packed)}) "
              f"(value := {hex(n)})", file=output)
        if lift_sweeps:
            print("    (readSweep := liftedSweep)", file=output)
        if palette:
            print("    (prune := palettePruning)", file=output)
        if hs:
            tests = " || ".join(f"boxEqual b {x}" for x in hs)
            print(f"    (cut := fun b => {tests})", file=output)
            print("  · intro b h", file=output)
            if len(hs) == 1:
                print("    have e := (boxEqual_iff_eq _ _).mp h", file=output)
                print(f"    exact e.symm ▸ {hs[0]}Closed", file=output)
            else:
                print("    simp only [Bool.or_eq_true, boxEqual_iff_eq] at h", file=output)
                cases = "rfl"
                for _ in hs[1:]:
                    cases = f"({cases} | rfl)"
                print(f"    rcases h with {cases}", file=output)
                for x in hs:
                    print(f"    · exact {x}Closed", file=output)
        else:
            print("    (cut := fun _ => false)", file=output)
            print("  · simp", file=output)
        print(f"  · exact (show 1 < {p} by decide)", file=output)
        print(f"  · exact ⟨{p // 2},rfl⟩", file=output)
        print("  · decide +kernel\n", file=output)
    root = blocks[:stop][-1][0]
    print(f"theorem {theorem_name} : ({lean_box(root)[1]} : Box).Closed :="
          f" {names[root]}Closed\n", file=output)
    print("end OddWeirdSubproblems", file=output)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("stream", type=Path)
    parser.add_argument("index", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--blocks", type=int)
    parser.add_argument("--compress", action="store_true")
    points = parser.add_mutually_exclusive_group()
    points.add_argument("--pivot", action="store_true")
    points.add_argument("--hybrid-points", action="store_true")
    points.add_argument("--lift-points", action="store_true")
    parser.add_argument("--lift-sweeps", action="store_true")
    parser.add_argument("--cut-list", action="store_true")
    parser.add_argument("--palette", action="store_true")
    parser.add_argument("--prefix", default="hint")
    parser.add_argument("--name", default="nineFiveRootClosed")
    args = parser.parse_args()
    blocks = json.loads(args.index.read_text())
    with args.output.open("w") as output:
        generate(args.stream.read_bytes(), blocks, output, args.blocks, args.compress,
                 args.pivot, args.prefix, args.name, args.lift_sweeps, args.hybrid_points,
                 args.lift_points, args.cut_list, args.palette)
