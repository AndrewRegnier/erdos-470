"""Partition the wide replay trace into small kernel-computed blocks."""

from argparse import ArgumentParser
from pathlib import Path


def box(code):
    p, r, slots = code.split(";")
    packed = []
    if slots:
        for slot in slots.split(":"):
            q, exponent, fixed = slot.split(",")
            packed.append(f"⟨{q},{exponent},{'true' if fixed == '1' else 'false'}⟩")
    return p, f"(⟨[{','.join(packed)}],{p},{r}⟩ : Box)"


def read_tree(path):
    tree = {}
    with path.open() as source:
        for line in source:
            node, *children = line.rstrip("\n").split("|")
            assert node not in tree, node
            tree[node] = tuple(filter(None, children))
    return tree


def emit(tree, root, output, quota):
    counter = 0

    def block(node):
        nonlocal counter
        frontier = []
        imported = [(node, 1)]
        depth = 1
        for _ in range(quota):
            if not imported:
                break
            code, at = imported.pop()
            depth = max(depth, at)
            imported.extend((kid, at + 1) for kid in reversed(tree[code]))
        frontier = [(kid, block(kid)) for kid, _ in imported]
        depth = max([depth] + [at for _, at in imported])
        counter += 1
        name = f"wideBlock{counter}"
        p, description = box(node)
        print(f"private def {name} : Box := {description}", file=output)
        print("set_option maxRecDepth 16000 in", file=output)
        print("set_option maxHeartbeats 0 in", file=output)
        print(f"private theorem {name}Closed : {name}.Closed := by", file=output)
        cut = " || ".join(f"boxEqual b {child}" for _, child in frontier)
        cut = (f"fun b => {cut}") if cut else "fun _ => false"
        print(f"  apply wideReplay_closes (fallback := fallbackWitness) "
              f"(cut := {cut}) (fuel := {depth})", file=output)
        if frontier:
            print("  · intro b hb", file=output)
            if len(frontier) == 1:
                print("    have eq := (boxEqual_iff_eq _ _).mp hb", file=output)
                print("    subst b", file=output)
                print(f"    exact {frontier[0][1]}Closed", file=output)
            else:
                print("    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb", file=output)
                cases = "rfl"
                for _ in frontier[1:]:
                    cases = f"({cases} | rfl)"
                print(f"    rcases hb with {cases}", file=output)
                for _, child in frontier:
                    print(f"    · exact {child}Closed", file=output)
        else:
            print("  · simp", file=output)
        print(f"  · exact (show 1 < {p} by decide)", file=output)
        print(f"  · exact ⟨{int(p) // 2}, rfl⟩", file=output)
        print("  · decide +kernel\n", file=output)
        return name

    name = block(root)
    print(f"theorem nineFiveRootClosed : {box(root)[1]}.Closed := {name}Closed", file=output)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path)
    parser.add_argument("fallback", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--quota", type=int, default=250)
    args = parser.parse_args()
    nodes = read_tree(args.tree)
    with args.output.open("w") as out:
        print("import WideReplay\n", file=out)
        print("\n".join(line for line in args.fallback.read_text().splitlines()
                        if not line.startswith("import ")), file=out)
        print("namespace OddWeirdSubproblems\n", file=out)
        emit(nodes, next(iter(nodes)), out, args.quota)
        print("\nend OddWeirdSubproblems", file=out)
