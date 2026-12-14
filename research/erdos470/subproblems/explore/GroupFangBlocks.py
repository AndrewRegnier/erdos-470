"""Group adjacent standalone Fang certificates under shared scoped options."""

from argparse import ArgumentParser
from pathlib import Path
import re
from textwrap import indent

from AssembleRankedTarget import RANKED_OPTIONS


BLOCK = re.compile(
    RANKED_OPTIONS
    + r"(private theorem \w+Block\d+ : [^\n]+\n"
    + r"  check(?:(?:LastPrime|JointExponent|ParityBounded|TwoTailBand|ThreeTailHead|SharedExponent|TailMean)"
    + r"Block|BoundedBlockWith)_closes [^\n]+\n"
    + r"    [^\n]+\n"
    + r"    \(by decide\) [^\n]+ \(by decide \+kernel\)\n)\n"
)


def group_blocks(source, batch):
    matches = list(BLOCK.finditer(source))
    if not matches:
        raise ValueError("No standalone Fang replay blocks found")
    replacements = []
    group = [matches[0]]
    for match in matches[1:]:
        if len(group) == batch or group[-1].end() != match.start():
            replacements.append(group)
            group = []
        group.append(match)
    replacements.append(group)

    result = []
    cursor = 0
    for group in replacements:
        result.append(source[cursor:group[0].start()])
        if len(group) == 1:
            result.append(group[0][0])
        else:
            payload = "\n".join(indent(match[1], "  ") for match in group)
            result.append(RANKED_OPTIONS + "mutual\n" + payload + "end\n\n")
        cursor = group[-1].end()
    result.append(source[cursor:])
    return "".join(result), len(matches), len(replacements)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--batch", type=int, default=8)
    args = parser.parse_args()
    if args.batch < 1:
        parser.error("--batch must be positive")
    text, blocks, groups = group_blocks(args.source.read_text(), args.batch)
    args.output.write_text(text)
    print(f"{blocks} blocks in {groups} groups, {len(text.encode()):,} bytes")
