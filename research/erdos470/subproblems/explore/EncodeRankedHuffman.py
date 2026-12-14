"""Replace the ranked replay's compressed numerals with direct Huffman numerals."""

from argparse import ArgumentParser
from pathlib import Path
import re

from PackLiddyHuffman import codebook, expand_lz, huffman_decode, huffman_encode


BLOCK = re.compile(
    r"(^  checkUnboundedRankedBlock_closes \([^\n]+\)\n"
    r"    \d+) (\d+) (0x[0-9a-f]+)$", re.M
)
CHECKER = "def checkUnboundedRankedBlock"
OLD_DECODER = "expandPackedTokens count (bytesFromNat count value) 0 0"
BOUNDED_BLOCK = re.compile(
    r"(^ +check(?:LastPrime|JointExponent|TwoTailBand|ThreeTailHead|SharedExponent|TailMean)Block_closes [^\n]+\n"
    r" +\d+) (\d+) (0x[0-9a-f]+)$", re.M
)
BOX = re.compile(
    r"(^private (?:theorem|def) (?:nineFiveRankedRootBlock|rb)\d+ : )"
    r"\(⟨\[((?:⟨\d+,\d+,(?:true|false)⟩,?)*)\],(\d+),(\d+)⟩ : Box\)\.Closed",
    re.M,
)
SLOT = re.compile(r"⟨(\d+),(\d+),(true|false)⟩")
BOUNDED_BOX = re.compile(
    r"(^ *private (?:theorem|def) \w+Block\d+ : )"
    r"\(⟨\[((?:⟨\d+,\d+,(?:true|false)⟩,?)*)\],(\d+),(\d+)⟩ : Box\)\.ClosedBelow", re.M
)


def compact_boxes(source):
    decoder = """private def rankedPackedSlots : ℕ → ℕ → List Slot
  | 0, _ => []
  | fuel + 1, value =>
    if value = 0 then [] else
      ⟨value % 512, (value / 512) % 32, (value / 16384) % 2 == 1⟩ ::
        rankedPackedSlots fuel (value / 32768)

private def rankedPackedBox (next remaining value : ℕ) : Box :=
  ⟨rankedPackedSlots 5 value, next, remaining⟩

"""

    def replace(match):
        value = 0
        slots = SLOT.findall(match[2])
        if len(slots) > 5:
            raise ValueError("Too many prime slots for the ranked box format")
        for index, (prime, exponent, fixed) in enumerate(slots):
            prime, exponent = int(prime), int(exponent)
            if not 0 < prime < 512 or not 0 < exponent < 32:
                raise ValueError(f"Slot ({prime}, {exponent}, {fixed}) exceeds the ranked box format")
            cell = prime + 512 * exponent + 16384 * (fixed == "true")
            value |= cell << (15 * index)
        return f"{match[1]}(rankedPackedBox {match[3]} {match[4]} {value:#x}).Closed"

    source, boxes = BOX.subn(replace, source)
    if boxes != len(BLOCK.findall(source)):
        raise ValueError("Could not pack every replay block root")
    location = source.index(CHECKER)
    return source[:location] + decoder + source[location:]


def compact_bounded_boxes(source, odd_roots=False):
    boxes = list(BOUNDED_BOX.finditer(source))
    if not boxes or len(boxes) != len(BOUNDED_BLOCK.findall(source)):
        raise ValueError("Could not identify all bounded box roots")
    cells = [SLOT.findall(box[2]) for box in boxes]
    prime_bits = max((int(p).bit_length() for slots in cells for p, _, _ in slots), default=1)
    exponent_bits = max((int(e).bit_length() for slots in cells for _, e, _ in slots), default=1)
    max_slots = max(map(len, cells))
    prime_radix = 2 ** prime_bits
    fixed_radix = 2 ** (prime_bits + exponent_bits)
    cell_radix = 2 * fixed_radix

    def replace(match):
        value = 0
        for prime, exponent, fixed in reversed(SLOT.findall(match[2])):
            if int(prime) == 0:
                raise ValueError("Cannot encode a zero-prime slot")
            value *= cell_radix
            value += int(prime) + prime_radix * int(exponent) + fixed_radix * (fixed == "true")
        head = int(match[3])
        if odd_roots:
            if head < 3 or head % 2 == 0:
                raise ValueError(f"The packed odd-root format cannot encode cutoff {head}")
            head = (head - 3) // 2
        return f"{match[1]}(boundedPackedBox {head} {match[4]} {value:#x}).ClosedBelow"

    decoder = f"""private def boundedPackedSlots : ℕ → ℕ → List Slot
  | 0, _ => []
  | fuel + 1, value =>
    if value = 0 then [] else
      ⟨value % {prime_radix}, (value / {prime_radix}) % {2 ** exponent_bits},
        (value / {fixed_radix}) % 2 == 1⟩ :: boundedPackedSlots fuel (value / {cell_radix})

private def boundedPackedBox (next remaining value : ℕ) : Box :=
  ⟨boundedPackedSlots {max_slots} value, {"2 * next + 3" if odd_roots else "next"}, remaining⟩

"""
    source = BOUNDED_BOX.sub(replace, source)
    location = source.index("def checkBoundedBlockWithPruning")
    return source[:location] + decoder + source[location:]


def compact_bounded_replay(source, odd_roots=False):
    calls = list(BOUNDED_BLOCK.finditer(source))
    if not calls:
        raise ValueError("No bounded blocks found")
    calls_start = calls[0].start()
    declaration = source.rfind("namespace OddWeirdSubproblems", 0, calls_start)
    if declaration < 0:
        raise ValueError("Could not locate the bounded block namespace")
    insertion = source.index("\n", declaration) + 1
    before, replay = source[:insertion], source[insertion:]
    names = re.findall(r"^ *private (?:theorem|def) (\w+Block\d+) :", replay, re.M)
    if len(names) != len(calls):
        raise ValueError("Expected each bounded block to have a unique name")
    aliases = {name: f"sc{i}" for i, name in enumerate(names)}
    replay = re.sub(r"\b\w+Block\d+\b", lambda m: aliases.get(m[0], m[0]), replay)
    application = re.compile(
        r"^(?P<indent> +)(?P<checker>check(?:SharedExponent|TailMean)Block_closes)"
        r" (?P<fallback>\(\w+ \(10 \^ 21\)\))", re.M)
    used = [(m["checker"], m["fallback"]) for m in application.finditer(replay)]
    if len(used) != len(calls):
        raise ValueError("Expected a shared exponent or tail mean replay")
    check_aliases = {}
    helpers = ["\nprivate abbrev SC (b : Box) : Prop := b.ClosedBelow (10 ^ 21)\n\n"]
    for checker, fallback in dict.fromkeys(used):
        alias = "sc" if not check_aliases else f"scRule{len(check_aliases)}"
        check_aliases[checker, fallback] = alias
        pruning = f"sharedExponentPruning {fallback}"
        if checker == "checkTailMeanBlock_closes":
            pruning = f"tailMeanPruning ({pruning})"
        if odd_roots:
            helpers.append(f"""private theorem {alias} {{a r v : ℕ}} {{cuts : List Box}}
    (hcuts : ClosedBelowCuts (10 ^ 21) cuts) (fuel count value : ℕ)
    (hc : checkBoundedBlockWithPruning fangOddSplit true (10 ^ 21)
        ({pruning}) fuel (boundedPackedBox a r v) cuts count value = true) :
    SC (boundedPackedBox a r v) :=
  {checker} {fallback} hcuts fuel count value
    (by change 1 < 2 * a + 3; omega)
    (by change Odd (2 * a + 3); exact ⟨a + 1, by omega⟩) hc

""")
        else:
            helpers.append(f"""private theorem {alias} {{b : Box}} {{cuts : List Box}} (hcuts : ClosedBelowCuts (10 ^ 21) cuts)
    (fuel count value : ℕ) (hlo : 1 < b.next) (hodd : Odd b.next)
    (hc : checkBoundedBlockWithPruning fangOddSplit true (10 ^ 21)
        ({pruning}) fuel b cuts count value = true) :
    SC b :=
  {checker} {fallback} hcuts fuel count value hlo hodd hc

""")
    replay = application.sub(lambda m: m["indent"] + check_aliases[m["checker"], m["fallback"]], replay)
    replay = re.sub(r": +\(boundedPackedBox ([^\n]+)\)\.ClosedBelow \(10 \^ 21\)",
                    r": SC (boundedPackedBox \1)", replay)
    if odd_roots:
        replay, removed = re.subn(r"^( +)\(by decide\) ⟨\d+, rfl⟩ (\(by decide \+kernel\))$",
                                  r"\1\2", replay, flags=re.M)
        if removed != len(calls):
            raise ValueError("Expected one positivity and oddness proof per block")
    return before + "".join(helpers) + replay


def encode(source, decoder, bounded=False):
    checker_name = "checkBoundedBlockWithPruning" if bounded else "checkUnboundedRankedBlock"
    pattern = BOUNDED_BLOCK if bounded else BLOCK
    blocks = list(pattern.finditer(source))
    if not blocks:
        raise ValueError("No replay blocks found")
    raw = [expand_lz(int(m[3], 16).to_bytes(int(m[2]), "little")) for m in blocks]
    codes, table = codebook(raw)
    spill = table["spill"]
    book = (
        f"private def rankedBook : HuffmanBook :=\n"
        f"  ⟨{table['primary']}, {spill['index']}, {spill['lookahead']}, {spill['entries']}⟩\n\n"
    )
    kernel_code = decoder[decoder.index("structure HuffmanBook"):decoder.rindex(
        "end OddWeirdSubproblems"
    )]
    declaration = f"def {checker_name}"
    if source.count(declaration) != 1:
        raise ValueError(f"Cannot locate {checker_name}")
    start = source.index(declaration)
    stop = source.index(f"theorem {checker_name}_closes", start)
    checker = source[start:stop]
    if checker.count(OLD_DECODER) != 1:
        raise ValueError("Cannot locate the checker decoder")
    checker = checker.replace(OLD_DECODER, "decodeHuffman rankedBook count value")
    source = source[:start] + kernel_code + book + checker + source[stop:]

    encoded = [huffman_encode(data, codes) for data in raw]
    for packed, data in zip(encoded, raw):
        if huffman_decode(packed, len(data), table, use_spill=True) != data:
            raise ValueError("Huffman round trip failed")
    replacements = iter(zip(raw, encoded))

    def replace(match):
        data, packed = next(replacements)
        return f"{match[1]} {len(data)} {int.from_bytes(packed, 'little'):#x}"

    result, count = pattern.subn(replace, source)
    assert count == len(blocks)
    return result, count, sum(map(len, raw)), sum(map(len, encoded))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--compact-boxes", action="store_true")
    parser.add_argument("--bounded", action="store_true")
    parser.add_argument("--compact-shared-replay", action="store_true")
    parser.add_argument("--compact-odd-roots", action="store_true")
    args = parser.parse_args()
    if args.compact_shared_replay and not (args.bounded and args.compact_boxes):
        parser.error("--compact-shared-replay requires --bounded and --compact-boxes")
    if args.compact_odd_roots and not args.compact_shared_replay:
        parser.error("--compact-odd-roots requires --compact-shared-replay")
    decoder = Path(__file__).resolve().parents[1] / "HuffmanReplay.lean"
    source = args.source.read_text()
    if args.compact_boxes:
        source = compact_bounded_boxes(source, args.compact_odd_roots) if args.bounded else compact_boxes(source)
    result, blocks, raw, encoded = encode(source, decoder.read_text(), args.bounded)
    if args.compact_shared_replay:
        result = compact_bounded_replay(result, args.compact_odd_roots)
    args.output.write_text(result)
    print(f"{blocks} blocks, {raw:,} raw bytes, {encoded:,} packed bytes, "
          f"{len(result.encode()):,} Lean file bytes")
