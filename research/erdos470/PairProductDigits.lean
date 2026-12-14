import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace OddWeird

/-- The products choosing one entry per pair, partitioned by the parity of the
number of first entries chosen. The first list is even and the second is odd.
Repeated products are kept with their multiplicities. -/
def pairProductDigits : List (ℤ × ℤ) → List ℤ × List ℤ
  | [] => ([1], [])
  | (a, b) :: pairs =>
    let (even, odd) := pairProductDigits pairs
    (even.map (b * ·) ++ odd.map (a * ·), even.map (a * ·) ++ odd.map (b * ·))

/-- Prepending one pair multiplies the signed digit sum by its difference. -/
theorem pairProductDigits_cons (a b : ℤ) (pairs : List (ℤ × ℤ)) :
    (pairProductDigits ((a, b) :: pairs)).1.sum -
      (pairProductDigits ((a, b) :: pairs)).2.sum =
      (b - a) * ((pairProductDigits pairs).1.sum - (pairProductDigits pairs).2.sum) := by
  have sum_scale (r : ℤ) (l : List ℤ) : (l.map (r * ·)).sum = r * l.sum := by
    simpa using List.sum_map_mul_left l id r
  simp only [pairProductDigits, List.sum_append, sum_scale]
  ring

/-- The signed sum of the parity classes equals the product of the pair differences. -/
theorem pairProductDigits_difference (pairs : List (ℤ × ℤ)) :
    (pairProductDigits pairs).1.sum - (pairProductDigits pairs).2.sum =
      (pairs.map fun p => p.2 - p.1).prod := by
  induction pairs with
  | nil => simp [pairProductDigits]
  | cons p pairs ih =>
    obtain ⟨a, b⟩ := p
    rw [pairProductDigits_cons, ih]
    rfl

/-- Equal pair differences give a pure power as the signed digit sum. -/
theorem pairProductDigits_equal_difference (bases : List ℤ) (h : ℤ) :
    (pairProductDigits (bases.map fun a => (a, a+h))).1.sum -
      (pairProductDigits (bases.map fun a => (a, a+h))).2.sum = h ^ bases.length := by
  induction bases with
  | nil => simp [pairProductDigits]
  | cons a bases ih =>
    simp only [List.map_cons, List.length_cons, pairProductDigits_cons, ih]
    rw [show a + h - a = h by ring, pow_succ]
    exact mul_comm _ _

/-- Residues of sums of subsets of the positions of a list of units. -/
def unitSubsetSums {h : ℕ} : List (ZMod h)ˣ → Finset (ZMod h)
  | [] => {0}
  | u :: units =>
    let sums := unitSubsetSums units
    sums ∪ sums.image (fun x => x + (u : ZMod h))

private theorem zero_mem_unitSubsetSums {h : ℕ} (units : List (ZMod h)ˣ) :
    0 ∈ unitSubsetSums units := by
  induction units with
  | nil => simp [unitSubsetSums]
  | cons u units ih => exact Finset.mem_union_left _ ih

private theorem eq_univ_of_unit_translate {h : ℕ} [NeZero h]
    (S : Finset (ZMod h)) (u : (ZMod h)ˣ) (hz : 0 ∈ S)
    (htranslate : S.image (fun x => x + (u : ZMod h)) ⊆ S) :
    S = Finset.univ := by
  apply Finset.eq_univ_of_forall
  intro x
  have hmul (k : ℕ) : (k : ZMod h) * (u : ZMod h) ∈ S := by
    induction k with
    | zero => simpa using hz
    | succ k ih =>
      have hstep := htranslate (Finset.mem_image_of_mem (fun x => x + (u : ZMod h)) ih)
      simpa only [Nat.cast_succ, add_mul, one_mul] using hstep
  have hx := hmul (x * (↑u⁻¹ : ZMod h)).val
  simpa only [ZMod.natCast_zmod_val, mul_assoc, Units.inv_mul, mul_one] using hx

private theorem unitSubsetSums_card_or_univ {h : ℕ} [NeZero h]
    (units : List (ZMod h)ˣ) :
    unitSubsetSums units = Finset.univ ∨ units.length < (unitSubsetSums units).card := by
  induction units with
  | nil => right; simp [unitSubsetSums]
  | cons u units ih =>
    let S := unitSubsetSums units
    let T := unitSubsetSums (u :: units)
    have hsub : S ⊆ T := Finset.subset_union_left
    by_cases hT : T = Finset.univ
    · exact Or.inl hT
    · have hS : S ≠ Finset.univ := by
        intro he
        exact hT (Finset.eq_univ_of_forall fun x => hsub (he.symm ▸ Finset.mem_univ x))
      have hne : S ≠ T := by
        intro he
        have htranslate : S.image (fun x => x + (u : ZMod h)) ⊆ S := by
          intro x hx
          rw [he]
          exact Finset.mem_union_right S hx
        exact hS (eq_univ_of_unit_translate S u (zero_mem_unitSubsetSums units) htranslate)
      have hgrow := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hsub, hne⟩)
      have hlen : units.length < S.card := ih.resolve_left hS
      right
      change units.length + 1 < T.card
      omega

/-- At least h - 1 units suffice for subset sums to attain every residue. -/
theorem unitSubsetSums_eq_univ {h : ℕ} [NeZero h] (units : List (ZMod h)ˣ)
    (hlen : h - 1 ≤ units.length) : unitSubsetSums units = Finset.univ := by
  by_contra hproper
  have hcard := (unitSubsetSums_card_or_univ units).resolve_left hproper
  have hlt := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr
    ⟨Finset.subset_univ _, hproper⟩)
  rw [Finset.card_univ, ZMod.card] at hlt
  omega

end OddWeird
