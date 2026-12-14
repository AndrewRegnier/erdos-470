import FangIntegration
import FangPruning

open OddWeirdSubproblems

/-- Count initial boxes and primitive leaves without attempting subset witnesses.
This uses the strict cutoff, ranked slot limit and abundant-divisor pruning. -/
def countBoxes (B : ℕ) (p r : ℕ) (limit : ℕ) : IO Unit := do
  let mut visited := 0
  let mut leaves := 0
  let mut stack : List Box := [⟨[⟨p, 1, false⟩], p + 2, r⟩]
  while let b :: tail := stack do
    stack := tail
    if visited = limit then break
    visited := visited + 1
    if B ≤ number b.minimum * tailMinimum b.next b.remaining then continue
    if b.upperNum ≤ 2 * b.upperDen then continue
    if 2 * number b.minimum ≤ divisorSum b.minimum then
      if b.remaining = 0 && 2 * number b.minimum < divisorSum b.minimum &&
        !(List.range b.slots.length).any (decrementOk b.minimum) then
        leaves := leaves + 1
      continue
    match (chooseSlot b).bind (fun i => b.slots[i]?.map (fun s => (i, s))) with
    | some (i, s) =>
      stack := {b with slots := b.slots.set i {s with fixed := true}} ::
        {b with slots := b.slots.set i {s with exponent := s.exponent + 1}} :: stack
    | none =>
      match b.remaining with
      | 0 => throw (IO.userError "Unresolved fixed box")
      | r + 1 =>
        stack := (⟨b.slots, b.next + 2, r + 1⟩ : Box) :: stack
        if b.next.minFac = b.next then
          stack := ⟨b.slots ++ [⟨b.next, 1, false⟩], b.next + 2, r⟩ :: stack
  IO.println s!"p={p} r={r} B={B} visited={visited} leaves={leaves} pending={stack.length}"

def main (args : List String) : IO Unit := do
  let B := (args[0]?.getD "100000000").toNat!
  let limit := (args[1]?.getD "1000000").toNat!
  for p in [3, 5] do
    for r in [5, 6, 7, 8] do
      countBoxes B p r limit
