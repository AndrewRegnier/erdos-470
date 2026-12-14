import DivisorIntervals

namespace OddWeird

/-- Each digit fits within the initial allowance plus the sum of its predecessors. -/
def DigitFits : Nat → List Nat → Prop
  | _, [] => True
  | g, d :: ds => d ≤ g ∧ DigitFits (g + d) ds

/-- A scaled digit layer can be inserted when its initial allowance fits. -/
theorem canInsertScaledDigits {low total u g : Nat} (ds : List Nat)
    (hd : DigitFits g ds) (hfit : u * g + 2 * low ≤ total + 1) :
    CanInsert low total (ds.map (u * ·)) := by
  induction ds generalizing total g with
  | nil => trivial
  | cons d ds ih =>
    obtain ⟨hfirst, hrest⟩ := hd
    have hmul := Nat.mul_le_mul_left u hfirst
    simp only [List.map_cons, CanInsert]
    refine ⟨by omega, ih hrest ?_⟩
    rw [Nat.mul_add]
    omega

/-- Insert a whole scaled digit layer while retaining the same lower endpoint. -/
theorem coversScaledDigits {xs : List Nat} {low u g : Nat}
    (hcover : Covers xs low) (ds : List Nat) (hd : DigitFits g ds)
    (hfit : u * g + 2 * low ≤ xs.sum + 1) :
    Covers ((ds.map (u * ·)).reverse ++ xs) low :=
  extendMany hcover _ (canInsertScaledDigits ds hd hfit)

/-- A sequence of layers, each checked against the total after its predecessors. -/
def LayersFit (low : Nat) : Nat → List (Nat × Nat × List Nat) → Prop
  | _, [] => True
  | total, (u, g, ds) :: layers =>
      DigitFits g ds ∧ u * g + 2 * low ≤ total + 1 ∧
        LayersFit low ((ds.map (u * ·)).sum + total) layers

/-- Insert layers in the supplied order. -/
def insertLayers : List Nat → List (Nat × Nat × List Nat) → List Nat
  | xs, [] => xs
  | xs, (u, _, ds) :: layers => insertLayers ((ds.map (u * ·)).reverse ++ xs) layers

theorem coversLayers {xs : List Nat} {low : Nat} (hcover : Covers xs low)
    (layers : List (Nat × Nat × List Nat)) (hfit : LayersFit low xs.sum layers) :
    Covers (insertLayers xs layers) low := by
  induction layers generalizing xs with
  | nil => simpa [insertLayers] using hcover
  | cons layer layers ih =>
    rcases layer with ⟨u, g, ds⟩
    rcases hfit with ⟨hd, hf, ht⟩
    apply ih (coversScaledDigits hcover ds hd hf)
    simpa [List.sum_append, List.sum_reverse] using ht

#print axioms OddWeird.canInsertScaledDigits
#print axioms OddWeird.coversScaledDigits
#print axioms OddWeird.coversLayers

end OddWeird
