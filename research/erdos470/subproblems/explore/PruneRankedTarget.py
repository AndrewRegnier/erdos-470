"""Prune unreachable declarations in a flattened Lean certificate source.

This is a conservative source transformation for the generated single-file
target. The pruned source still needs to pass Lean and the official checker.
"""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path


DECLARATION = re.compile(
    r"^(?:(?:private|protected|noncomputable|scoped)\s+)*"
    r"(?:def|abbrev|theorem|lemma|class|structure|inductive|instance|example)\b"
    r"(?:\s+([^\s:{\[(]+))?"
)
COMMAND = re.compile(
    r"^(?:namespace|section|end|open|export|import|universe|variable|local|mutual|"
    r"#\w+|set_option)\b"
)
IDENTIFIER = re.compile(r"(?:[^\W\d]|_)[\w']*(?:\.(?:[^\W\d]|_)[\w']*)*")
EMPTY_NAMESPACE = re.compile(
    r"^namespace ([^\n]+)\n\s*(?:open\s+[^\n]+\n\s*)*end \1\n", re.M
)


def strip_comments(source: str) -> str:
    """Keep newlines and token boundaries while removing nested comments."""
    output = []
    depth = 0
    position = 0
    while position < len(source):
        if depth == 0 and source.startswith("--", position):
            next_line = source.find("\n", position)
            position = len(source) if next_line < 0 else next_line
        elif source.startswith("/-", position):
            if depth == 0:
                output.append(" ")
            depth += 1
            position += 2
        elif depth and source.startswith("-/", position):
            depth -= 1
            position += 2
        else:
            if depth == 0 or source[position] == "\n":
                output.append(source[position])
            position += 1
    if depth:
        raise ValueError("unterminated block comment")
    return "".join(output)


def tidy(source: str) -> str:
    source = "\n".join(line.rstrip() for line in source.splitlines()) + "\n"
    while (shorter := EMPTY_NAMESPACE.sub("", source)) != source:
        source = shorter
    return re.sub(r"\n(?:[ \t]*\n){2,}", "\n\n", source)


def is_declaration_prefix(body: str) -> bool:
    text = body.strip()
    return (text.startswith("set_option ") and text.endswith(" in")) or text.startswith("@[")


def split_commands(source: str) -> list[tuple[str | None, str]]:
    """Split column-zero commands and attach scoped options to declarations."""
    lines = source.splitlines(keepends=True)
    starts = []
    for index, line in enumerate(lines):
        declaration = DECLARATION.match(line)
        if declaration or COMMAND.match(line) or line.startswith("@["):
            starts.append((index, declaration[1] if declaration else None))

    commands = []
    if starts and starts[0][0]:
        commands.append((None, "".join(lines[:starts[0][0]])))
    for index, (start, name) in enumerate(starts):
        stop = starts[index + 1][0] if index + 1 < len(starts) else len(lines)
        body = "".join(lines[start:stop])
        if name:
            prefixes = []
            while commands and is_declaration_prefix(commands[-1][1]):
                prefixes.append(commands.pop()[1])
            body = "".join(reversed(prefixes)) + body
        commands.append((name, body))
    return commands


def reference_keys(token: str) -> set[str]:
    # Dotted notation can refer to a generated recursor or an inferred method.
    parts = token.split(".")
    keys = {token, *parts}
    for split in range(1, len(parts)):
        keys.add(".".join(parts[:split]))
        keys.add(".".join(parts[split:]))
    return keys


def reachable(commands: list[tuple[str | None, str]], roots: list[str]) -> set[int]:
    positions = defaultdict(set)
    retained = set()
    for index, (name, body) in enumerate(commands):
        if name is not None:
            positions[name].add(index)
            positions[name.split(".")[-1]].add(index)
        if name is None or re.search(r"^instance\b|^@\[", body, re.M):
            retained.add(index)

    for root in roots:
        if root not in positions:
            raise ValueError(f"no declaration named {root}")
        retained.update(positions[root])

    pending = list(retained)
    while pending:
        _, body = commands[pending.pop()]
        for token in IDENTIFIER.findall(body):
            for key in reference_keys(token):
                for index in positions.get(key, ()):
                    if index not in retained:
                        retained.add(index)
                        pending.append(index)
    return retained


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--root", action="append", help="Declaration root, defaults to OMA.solution")
    parser.add_argument("--keep", type=Path, help="File of whitespace-separated extra declaration names")
    args = parser.parse_args()

    roots = args.root or ["OMA.solution"]
    if args.keep:
        roots += args.keep.read_text().split()

    original = args.source.read_text()
    source = tidy(strip_comments(original))
    commands = split_commands(source)
    retained = reachable(commands, roots)
    pruned = tidy("".join(body for index, (_, body) in enumerate(commands) if index in retained))
    removed = sorted(
        ((len(body.encode()), name) for index, (name, body) in enumerate(commands) if index not in retained),
        reverse=True,
    )
    args.output.write_text(pruned)
    args.output.with_suffix(".removed").write_text(
        "".join(f"{size} {name}\n" for size, name in removed)
    )
    print(f"{len(original.encode()):,} → {len(pruned.encode()):,} bytes")
    print(f"Removed {len(removed)} declarations, including {sum(size for size, _ in removed):,} bytes")


if __name__ == "__main__":
    main()
