import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace OddWeird

/-- A sum of the first `a` radix layers. The last constructor chooses the
coefficient of the greatest power represented so far. -/
inductive RadixLayerSum (A : Finset ℕ) (q : ℕ) : ℕ → ℕ → Prop where
  | zero : RadixLayerSum A q 0 0
  | next {a x d : ℕ} : RadixLayerSum A q a x → d ∈ A →
      RadixLayerSum A q (a + 1) (x + d * q ^ a)

/-- There is a path of the given length from carry zero. Each step adds
one allowed digit to the current carry, then divides exactly by the radix. -/
inductive RadixCarry (A : Finset ℕ) (q : ℕ) : ℕ → ℕ → Prop where
  | zero : RadixCarry A q 0 0
  | next {a b c d : ℕ} : RadixCarry A q a b → d ∈ A → b + d = q * c →
      RadixCarry A q (a + 1) c

theorem RadixCarry.toLayerSum {A : Finset ℕ} {q a c : ℕ} (h : RadixCarry A q a c) :
    RadixLayerSum A q a (c * q ^ a) := by
  induction h with
  | zero => simpa using RadixLayerSum.zero (A := A) (q := q)
  | next _ hd he ih =>
    have hsum := RadixLayerSum.next ih hd
    rw [← Nat.add_mul, he] at hsum
    simpa only [pow_succ', Nat.mul_left_comm, ← Nat.mul_assoc] using hsum

theorem RadixLayerSum.toCarry {A : Finset ℕ} {q a x : ℕ} (h : RadixLayerSum A q a x)
    (hq : 0 < q) {c : ℕ} (he : x = c * q ^ a) : RadixCarry A q a c := by
  induction h generalizing c with
  | zero =>
    have hc : c = 0 := by simpa using he.symm
    rw [hc]
    exact RadixCarry.zero
  | @next a x d _ hd ih =>
    have hEq : x + d * q ^ a = (q * c) * q ^ a := by
      simpa only [pow_succ', Nat.mul_left_comm, ← Nat.mul_assoc] using he
    have hdx : q ^ a ∣ x := by
      have hsub := Nat.dvd_sub (show q ^ a ∣ x + d * q ^ a from hEq ▸ dvd_mul_left _ _)
        (dvd_mul_left (q ^ a) d)
      simpa using hsub
    obtain ⟨b, hb⟩ := hdx
    have hb' : x = b * q ^ a := by simpa [Nat.mul_comm] using hb
    have hstep : b + d = q * c := by
      apply Nat.eq_of_mul_eq_mul_right (Nat.pow_pos hq)
      simpa [hb', Nat.add_mul] using hEq
    exact RadixCarry.next (ih hb') hd hstep

theorem radixLayerSumIffCarry {A : Finset ℕ} {q a c : ℕ} (hq : 0 < q) :
    RadixLayerSum A q a (c * q ^ a) ↔ RadixCarry A q a c :=
  ⟨fun h => h.toCarry hq rfl, RadixCarry.toLayerSum⟩

/-- The arithmetic transition can be written as a divisibility check
followed by taking the quotient. -/
theorem radixCarryStepIff {q b c d : ℕ} (hq : 0 < q) :
    b + d = q * c ↔ q ∣ b + d ∧ c = (b + d) / q := by
  constructor
  · intro h
    refine ⟨⟨c, h⟩, ?_⟩
    rw [h, Nat.mul_div_cancel_left _ hq]
  · rintro ⟨hd, rfl⟩
    exact (Nat.mul_div_cancel' hd).symm

/-- Digits bounded by `S` constrain every reachable carry to a finite set. -/
theorem RadixCarry.bound {A : Finset ℕ} {q a c S : ℕ} (h : RadixCarry A q a c)
    (hq : 2 ≤ q) (hS : ∀ d ∈ A, d ≤ S) : c ≤ S / (q - 1) := by
  have hq' : 0 < q - 1 := by omega
  apply (Nat.le_div_iff_mul_le hq').mpr
  induction h with
  | zero => simp
  | @next a b c d _ hd he ih =>
    have hsum := hS d hd
    have hqeq : q - 1 + 1 = q := by omega
    have hmul := congrArg (fun r : ℕ => r * c) hqeq
    have hmul' := congrArg (fun r : ℕ => r * b) hqeq
    simp only [Nat.add_mul, Nat.one_mul] at hmul hmul'
    by_contra! hlarge
    have hbc : b < c := by
      by_contra! hcb
      have hle := Nat.mul_le_mul_left (q - 1) hcb
      rw [Nat.mul_comm (q - 1) b, Nat.mul_comm (q - 1) c] at hle
      omega
    rw [Nat.mul_comm c (q - 1)] at hlarge
    omega

/-- With zero among the allowed digits, an initial zero digit increases
the length of a path by one without changing its final carry. -/
theorem RadixCarry.pad {A : Finset ℕ} {q a c : ℕ} (h : RadixCarry A q a c) (h0 : 0 ∈ A) :
    RadixCarry A q (a + 1) c := by
  induction h with
  | zero => exact RadixCarry.next RadixCarry.zero h0 (by simp)
  | next _ hd he ih => exact RadixCarry.next ih hd he

theorem radixCarryNextIff {A : Finset ℕ} {q a c : ℕ} :
    RadixCarry A q (a + 1) c ↔ ∃ b d, RadixCarry A q a b ∧ d ∈ A ∧ b + d = q * c := by
  constructor
  · intro h
    cases h with
    | next hb hd he => exact ⟨_, _, hb, hd, he⟩
  · rintro ⟨b, d, hb, hd, he⟩
    exact RadixCarry.next hb hd he

/-- There are at most `S / (q - 1) + 1` states. With the zero digit,
reachable states have stabilized by path length `S / (q - 1)`. -/
theorem radixCarrySaturates {A : Finset ℕ} {q S a c : ℕ} (hq : 2 ≤ q) (h0 : 0 ∈ A)
    (hS : ∀ d ∈ A, d ≤ S) (ha : S / (q - 1) ≤ a) :
    RadixCarry A q a c ↔ RadixCarry A q (S / (q - 1)) c := by
  classical
  let B := S / (q - 1)
  let states (i : ℕ) := (Finset.range (B + 1)).filter (RadixCarry A q i)
  have hmem (i x : ℕ) : x ∈ states i ↔ RadixCarry A q i x := by
    constructor
    · exact fun hx => (Finset.mem_filter.mp hx).2
    · intro h
      exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le (h.bound hq hS)), h⟩
  have hsub (i : ℕ) : states i ⊆ states (i+1) := fun x hx =>
    (hmem _ _).mpr (((hmem _ _).mp hx).pad h0)
  have hprop (i : ℕ) (he : states i = states (i+1)) : states (i+1) = states (i+2) := by
    have hequiv (x : ℕ) : RadixCarry A q i x ↔ RadixCarry A q (i+1) x := by
      rw [← hmem, ← hmem, he]
    ext x
    simp only [hmem, show i+2 = i+1+1 by omega]
    rw [radixCarryNextIff (a := i), radixCarryNextIff (a := i+1)]
    simp only [hequiv]
  have hstable : ∃ i ≤ B, states i = states (i+1) := by
    by_contra! hnone
    have hlarge : ∀ i ≤ B + 1, i + 1 ≤ (states i).card := by
      intro i hi
      induction i with
      | zero => exact Finset.card_pos.mpr ⟨0, (hmem 0 0).mpr RadixCarry.zero⟩
      | succ i ih =>
        have hlt := Finset.card_lt_card ((Finset.ssubset_iff_subset_ne).mpr
          ⟨hsub i, hnone i (by omega)⟩)
        have hprev := ih (by omega)
        omega
    have hcap : (states (B+1)).card ≤ B+1 := by
      simpa [states] using Finset.card_filter_le (s := Finset.range (B+1))
        (p := RadixCarry A q (B+1))
    have := hlarge (B+1) le_rfl
    omega
  obtain ⟨i, hi, he⟩ := hstable
  have he' (k : ℕ) : states (i+k) = states (i+k+1) := by
    induction k with
    | zero => simpa using he
    | succ k ih => simpa [Nat.add_assoc] using hprop (i+k) ih
  have hfix (j : ℕ) (hj : i ≤ j) : states j = states i := by
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hj
    clear hj
    induction k with
    | zero => simp
    | succ k ih => exact (he' k).symm.trans ih
  have haa : i ≤ a := hi.trans ha
  rw [← hmem, ← hmem, hfix a haa, hfix B hi]

private theorem splitRadixInterval {p H L e : ℕ} (hp : 0 < p) (hfit : p ≤ L + 1)
    (he : e ≤ L + H * p) : ∃ x d, x ≤ L ∧ d ≤ H ∧ e = x + d * p := by
  by_cases hd : e / p ≤ H
  · refine ⟨e % p, e / p, ?_, hd, ?_⟩
    · have := Nat.mod_lt e hp
      omega
    · simpa [Nat.mul_comm] using (Nat.mod_add_div e p).symm
  · have hle : H * p ≤ e := (Nat.le_div_iff_mul_le hp).mp (by omega)
    exact ⟨e - H * p, H, by omega, le_rfl, by omega⟩

private theorem radixIntervalWidth {p H : ℕ} (hp : p ≤ H + 1) (a : ℕ) :
    p ^ a ≤ H * (∑ j ∈ Finset.range a, p ^ j) + 1 := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [Finset.sum_range_succ, Nat.mul_add, pow_succ]
    have h := Nat.mul_le_mul_left (p ^ a) hp
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm (p ^ a) H] at h
    omega

/-- When each digit can range freely from zero through `H` and `p ≤ H+1`,
the first `a` radix layers cover every sum up to their total. -/
theorem radixLayerSumComplete {p H a e : ℕ} (hp : 0 < p) (hfit : p ≤ H + 1)
    (he : e ≤ H * (∑ j ∈ Finset.range a, p ^ j)) :
    RadixLayerSum (Finset.range (H + 1)) p a e := by
  induction a generalizing e with
  | zero =>
    have hz : e = 0 := by simpa using he
    rw [hz]
    exact .zero
  | succ a ih =>
    rw [Finset.sum_range_succ, Nat.mul_add] at he
    obtain ⟨x, d, hx, hd, rfl⟩ := splitRadixInterval (Nat.pow_pos hp) (radixIntervalWidth hfit a) he
    exact .next (ih hx) (Finset.mem_range.mpr (Nat.lt_succ_of_le hd))

/-- Layers `0..a` have digits in `A` and layers `0..a-1` also have an
independently optional coefficient `M`. -/
inductive RadixLayerSumWithWeights (A : Finset ℕ) (p M : ℕ) : ℕ → ℕ → Prop where
  | zero {d : ℕ} : d ∈ A → RadixLayerSumWithWeights A p M 0 d
  | next {a x d : ℕ} (take : Bool) : RadixLayerSumWithWeights A p M a x → d ∈ A →
      RadixLayerSumWithWeights A p M (a + 1) (x + d * p ^ (a + 1) + (if take then M * p ^ a else 0))

/-- Appending an optional coefficient `M` at each lower layer preserves
full coverage when `M ≤ p*H`. -/
theorem radixLayerSumWithWeightsComplete {p H M a e : ℕ} (hp : 0 < p) (hfit : p ≤ H + 1)
    (hM : M ≤ p * H)
    (he : e ≤ H * (∑ j ∈ Finset.range (a + 1), p ^ j) + M * (∑ j ∈ Finset.range a, p ^ j)) :
    RadixLayerSumWithWeights (Finset.range (H + 1)) p M a e := by
  induction a generalizing e with
  | zero =>
    have hd : e ≤ H := by simpa using he
    exact .zero (Finset.mem_range.mpr (Nat.lt_succ_of_le hd))
  | succ a ih =>
    let L := H * (∑ j ∈ Finset.range (a + 1), p ^ j) + M * (∑ j ∈ Finset.range a, p ^ j)
    let T := L + H * p ^ (a + 1)
    have he' : e ≤ T + M * p ^ a := by
      simpa only [T, L, Finset.sum_range_succ _ (a + 1), Finset.sum_range_succ _ a,
        Nat.mul_add, Nat.add_assoc, Nat.add_left_comm, Nat.add_comm] using he
    have hwidth : p ^ (a + 1) ≤ L + 1 := by
      have h := radixIntervalWidth hfit (a + 1)
      dsimp [L]
      omega
    have hweight : M * p ^ a ≤ T := by
      have h := Nat.mul_le_mul_right (p ^ a) hM
      calc
        M * p ^ a ≤ (p * H) * p ^ a := h
        _ = H * p ^ (a + 1) := by rw [pow_succ', ← Nat.mul_assoc, Nat.mul_comm H p]
        _ ≤ T := Nat.le_add_left _ _
    by_cases hlo : e ≤ T
    · obtain ⟨x, d, hx, hd, rfl⟩ := splitRadixInterval (Nat.pow_pos hp) hwidth hlo
      have hs := RadixLayerSumWithWeights.next false (ih hx)
        (Finset.mem_range.mpr (Nat.lt_succ_of_le hd))
      simpa using hs
    · have hrest : e - M * p ^ a ≤ T := by omega
      obtain ⟨x, d, hx, hd, hsplit⟩ := splitRadixInterval (Nat.pow_pos hp) hwidth hrest
      have hs := RadixLayerSumWithWeights.next true (ih hx)
        (Finset.mem_range.mpr (Nat.lt_succ_of_le hd))
      have heq : x + d * p ^ (a + 1) + M * p ^ a = e := by omega
      simpa only [Bool.true_eq, if_true, heq] using hs

private theorem RadixLayerSum.addOptionalWeights {A : Finset ℕ} {p M a x y : ℕ}
    (hx : RadixLayerSum A p (a + 1) x) (hy : RadixLayerSum (Finset.range 2) p a y) :
    RadixLayerSumWithWeights A p M a (x + M * y) := by
  induction a generalizing x y with
  | zero =>
    cases hy with
    | zero =>
      cases hx with
      | next hx hd =>
        cases hx with
        | zero => simpa using RadixLayerSumWithWeights.zero (p := p) (M := M) hd
  | succ a ih =>
    cases hx with
    | @next _ x d hx hd =>
      cases hy with
      | @next _ y b hy hb =>
        have hb' : b < 2 := Finset.mem_range.mp hb
        have h := ih hx hy
        obtain rfl | rfl : b = 0 ∨ b = 1 := by omega
        · simpa [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm] using
            RadixLayerSumWithWeights.next false h hd
        · simpa [Nat.mul_add, Nat.add_assoc, Nat.add_left_comm, Nat.add_comm] using
            RadixLayerSumWithWeights.next true h hd

/-- In radix two the optional weights alone attain all multiples of `M`
up to their total, so the whole mandatory interval can bridge their gaps. -/
theorem radixLayerSumWithBinaryWeightsComplete {H M a e : ℕ} (hH : 0 < H) (hM : 0 < M)
    (hfit : M ≤ H * (∑ j ∈ Finset.range (a + 1), 2 ^ j) + 1)
    (he : e ≤ H * (∑ j ∈ Finset.range (a + 1), 2 ^ j) + M * (∑ j ∈ Finset.range a, 2 ^ j)) :
    RadixLayerSumWithWeights (Finset.range (H + 1)) 2 M a e := by
  have he' := he
  rw [Nat.mul_comm M] at he'
  obtain ⟨x, y, hx, hy, rfl⟩ := splitRadixInterval hM hfit he'
  rw [Nat.mul_comm y M]
  have hx' := radixLayerSumComplete (a := a + 1) (p := 2) (by decide) (by omega) hx
  have hy' : RadixLayerSum (Finset.range 2) 2 a y :=
    radixLayerSumComplete (H := 1) (p := 2) (by decide) (by decide) (by simpa using hy)
  exact hx'.addOptionalWeights hy'

end OddWeird
