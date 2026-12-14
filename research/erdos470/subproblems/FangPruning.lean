import SearchBounds
import Mathlib.Tactic.FieldSimp

namespace OddWeirdSubproblems

open Finset

theorem pow_le_powerSum {p e : ℕ} : p ^ e ≤ powerSum p e := by
  cases e with
  | zero => simp [powerSum]
  | succ e => simp [powerSum]

/-- Appending another occurrence of p raises the local index by at most
the factor for the first occurrence of p. -/
theorem index_succ_le {p e : ℕ} (hp : 0 < p) :
    index p (e + 1) ≤ index p e * (1 + 1 / (p : ℚ)) := by
  have hpow : (0 : ℚ) < (p : ℚ) ^ e := by positivity
  have hp' : (0 : ℚ) < p := by positivity
  have htail : (p : ℚ) ^ e ≤ powerSum p e := by
    exact_mod_cast (pow_le_powerSum (p := p) (e := e))
  unfold index
  rw [powerSum, Nat.cast_add, Nat.cast_pow, pow_succ]
  field_simp
  nlinarith

theorem index_le_of_added_exponent {p e extra : ℕ} (hp : 0 < p) :
    index p (e + extra) ≤ index p e * (1 + 1 / (p : ℚ)) ^ extra := by
  have hm : 0 ≤ 1 + 1 / (p : ℚ) := by positivity
  induction extra with
  | zero => simp
  | succ e' ih =>
    rw [Nat.add_succ, pow_succ, ← mul_assoc]
    exact index_succ_le hp |>.trans (mul_le_mul_of_nonneg_right ih hm)

theorem localAppendFactor_le {p q : ℕ} (hp : 1 < p) (hpq : p ≤ q) :
    1 + 1 / (q : ℚ) ≤ limitingIndex p := by
  have hp' : (1 : ℚ) < p := by exact_mod_cast hp
  have hpq' : (p : ℚ) ≤ q := by exact_mod_cast hpq
  have hq' : (0 : ℚ) < q := by linarith
  unfold limitingIndex
  rw [le_div_iff₀ (sub_pos.mpr hp')]
  field_simp
  nlinarith

theorem index_le_capped {p q e extra cap : ℕ} (hp : 1 < p) (hpq : p ≤ q)
    (hcap : extra ≤ cap) :
    index q (e + extra) ≤ index q e * limitingIndex p ^ cap := by
  have hq : 0 < q := by omega
  have hp' : (1 : ℚ) < p := by exact_mod_cast hp
  have hlim : 1 ≤ limitingIndex p := by
    unfold limitingIndex
    rw [le_div_iff₀ (sub_pos.mpr hp')]
    linarith
  refine (index_le_of_added_exponent hq).trans (mul_le_mul_of_nonneg_left ?_ (index_nonneg _ _))
  exact (pow_le_pow_left₀ (by positivity) (localAppendFactor_le hp hpq) _).trans
    (pow_le_pow_right₀ hlim hcap)

def expandedCoordinates (rows : List (ℕ × ℕ × ℕ)) : Coordinates :=
  rows.map fun (q, e, extra) => (q, e + extra)

def prefixCoordinates (rows : List (ℕ × ℕ × ℕ)) : Coordinates :=
  rows.map fun (q, e, _) => (q, e)

def additionalCount (rows : List (ℕ × ℕ × ℕ)) : ℕ :=
  (rows.map fun (_, _, extra) => extra).sum

theorem expanded_size_ge {p : ℕ} {rows : List (ℕ × ℕ × ℕ)}
    (h : ∀ x ∈ rows, 0 < x.2.2 → p ≤ x.1) :
    number (prefixCoordinates rows) * p ^ additionalCount rows ≤
      number (expandedCoordinates rows) := by
  induction rows with
  | nil => simp [number, prefixCoordinates, expandedCoordinates, additionalCount]
  | cons row rows ih =>
    obtain ⟨q, e, extra⟩ := row
    have htail := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    simp only [prefixCoordinates, expandedCoordinates, additionalCount, List.map_cons,
      List.sum_cons, number_cons] at htail ⊢
    rw [pow_add, pow_add]
    have hpq : p ^ extra ≤ q ^ extra := by
      by_cases he : extra = 0
      · simp [he]
      · exact Nat.pow_le_pow_left (h (q, e, extra) (by simp) (Nat.pos_of_ne_zero he)) _
    calc
      _ = q ^ e * p ^ extra * (number (List.map (fun x => (x.1, x.2.1)) rows) *
          p ^ (List.map (fun x => x.2.2) rows).sum) := by ac_rfl
      _ ≤ _ := Nat.mul_le_mul (Nat.mul_le_mul_left _ (hpq))
        htail

theorem expanded_index_le {p : ℕ} {rows : List (ℕ × ℕ × ℕ)}
    (hp : 1 < p) (h : ∀ x ∈ rows, 0 < x.2.2 → p ≤ x.1) :
    ((expandedCoordinates rows).map (fun x => index x.1 x.2)).prod ≤
      ((prefixCoordinates rows).map (fun x => index x.1 x.2)).prod *
        limitingIndex p ^ additionalCount rows := by
  induction rows with
  | nil => simp [expandedCoordinates, prefixCoordinates, additionalCount]
  | cons x rows ih =>
    obtain ⟨q, e, extra⟩ := x
    have htail := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    let f := fun x : ℕ × ℕ × ℕ => index x.1 (x.2.1 + x.2.2)
    let g := fun x : ℕ × ℕ × ℕ => index x.1 x.2.1
    have hnonneg : 0 ≤ (rows.map f).prod :=
      by simpa [expandedCoordinates, List.map_map, Function.comp_def, f] using
        coordinate_prod_nonneg (expandedCoordinates rows)
    have hcap : index q (e + extra) ≤ index q e * limitingIndex p ^ extra := by
      by_cases he : extra = 0
      · simp [he]
      · exact index_le_capped hp (h (q, e, extra) (by simp) (Nat.pos_of_ne_zero he)) (le_refl extra)
    have hlim := limitingIndex_nonneg hp
    simp only [expandedCoordinates, prefixCoordinates, additionalCount, List.map_cons,
      List.prod_cons, List.sum_cons, List.map_map] at htail ⊢
    change index q (e + extra) * (rows.map f).prod ≤
      index q e * (rows.map g).prod * limitingIndex p ^ (extra + (rows.map (fun x => x.2.2)).sum)
    rw [pow_add]
    calc
      _ ≤ (index q e * limitingIndex p ^ extra) *
          ((rows.map g).prod * limitingIndex p ^ (rows.map (fun x => x.2.2)).sum) :=
        mul_le_mul hcap htail hnonneg (mul_nonneg (index_nonneg _ _) (pow_nonneg hlim _))
      _ = _ := by ac_rfl

/-- A strict size cutoff and a saturated growth ceiling exclude every
coordinate-wise completion described by the added multiplicities. -/
theorem bounded_append_prune {p B cap : ℕ} {rows : List (ℕ × ℕ × ℕ)}
    (hp : 1 < p) (h : ∀ x ∈ rows, 0 < x.2.2 → p ≤ x.1)
    (hcard : B ≤ number (prefixCoordinates rows) * p ^ (cap + 1))
    (hsmall : number (expandedCoordinates rows) < B)
    (hvalid : PrimeCoordinates (expandedCoordinates rows))
    (hupper : ((prefixCoordinates rows).map (fun x => index x.1 x.2)).prod *
      limitingIndex p ^ cap ≤ 2) :
    ¬ (number (expandedCoordinates rows)).Abundant := by
  have hcnt : additionalCount rows ≤ cap := by
    by_contra! hlt
    have hpow : p ^ (cap + 1) ≤ p ^ additionalCount rows :=
      Nat.pow_le_pow_right (by omega) (by omega)
    exact hsmall.not_ge (hcard.trans ((Nat.mul_le_mul_left _ hpow).trans (expanded_size_ge h)))
  have hlim : 1 ≤ limitingIndex p := by
    have hp' : (1 : ℚ) < p := by exact_mod_cast hp
    unfold limitingIndex
    rw [le_div_iff₀ (sub_pos.mpr hp')]
    linarith
  have hbound := (expanded_index_le hp h).trans ((mul_le_mul_of_nonneg_left
    (pow_le_pow_right₀ hlim hcnt) (coordinate_prod_nonneg _)).trans hupper)
  rw [coordinate_index_eq, divisorSum_eq hvalid, ← Nat.abundancyIndex] at hbound
  intro hab
  exact (Nat.abundant_iff_two_lt_abundancyIndex.mp hab).not_ge hbound

end OddWeirdSubproblems
