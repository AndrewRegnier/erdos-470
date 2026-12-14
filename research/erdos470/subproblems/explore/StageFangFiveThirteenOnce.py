"""Stage the support-thirteen exponent-one reductions and replay subtrees."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re

from AssembleRankedTarget import scope_ranked_options
from GenerateFangThreeFourteen import parse_initial_box
from GenerateFangThreeFourteenBlocks import emit, walk
from PruneRankedTarget import reachable, split_commands, strip_comments, tidy


REDUCTION = "Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.H2.R1"
PRIMES = (7, 11, 13, 17, 19, 23, 29, 31)
GROUPS = (
    (
        ((7, 11, -13, 17, 19, 23, 29, 31),),
        ((7, 11, -13, -17), (7, 11, -13, 17, -19), (7, 11, -13, 17, 19, -23),
         (7, 11, -13, 17, 19, 23, -29), (7, 11, -13, 17, 19, 23, 29, -31)),
        ((-7,), (7, -11)),
    ),
    (
        ((7, 11, 13, -17, -19), (7, 11, 13, -17, 19, -23, -29),
         (7, 11, 13, -17, 19, -23, 29, -31)),
        ((7, 11, 13, -17, 19, -23, 29, 31),),
        ((7, 11, 13, -17, 19, 23, -29), (7, 11, 13, -17, 19, 23, 29, -31)),
        ((7, 11, 13, -17, 19, 23, 29, 31),),
    ),
    (
        ((7, 11, 13, 17, -19, -23),),
        ((7, 11, 13, 17, -19, 23, -29),),
        ((7, 11, 13, 17, -19, 23, 29, -31),),
        ((7, 11, 13, 17, -19, 23, 29, 31),),
    ),
    (
        ((7, 11, 13, 17, 19, 23, -29, -31),),
        ((7, 11, 13, 17, 19, -23, -29),),
        ((7, 11, 13, 17, 19, -23, 29, -31),),
        ((7, 11, 13, 17, 19, 23, 29), (7, 11, 13, 17, 19, 23, -29, 31),
         (7, 11, 13, 17, 19, -23, 29, 31)),
    ),
)


def root_of(path):
    if tuple(map(abs, path)) != PRIMES[:len(path)]:
        raise ValueError(f"Not an initial sequence of prime decisions: {path}")
    slots = ["5,1,1", *(f"{p},1,0" for p in path if p > 0)]
    return f"{abs(path[-1]) + 2};{13 - len(slots)};{':'.join(slots)}"


def predicate(paths):
    alternatives = [
        " ∧ ".join(f"{p} ∣ n" if p > 0 else f"¬ {-p} ∣ n" for p in path)
        for path in paths
    ]
    return "(" + " ∨\n     ".join(alternatives) + ")"


def module_name(identifier):
    return "R_" + identifier.replace(".", "_")


def reduction(group, leaves):
    parent = module_name(REDUCTION)
    name = module_name(f"{REDUCTION}.H{group}.R1")
    lines = [f"import OMAReductions.{parent}", "",
             "/-! Split by divisibility by the remaining small primes. -/", "",
             f"namespace OMA.{name}", ""]
    for index, paths in enumerate(leaves, 1):
        lines.extend([
            f"def H{index} : Prop :=",
            "  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →",
            "    ¬ 3 ∣ n → n.primeFactors.card = 13 → n.factorization 5 ≤ 1 →",
            f"    {predicate(paths)} → n.Pseudoperfect",
            "",
        ])
    names = [f"H{i}" for i in range(1, len(leaves) + 1)]
    handlers = [name.lower() for name in names]
    cases = [f"hs{i}" for i in range(1, len(leaves) + 1)]
    lines.extend([
        "set_option maxHeartbeats 1000000 in",
        f"theorem main : {' → '.join(names)} → OMA.{parent}.H{group} := by",
        f"  intro {' '.join(handlers)} n hn ho ha hp h3nd hc he hgroup",
        "  have hsplit : " + " ∨\n      ".join(map(predicate, leaves)) + " := by",
        f"    clear {' '.join(handlers)} hn ho ha hp h3nd hc he",
        "    tauto",
        f"  rcases hsplit with {' | '.join(cases)}",
        *(f"  · exact {handler} n hn ho ha hp h3nd hc he {case}"
          for handler, case in zip(handlers, cases)),
        "",
        f"end OMA.{name}",
        "",
    ])
    return "\n".join(lines)


def component_name(group, leaf, component):
    return f"FangFiveThirteenOnce{group}{leaf}Part{component}"


def solution(group, leaf, paths):
    name = module_name(f"{REDUCTION}.H{group}.R1")
    lines = [
        "open OddWeirdSubproblems", "",
        f"theorem OMA.solution : OMA.{name}.H{leaf} := by",
        "  intro n hn ho ha hp h3 hc he hdiv",
        "  have d5 : 5 ∣ n := (smallOddAbundant_has_three_or_five hn ho ha).resolve_left h3",
        "  have h5pos := Nat.Prime.factorization_pos_of_dvd (by decide : Nat.Prime 5) ho.pos.ne' d5",
        "  have h5 : n.factorization 5 = 1 := Nat.le_antisymm he h5pos",
    ]
    if len(paths) > 1:
        lines.append("  rcases hdiv with " + " | ".join(f"h{i}" for i in range(1, len(paths) + 1)))
    for part, path in enumerate(paths, 1):
        indent = "  " if len(paths) == 1 else "    "
        hypothesis = "hdiv" if len(paths) == 1 else f"h{part}"
        terms = [f"d{p}" if p > 0 else f"nd{-p}" for p in path]
        pattern = terms[0] if len(terms) == 1 else "⟨" + ", ".join(terms) + "⟩"
        if len(terms) == 1:
            lines.append(f"  · have {pattern} := {hypothesis}" if len(paths) > 1 else
                         f"  have {pattern} := {hypothesis}")
        elif len(paths) > 1:
            lines.append(f"  · rcases {hypothesis} with {pattern}")
        else:
            lines.append(f"  rcases {hypothesis} with {pattern}")
        primes = ", ".join(str(p) for p in path if p > 0)
        decisions = ", ".join(["d5", *terms])
        root = f"{component_name(group, leaf, part)}_closed"
        lines.extend(indent + line for line in [
            f"refine pseudoperfect_of_fangFiveSupportPrefix (ps := [{primes}])",
            f"  {root} hn ho ha hp h5 (by decide) hc (by decide) ?_",
            "apply fangFiveSupportPrefix_of_divisibility ho h3 (by decide) (by decide)",
            "intro p hm hlt",
            "simp only [List.mem_cons, List.not_mem_nil, or_false] at hm",
            "rcases hm with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>",
            f"  norm_num at hlt <;> simp [{decisions}]",
        ])
    return "\n".join(lines) + "\n"


def assemble_leaf(prefix, group, leaf, paths, desk, artifacts):
    step = f"{REDUCTION}.H{group}.R1"
    prefix = re.sub(r"^import FormalConjectures[^\n]+",
                    f"import OMAReductions.{module_name(step)}", prefix, count=1, flags=re.M)
    helper = Path(__file__).with_name("FangFiveSupportPrefix.lean").read_text()
    sources = [prefix, helper[helper.index("namespace OddWeirdSubproblems"):]]
    for part in range(1, len(paths) + 1):
        code = (artifacts / f"{component_name(group, leaf, part)}.lean").read_text()
        sources.append(scope_ranked_options(code[code.index("namespace OddWeirdSubproblems"):]))
    sources.append(solution(group, leaf, paths))
    commands = split_commands(tidy(strip_comments("\n".join(sources))))
    retained = reachable(commands, ["OMA.solution"])
    content = tidy("".join(body for index, (_, body) in enumerate(commands) if index in retained))
    output = desk / "proofs" / f"{step}.H{leaf}.lean"
    output.write_text(content)
    print(f"{output.name}: {len(content.encode()):,} bytes")


def stage(trace, desk, artifacts, quota, prefix=None):
    with trace.open() as source:
        events = {row["box"]: row for row in map(json.loads, source)}
    root = "7;12;5,1,1"
    main = Path(__file__).with_name("FangFiveThirteenOnceReduction.lean")
    (desk / "reductions" / f"{REDUCTION}.lean").write_text(main.read_text())
    artifacts.mkdir(parents=True, exist_ok=True)
    covered = set()
    for group, leaves in enumerate(GROUPS, 1):
        (desk / "reductions" / f"{REDUCTION}.H{group}.R1.lean").write_text(reduction(group, leaves))
        for leaf, paths in enumerate(leaves, 1):
            for component, path in enumerate(paths, 1):
                box = root_of(path)
                stem = component_name(group, leaf, component)
                subtree = [node for node, _, _ in walk(events, box, set())]
                if covered.intersection(subtree):
                    raise ValueError(f"Overlapping component: {stem}")
                covered.update(subtree)
                trace_path = artifacts / f"{stem}.jsonl"
                with trace_path.open("w") as output:
                    for node in subtree:
                        print(json.dumps(events[node], separators=(",", ":")), file=output)
                with (artifacts / f"{stem}.lean").open("w") as output:
                    emit(trace_path, output, quota, artifacts / f"{stem}.index.json", 5, 13,
                         initial_box=parse_initial_box(box), theorem_name=f"{stem}_closed",
                         fast=True, prefix_bulk=True, rank_witnesses=True, parity=True, last_prime=True)
            if prefix is not None:
                assemble_leaf(prefix, group, leaf, paths, desk, artifacts)
    for box, _, cut in walk(events, root, covered):
        if not cut and events[box]["kind"] not in ("prime", "composite jump"):
            raise ValueError(f"Partition left a non-prime decision uncovered: {box}")
    print(f"{len(covered):,} replay states and {len(events) - len(covered):,} prime and composite decisions")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("desk", type=Path)
    parser.add_argument("artifacts", type=Path)
    parser.add_argument("--quota", type=int, default=128)
    parser.add_argument("--standalone-prefix", type=Path,
                        help="Lean source containing the flattened last-prime checker and Fang root adapters")
    args = parser.parse_args()
    prefix = args.standalone_prefix.read_text() if args.standalone_prefix else None
    stage(args.trace, args.desk, args.artifacts, args.quota, prefix)
