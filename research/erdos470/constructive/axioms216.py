"""Generate and validate a joint import audit for the flat Run 216 source list."""
import re
import sys
from pathlib import Path


def declarations(modules):
    names = []
    for file in modules:
        src = Path(file).read_text()
        if re.search(r"\b(sorry|sorryAx|admit|axiom|native_decide|unsafe)\b", src):
            raise ValueError(f"Review needed in {file}")
        ns = None
        for line in src.splitlines():
            # These sources use a single namespace at a time. Reject a new layout.
            if line.startswith("namespace "):
                if ns:
                    raise ValueError(f"Unexpected namespace nesting in {file}")
                ns = line.split()[1]
            if line == f"end {ns}":
                ns = None
            match = re.match(r"^(?:theorem|lemma) ([\w.]+)", line)
            if match:
                if not ns:
                    raise ValueError(f"Unqualified declaration in {file}")
                names.append(f"{ns}.{match[1]}")
    if len(set(names)) != len(names):
        raise ValueError("Duplicate declaration")
    return names


operation, *files = sys.argv[1:]
names = declarations(files)
if operation == "generate":
    for file in files:
        print("import", Path(file).stem)
    for name in names:
        print("#print axioms", name)
elif operation == "check":
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    seen = set()
    for line in sys.stdin:
        m = re.search(r"'([^']+)' depends on axioms: \[([^]]*)\]", line)
        if m:
            bad = set(m[2].split(", ")) - allowed
            if bad:
                raise ValueError((m[1], bad))
            seen.add(m[1])
        m = re.search(r"'([^']+)' does not depend on any axioms", line)
        if m:
            seen.add(m[1])
    if seen != set(names):
        raise ValueError((set(names) - seen, seen - set(names)))
    print(f"Verified {len(names)} theorem/lemma declarations across {len(files)} modules")
else:
    raise ValueError(operation)
