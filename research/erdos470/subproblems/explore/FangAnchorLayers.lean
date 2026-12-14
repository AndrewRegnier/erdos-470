import DivisorLayerDigits
import IntervalReplay
import Mathlib.Data.Nat.ModEq

namespace OddWeirdSubproblems

open Finset
open OddWeird (AttainedSum)

/-- The finite residue and low-tail checks for iterating an anchor by `p`.
Here `S` is the sum of all anchor divisors and `T` is the proper-divisor sum. -/
def AnchorLayerCheck (u p : ℕ) : Prop :=
  let S := ∑ d ∈ u.divisors, d
  let T := ∑ d ∈ u.properDivisors, d
  let cutoff := S + 3 * p
  cutoff / p ≤ T - 3 ∧ S ≤ p * (T - 6) ∧
    (∀ r < p, ∃ b ≤ S, b % p = r ∧ AttainedSum u.divisors b) ∧
    (∀ z, 3 ≤ z → z ≤ cutoff → ∃ b k,
      AttainedSum u.divisors b ∧ k ≤ cutoff / p ∧ k ≠ 2 ∧ z = b + p * k)

private abbrev properTotal (n : ℕ) : ℕ := ∑ d ∈ n.properDivisors, d

private theorem properTotal_anchor_succ {u p : ℕ} (hu : 0 < u) (hp : p.Prime)
    (hpu : ¬ p ∣ u) (a : ℕ) :
    properTotal (u * p ^ (a + 1)) = (∑ d ∈ u.divisors, d) + p * properTotal (u * p ^ a) := by
  unfold properTotal
  rw [OddWeird.properDivisorsMulPrimePowSucc hu hp a,
    Finset.sum_union (OddWeird.divisorLayerDisjoint hpu _),
    Finset.sum_image (fun _ _ _ _ h => mul_left_cancel₀ hp.ne_zero h), Finset.mul_sum]

private theorem properTotal_anchor_mono {u p : ℕ} (hu : 0 < u) (hp : p.Prime)
    (hpu : ¬ p ∣ u) (a : ℕ) : properTotal u ≤ properTotal (u * p ^ a) := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [properTotal_anchor_succ hu hp hpu]
    have hm := Nat.le_mul_of_pos_left (properTotal (u * p ^ a)) hp.pos
    omega

private theorem attained_anchor_zero_or_one {n k : ℕ} (hn : 1 < n) (hk : k ≤ 1) :
    AttainedSum n.properDivisors k := by
  have h : k = 0 ∨ k = 1 := by omega
  rcases h with rfl | rfl
  · exact ⟨∅, Finset.empty_subset _, by simp⟩
  · exact ⟨{1}, Finset.singleton_subset_iff.mpr (Nat.mem_properDivisors.mpr ⟨one_dvd n, hn⟩), by simp⟩

/-- A checked anchor residue table and low-tail table lift the central
proper-divisor interval from `u` to `u * p ^ a` for every exponent `a`. -/
theorem cover_anchor_prime_pow {u p : ℕ} (hu : 1 < u) (hp : p.Prime) (hpu : ¬ p ∣ u)
    (hwidth : 6 ≤ ∑ d ∈ u.properDivisors, d)
    (hbase : Covered u.properDivisors 3 ((∑ d ∈ u.properDivisors, d) - 3))
    (hcheck : AnchorLayerCheck u p) (a : ℕ) :
    Covered (u * p ^ a).properDivisors 3 ((∑ d ∈ (u * p ^ a).properDivisors, d) - 3) := by
  obtain ⟨hquot, hgeom, hresidue, hlow⟩ := hcheck
  induction a with
  | zero => simpa only [pow_zero, mul_one] using hbase
  | succ a ih =>
    let S := ∑ d ∈ u.divisors, d
    let T₀ := properTotal u
    let T := properTotal (u * p ^ a)
    let N := S + p * T
    let cutoff := S + 3 * p
    change cutoff / p ≤ T₀ - 3 at hquot
    change S ≤ p * (T₀ - 6) at hgeom
    have hu0 := Nat.zero_lt_one.trans hu
    have hpT : T₀ ≤ T := properTotal_anchor_mono hu0 hp hpu a
    have hw : 6 ≤ T := hwidth.trans hpT
    have htot : properTotal (u * p ^ (a + 1)) = N := properTotal_anchor_succ hu0 hp hpu a
    have hsmall (z : ℕ) (hz : 3 ≤ z) (hhalf : 2 * z ≤ N) :
        AttainedSum (u * p ^ (a + 1)).properDivisors z := by
      apply (OddWeird.attainedProperDivisorSumMulPrimePowSucc hu0 hp hpu a z).mpr
      by_cases hzcut : z ≤ cutoff
      · obtain ⟨b, k, hb, hk, hk₂, heq⟩ := hlow z hz hzcut
        refine ⟨b, k, hb, ?_, heq⟩
        by_cases hk₃ : 3 ≤ k
        · have hkT := hk.trans hquot
          have hkT' : k ≤ T - 3 := by omega
          exact ih k hk₃ hkT'
        · have hn : 1 < u * p ^ a := hu.trans_le (Nat.le_mul_of_pos_right _ (pow_pos hp.pos a))
          exact attained_anchor_zero_or_one hn (by omega)
      · obtain ⟨b, hbS, hbmod, hb⟩ := hresidue (z % p) (Nat.mod_lt z hp.pos)
        have hbz : b ≤ z := by change b ≤ S at hbS; dsimp only [cutoff] at hzcut; omega
        have hdvd := (Nat.modEq_iff_dvd' hbz).mp (show b ≡ z [MOD p] from hbmod)
        obtain ⟨k, hk⟩ := hdvd
        have hzk : z = b + p * k := by omega
        refine ⟨b, k, hb, ih k ?_ ?_, hzk⟩
        · by_contra! hk₃
          have hkp := Nat.mul_le_mul_left p (show k ≤ 3 by omega)
          change b ≤ S at hbS
          dsimp only [cutoff] at hzcut
          rw [Nat.mul_comm p 3] at hkp
          omega
        · have hsT : S ≤ p * (T - 6) := hgeom.trans (Nat.mul_le_mul_left p (by omega))
          have hT : p * (T - 6) + p * 6 = p * T := by rw [← Nat.mul_add, Nat.sub_add_cancel hw]
          have hpk : p * (k + k + 6) ≤ p * (T + T) := by
            simp only [Nat.mul_add]
            dsimp only [N] at hhalf
            omega
          have hkk := Nat.le_of_mul_le_mul_left hpk hp.pos
          change k ≤ T - 3
          omega
    intro z hz hzy
    change z ≤ properTotal (u * p ^ (a + 1)) - 3 at hzy
    rw [htot] at hzy
    by_cases hhalf : 2 * z ≤ N
    · exact hsmall z hz hhalf
    · obtain ⟨ds, hds, hs⟩ := hsmall (N - z) (by omega) (by omega)
      refine ⟨(u * p ^ (a + 1)).properDivisors \ ds, Finset.sdiff_subset, ?_⟩
      have hsum := Finset.sum_sdiff (f := fun d : ℕ => d) hds
      change _ + _ = properTotal (u * p ^ (a + 1)) at hsum
      rw [htot] at hsum
      omega

private def shiftedSubsetBits (bits p : ℕ) : List ℕ → ℕ
  | [] => 0
  | k :: ks => (bits <<< (p * k)) ||| shiftedSubsetBits bits p ks

private theorem witnesses_of_shiftedSubsetBits {ds ks : List ℕ} {p z : ℕ}
    (hnd : ds.Nodup) (h : (shiftedSubsetBits (subsetBits ds) p ks).testBit z = true) :
    ∃ k ∈ ks, ∃ b, AttainedSum ds.toFinset b ∧ z = b + p * k := by
  induction ks with
  | nil => simp [shiftedSubsetBits] at h
  | cons k ks ih =>
    simp only [shiftedSubsetBits, Nat.testBit_or, Nat.testBit_shiftLeft,
      Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at h
    rcases h with ⟨hpk, hbit⟩ | ht
    · exact ⟨k, List.mem_cons_self, z - p * k, testBit_subsetBits hnd hbit, by omega⟩
    · obtain ⟨j, hj, b, hb, heq⟩ := ih ht
      exact ⟨j, List.mem_cons_of_mem _ hj, b, hb, heq⟩

private def anchorLowMaskOk (bits cutoff : ℕ) : Bool :=
  let mask := 2 ^ (cutoff + 1 - 3) - 1
  decide (((bits >>> 3) &&& mask) = mask)

private theorem testBit_of_anchorLowMaskOk {bits cutoff z : ℕ} (h : anchorLowMaskOk bits cutoff = true)
    (hz : 3 ≤ z) (hcut : z ≤ cutoff) : bits.testBit z = true := by
  simp only [anchorLowMaskOk, decide_eq_true_eq] at h
  have hb := congrArg (fun k : ℕ => k.testBit (z - 3)) h
  have hidx : z - 3 < cutoff + 1 - 3 := by omega
  simp only [Nat.testBit_and, Nat.testBit_shiftRight, Nat.testBit_two_pow_sub_one,
    decide_eq_true hidx, Bool.and_true] at hb
  rwa [show 3 + (z - 3) = z by omega] at hb

private def proper315 : List ℕ := [1, 3, 5, 7, 9, 15, 21, 35, 45, 63, 105]

private theorem properTotal315 : properTotal 315 = 309 := by decide

private theorem fullTotal315 : (∑ d ∈ (315 : ℕ).divisors, d) = 624 := by decide

set_option exponentiation.threshold 4096 in
private theorem covered315 : Covered (315 : ℕ).properDivisors 3 306 :=
  cover_of_validated_bits (ds := proper315) (by decide) (by decide)

private theorem anchorLayerCheck315_307 : AnchorLayerCheck 315 307 := by
  have hT := properTotal315
  unfold properTotal at hT
  unfold AnchorLayerCheck
  dsimp only
  rw [hT, fullTotal315]
  refine ⟨by decide, by decide, ?_, ?_⟩
  · intro r hr
    by_cases hr₂ : r = 2
    · subst r
      refine ⟨309, by decide, by decide, (315 : ℕ).properDivisors,
        Nat.properDivisors_subset_divisors, properTotal315⟩
    · refine ⟨r, by omega, Nat.mod_eq_of_lt hr, ?_⟩
      by_cases hsmall : r ≤ 1
      · obtain ⟨ds, hd, hs⟩ := attained_anchor_zero_or_one (n := 315) (by decide) hsmall
        exact ⟨ds, hd.trans Nat.properDivisors_subset_divisors, hs⟩
      · exact cover_mono Nat.properDivisors_subset_divisors covered315 r (by omega) (by omega)
  · intro z hz hcut
    change z ≤ 1545 at hcut
    let full := proper315 ++ [315]
    let shifts := [0, 1, 3, 4, 5]
    have hfull : full.toFinset = (315 : ℕ).divisors := by decide
    have hnd : full.Nodup := by decide
    have hok : anchorLowMaskOk (shiftedSubsetBits (subsetBits full) 307 shifts) 1545 = true := by
      decide +kernel
    obtain ⟨k, hk, b, hb, heq⟩ := witnesses_of_shiftedSubsetBits hnd
      (testBit_of_anchorLowMaskOk hok hz hcut)
    have hshifts : k ≤ 5 ∧ k ≠ 2 := by
      simp only [shifts, List.mem_cons, List.not_mem_nil, or_false] at hk
      omega
    exact ⟨b, k, hfull ▸ hb, hshifts.1, hshifts.2, heq⟩

/-- The residue seam at `p = 307` in the first fresh-prime range for 315. -/
theorem cover_anchor315_prime307_pow (a : ℕ) :
    Covered (315 * 307 ^ a : ℕ).properDivisors 3
      ((∑ d ∈ (315 * 307 ^ a : ℕ).properDivisors, d) - 3) := by
  refine cover_anchor_prime_pow (u := 315) (p := 307) (by decide) (by norm_num) (by decide)
    ?_ ?_ anchorLayerCheck315_307 a
  · change 6 ≤ properTotal 315
    rw [properTotal315]
    decide
  · change Covered (315 : ℕ).properDivisors 3 (properTotal 315 - 3)
    rw [properTotal315]
    exact covered315

end OddWeirdSubproblems
