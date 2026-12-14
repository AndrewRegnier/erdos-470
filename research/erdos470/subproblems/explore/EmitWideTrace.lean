import WideReplay
import BulkFallback

open OddWeirdSubproblems

set_option maxRecDepth 4000
set_option maxHeartbeats 0

def slotString (s : Slot) : String :=
  s!"{s.prime}^{s.exponent}{if s.fixed then "!" else ""}"

def boxString (b : Box) : String :=
  s!"{b.next}/{b.remaining}: {(b.slots.map slotString).toString}"

def wideStepDebug (b : Box) : Except String (List Box) :=
  if 2 * number b.minimum ≤ divisorSum b.minimum then
    if minimumAutoOk fallbackWitness b then .ok []
    else .error s!"leaf {number b.minimum} excess {divisorSum b.minimum - 2*number b.minimum}"
  else if b.upperNum ≤ 2 * b.upperDen then .ok []
  else if 0 < b.remaining && b.next < nextThreshold b then
    if b.remaining = 1 && !closeSweepOk fallbackWitness b.slots 5000 b.next (nextThreshold b)
    then .error s!"sweep, threshold {nextThreshold b}, n {number b.minimum}, s {divisorSum b.minimum}"
    else .ok [{b with next := nextThreshold b}]
  else match (chooseWideSlot b).bind (fun i => b.slots[i]?.map (fun s => (i, s))) with
  | some (i, s) =>
    .ok [{b with slots := b.slots.set i {s with fixed := true}},
         {b with slots := b.slots.set i {s with exponent := s.exponent + 1}}]
  | none =>
    match b.remaining with
    | 0 => .error "no exponent"
    | r + 1 =>
      let skip := (⟨b.slots, b.next + 2, r + 1⟩ : Box)
      if b.next.minFac = b.next then
        .ok [⟨b.slots ++ [⟨b.next, 1, false⟩], b.next + 2, r⟩, skip]
      else .ok [skip]

def factorCode (s : Slot) : String :=
  s!"{s.prime},{s.exponent},{if s.fixed then 1 else 0}"

def boxCode (b : Box) : String :=
  s!"{b.next};{b.remaining};{String.intercalate ":" (b.slots.map factorCode)}"

def emitTree (r e : ℕ) (fixed : Bool) (name : String) : IO Unit := do
  let file ← IO.FS.Handle.mk name .write
  let mut stack : List Box := [⟨[⟨3, e, fixed⟩], 5, r⟩]
  let mut count := 0
  while let b :: rem := stack do
    stack := rem
    count := count + 1
    match wideStepDebug b with
    | .ok children =>
      file.putStrLn s!"{boxCode b}|{String.intercalate "|" (children.map boxCode)}"
      stack := children ++ stack
    | .error msg => throw (IO.userError s!"{boxCode b}: {msg}")
    if count % 10000 = 0 then
      file.flush
      IO.println s!"{count} states"
  IO.println s!"completed {count}"

def main (args : List String) : IO Unit :=
  emitTree (args.head!.toNat!) (args[2]?.getD "2").toNat!
    (args[3]?.getD "0" = "1") args[1]!
