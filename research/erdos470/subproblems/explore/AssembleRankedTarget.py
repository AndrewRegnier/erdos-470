"""Assemble the standalone six-prime theorem from the ranked replay and small roots."""

from argparse import ArgumentParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
NAMESPACE = "namespace OddWeirdSubproblems"
RANKED_OPTIONS = "set_option maxRecDepth 32000 in\nset_option maxHeartbeats 0 in\n"


def dependency_sources(*roots):
    sources = []
    seen = set()

    def visit(module):
        if module in seen:
            return
        seen.add(module)
        source = (ROOT / f"{module}.lean").read_text()
        for dependency in re.findall(r"^import (\S+)$", source, re.M):
            if (ROOT / f"{dependency}.lean").is_file():
                visit(dependency)
        sources.append(source)

    for module in roots:
        visit(module)
    return sources


def namespace_section(source, first, last):
    start = source.rindex(NAMESPACE, 0, source.index(first))
    end = source.index("end OddWeirdSubproblems", source.index(last, start))
    return source[start:end] + "end OddWeirdSubproblems\n"


def scope_ranked_options(source):
    source = re.sub(r"^set_option (maxRecDepth|maxHeartbeats) \d+$\n", "", source, flags=re.M)
    return re.sub(r"^private theorem ", RANKED_OPTIONS + "private theorem ", source, flags=re.M)


def flatten(sources, main_import):
    imports = {line for source in sources for line in source.splitlines()
               if line.startswith("import Mathlib")}
    imports.add("import Mathlib.Tactic.IntervalCases")

    header = [main_import, *sorted(imports)]
    parts = ["\n".join(line for line in source.splitlines() if not line.startswith("import ")).strip()
             for source in sources]
    return "\n".join(header) + "\n\n" + "\n\n".join(parts) + "\n"


def assemble(prior, ranked, smaller_roots=()):
    sources = dependency_sources("NineDivisor", "UnboundedRankedCertificate")
    sources.append(namespace_section(prior, "private theorem nineSmallBlock1", "theorem nineSmallComputed2"))
    if smaller_roots:
        sources.extend(scope_ranked_options(root) for root in smaller_roots)
    else:
        sources.append(namespace_section(prior, "private def oneFourBlock0", "theorem nineFourRootClosed"))
    sources.append(scope_ranked_options(ranked))
    adapter = prior[prior.rindex("\nopen OddWeirdSubproblems\n"):].replace(
        "exact nineFiveRootClosed", "exact nineFiveRankedRoot_closed"
    )
    if smaller_roots:
        for stem in ("oneFour", "oneFive", "nineFour"):
            adapter = adapter.replace(f"exact {stem}RootClosed", f"exact {stem}RankedRoot_closed")
    sources.append(adapter)
    return flatten(sources, "import FormalConjectures.ErdosProblems.«470»")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("prior", type=Path)
    parser.add_argument("ranked", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--smaller-roots", nargs=3, type=Path, default=())
    args = parser.parse_args()
    args.output.write_text(assemble(args.prior.read_text(), args.ranked.read_text(),
                                    [path.read_text() for path in args.smaller_roots]))
