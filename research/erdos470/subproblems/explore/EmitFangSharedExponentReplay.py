"""Emit Lean blocks for a Fang trace pruned by the shared exponent budget."""

from argparse import ArgumentParser
from io import StringIO
from pathlib import Path

import GenerateFangThreeFourteenBlocks as blocks
from GenerateFangThreeFourteen import parse_initial_box


def emit(trace, output, root, name, quota, index, use_bands, use_groups=False, use_mean=False,
         guided_witnesses=False):
    old_encode = blocks.encode_event

    def encode(event, payload, *args):
        kind = event["kind"]
        if kind == "shared exponent budget":
            payload.extend((132, 0))
        elif kind == "two tail" and (use_bands or use_groups):
            payload.extend((130, 0))
            for parameter in event["twoTail"]:
                blocks.put_nat(payload, parameter)
        elif kind == "three tail" and use_groups:
            payload.extend((131, 0))
            hints = event["threeTail"]
            blocks.put_nat(payload, len(hints))
            for high, tail, gap, modulus in hints:
                blocks.put_nat(payload, high)
                if high:
                    for parameter in (tail, gap, modulus):
                        blocks.put_nat(payload, parameter)
        elif kind == "old decrement tail mean" and use_mean:
            payload.extend((133, 0))
            for parameter in event["tailMean"]:
                blocks.put_nat(payload, parameter)
        else:
            old_encode(event, payload, *args)

    proof = StringIO()
    blocks.encode_event = encode
    try:
        blocks.emit(trace, proof, quota, index, 5, 11, fast=True, initial_box=root,
                    theorem_name=name, prefix_bulk=True, rank_witnesses=True,
                    guided_witnesses=guided_witnesses, parity=True, last_prime=True,
                    joint_exponent=True)
    finally:
        blocks.encode_event = old_encode
    imports = "import FangSharedExponentReplay"
    fallback = "jointExponentPruning"
    if use_groups:
        imports += "\nimport ThreeTailHeadReplay"
        fallback = "threeTailHeadPruning"
    elif use_bands:
        imports += "\nimport TwoTailBandReplay"
        fallback = "twoTailPruning"
    checker = "checkSharedExponentBlock_closes"
    if use_mean:
        imports += "\nimport FangTailMeanReplay"
        checker = "checkTailMeanBlock_closes"
    output.write_text(proof.getvalue()
                      .replace("import FangJointExponentReplay", imports)
                      .replace("checkJointExponentBlock_closes (B := 10 ^ 21)",
                               f"{checker} ({fallback} (10 ^ 21))"))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--root", type=parse_initial_box, required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--quota", type=int, default=72)
    parser.add_argument("--index", type=Path)
    parser.add_argument("--two-tail", action="store_true")
    parser.add_argument("--three-tail", action="store_true")
    parser.add_argument("--tail-mean", action="store_true")
    parser.add_argument("--guided-witnesses", action="store_true")
    args = parser.parse_args()
    emit(args.trace, args.output, args.root, args.name, args.quota, args.index,
         args.two_tail, args.three_tail, args.tail_mean, args.guided_witnesses)
