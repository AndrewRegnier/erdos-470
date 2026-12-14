"""Emit Lean subtree certificates and explicit excess witnesses for 3 exactly once."""

from argparse import ArgumentParser
import sys

from LiddyRiedl import Factor, State, excess_witness, visit


def slot(factor):
    exponent = 0
    power = factor.power
    while power > 1:
        power, remainder = divmod(power, factor.prime)
        assert remainder == 0
        exponent += 1
    fixed = 'false' if factor.open else 'true'
    return f'⟨{factor.prime}, {exponent}, {fixed}⟩'


def box(state):
    slots = ', '.join(map(slot, state.factors))
    return f'(⟨[{slots}], {state.least}, {state.remaining}⟩ : Box)'


def write(output, limit, *, roots=None, label_prefix="threeOnce", prove_excess=excess_witness):
    if roots is None:
        roots = [State(7, r, (Factor(3, 3, 4, False), Factor(5, 5, 6, True))) for r in range(4)]
    print('import SearchReplay\n\nnamespace OddWeirdSubproblems\n', file=output)
    sys.setrecursionlimit(20_000)
    counter = 0

    def emit(state):
        nonlocal counter
        stack = [(state, 1)]
        leaves = []
        cuts = []
        height = 1
        for _ in range(limit):
            if not stack:
                break
            current, depth = stack.pop()
            height = max(height, depth)
            children, candidate = visit(current)
            if candidate is not None:
                n, sigma, factors = candidate
                ds = prove_excess(factors, sigma - 2 * n)
                leaves.append((n, list(ds)))
            stack.extend((child, depth + 1) for child in children)
        for child, depth in stack:
            cuts.append(child)
            height = max(height, depth)
        subproofs = [(child, emit(child)) for child in cuts]
        counter += 1
        label = f'{label_prefix}Block{counter}'
        if leaves:
            print(f'private def {label}Rows : List (Nat × List Nat) := [', file=output)
            for n, ds in leaves:
                print(f'    ({n}, {ds}),', file=output)
            print(']\n', file=output)
            lookup = f'(fun n => ({label}Rows.lookup n).getD [])'
        else:
            lookup = '(fun _ => [])'
        if subproofs:
            names = []
            for i, (child, proof) in enumerate(subproofs):
                name = f'{label}Cut{i}'
                print(f'private def {name} : Box := {box(child)}', file=output)
                names.append(name)
            cut_one = ' || '.join(f'boxEqual b {name}' for name in names)
            print(f'private theorem {label} : {box(state)}.Closed := by', file=output)
            print(f'  apply replayWithCuts_closes (witness := {lookup}) '
                  f'(cut := fun b => {cut_one}) (fuel := {height})', file=output)
            print('  · intro b hb', file=output)
            simp_lemmas = 'boxEqual_iff_eq' if len(subproofs) == 1 else 'Bool.or_eq_true, boxEqual_iff_eq'
            print(f'    simp only [{simp_lemmas}] at hb', file=output)
            if len(subproofs) == 1:
                print('    subst b', file=output)
                print(f'    exact {subproofs[0][1]}', file=output)
            else:
                cases = 'rfl'
                for _ in subproofs[1:]:
                    cases = f'({cases} | rfl)'
                print(f'    rcases hb with {cases}', file=output)
                for _, proof in subproofs:
                    print(f'    · exact {proof}', file=output)
        else:
            print(f'private theorem {label} : {box(state)}.Closed := by', file=output)
            print(f'  apply replay_closes (witness := {lookup}) (fuel := {height})', file=output)
        print(f'  · exact (show 1 < {state.least} by decide)', file=output)
        print(f'  · exact ⟨{state.least // 2}, rfl⟩', file=output)
        print('  · decide +kernel\n', file=output)
        return label

    for r, root in enumerate(roots):
        label = emit(root)
        print(f'theorem {label_prefix}Computed{r} : {box(root)}.Closed :=\n  {label}\n',
              file=output)
    print('end OddWeirdSubproblems', file=output)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('output')
    parser.add_argument('--limit', type=int, default=150)
    args = parser.parse_args()
    with open(args.output, 'w') as file:
        write(file, args.limit)
