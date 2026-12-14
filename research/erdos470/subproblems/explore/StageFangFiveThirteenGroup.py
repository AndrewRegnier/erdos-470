"""Assemble one support-thirteen prime-prefix group as a standalone proof."""

from argparse import ArgumentParser
from pathlib import Path
import re

from AssembleRankedTarget import scope_ranked_options
from GenerateFangThreeFourteen import parse_initial_box
from GenerateFangThreeFourteenBlocks import emit
from GroupFangBlocks import group_blocks
from PruneRankedTarget import reachable, split_commands, strip_comments, tidy
from StageFangFiveThirteenOnce import GROUPS, REDUCTION, component_name, module_name, reduction, root_of, solution


MARKER = "namespace OddWeirdSubproblems"


def assemble(prefix, artifacts, stage, group, quota):
    leaves = GROUPS[group - 1]
    parent = module_name(REDUCTION)
    header = re.sub(r"^import FormalConjectures[^\n]+", f"import OMAReductions.{parent}",
                    prefix, count=1, flags=re.M)
    helper = Path(__file__).with_name("FangFiveSupportPrefix.lean").read_text()
    sources = [header, helper[helper.index(MARKER):]]
    for leaf, paths in enumerate(leaves, 1):
        for component, path in enumerate(paths, 1):
            stem = component_name(group, leaf, component)
            source = artifacts / f"{stem}.jsonl"
            target = stage / f"{stem}.lean"
            with target.open("w") as output:
                emit(source, output, quota, stage / f"{stem}.index.json", 5, 13,
                     initial_box=parse_initial_box(root_of(path)),
                     theorem_name=f"{stem}_closed", fast=True, prefix_bulk=True,
                     rank_witnesses=True, parity=True, last_prime=True)
            code = target.read_text()
            sources.append(scope_ranked_options(code[code.index(MARKER):]))

    combine = reduction(group, leaves)
    sources.append(combine[combine.index("namespace OMA."):])
    names = []
    for leaf, paths in enumerate(leaves, 1):
        name = f"fangFiveThirteenGroup{group}Leaf{leaf}"
        sources.append(solution(group, leaf, paths).replace(
            "theorem OMA.solution", f"private theorem {name}", 1))
        names.append(name)
    smaller = module_name(f"{REDUCTION}.H{group}.R1")
    sources.append(f"""
theorem OMA.solution : OMA.{parent}.H{group} :=
  OMA.{smaller}.main {' '.join(names)}
""")
    commands = split_commands(tidy(strip_comments("\n".join(sources))))
    retained = reachable(commands, ["OMA.solution"])
    text = tidy("".join(body for index, (_, body) in enumerate(commands) if index in retained))
    text, blocks, groups = group_blocks(text, 8)
    proof = stage / "proofs" / f"{REDUCTION}.H{group}.lean"
    proof.parent.mkdir(parents=True, exist_ok=True)
    proof.write_text(text)
    print(f"{proof.name}: {len(text.encode()):,} bytes, {blocks} blocks in {groups} groups")


if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("prefix", type=Path)
    ap.add_argument("artifacts", type=Path)
    ap.add_argument("stage", type=Path)
    ap.add_argument("group", choices=range(1, len(GROUPS) + 1), type=int)
    ap.add_argument("--quota", default=72, type=int)
    args = ap.parse_args()
    if args.quota < 1:
        ap.error("--quota must be positive")
    args.stage.mkdir(parents=True, exist_ok=True)
    assemble(args.prefix.read_text(), args.artifacts, args.stage, args.group, args.quota)
