import FangTwoTail
import FangPrefixPalette
import BoundedSearch

namespace OddWeirdSubproblems

open Finset

private def pilotBox : Box :=
  ⟨[⟨5, 2, true⟩, ⟨7, 4, true⟩, ⟨11, 1, true⟩, ⟨13, 4, true⟩,
    ⟨17, 1, true⟩, ⟨19, 2, true⟩, ⟨23, 1, true⟩], 277, 2⟩

private def pilotCover := buildCentralCover (pilotBox.minimum.take 5)

private theorem pilotCoordinates : PrimeCoordinates pilotBox.minimum := by
  constructor
  · intro x hx
    simp [pilotBox, Box.minimum, Slot.minimum] at hx
    rcases hx with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide
  · decide

set_option maxHeartbeats 0 in
private theorem pilotRemainders :
    (List.range 153).all (fun i =>
      (List.range 28).all fun e =>
        (subsetBits pilotCover.seed).testBit e ||
          decide ((2 * 2661841688030525 * 5306389403073984 - 17293972987066 * e) %
            (17293972987066 * (307 + 2 * i) - 5306389403073984) ≠ 0)) = true := by
  decide +kernel

set_option maxHeartbeats 0 in
set_option maxRecDepth 32000 in
/-- A band with two fresh primes and two genuine low excess holes after
filtering by parity. The check covers all low excesses directly. -/
theorem fangTwoTailPilot_not_weird {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpo : Odd p) (hpq : p < q)
    (hlo : 307 ≤ p) (hhi : p ≤ 611) (hqhi : q ≤ 1223)
    (hdefp : (2661841688030525 * p).Deficient)
    (hdefq : (2661841688030525 * q).Deficient) :
    ¬ (2661841688030525 * p * q).Weird := by
  let u := number pilotBox.minimum
  change ¬ (u * p * q).Weird
  have hu : u = 2661841688030525 := rfl
  have hs : (∑ d ∈ u.divisors, d) = 5306389403073984 :=
    (divisorSum_eq pilotCoordinates).symm.trans rfl
  have hT : (∑ d ∈ u.properDivisors, d) = 2644547715043459 := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hs
    omega
  have hvalid : PrimeCoordinates (pilotBox.minimum ++ [(p, 1), (q, 1)]) := by
    constructor
    · intro x hx
      rcases List.mem_append.mp hx with h | h
      · exact pilotCoordinates.1 x h
      · simp at h
        rcases h with rfl | rfl <;> assumption
    · rw [List.pairwise_append]
      refine ⟨pilotCoordinates.2, by simpa using hpq, ?_⟩
      intro x hx y hy
      have hx23 : x.1 ≤ 23 := by
        simp [pilotBox, Box.minimum, Slot.minimum] at hx
        rcases hx with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide
      simp at hy
      rcases hy with rfl | rfl <;> dsimp <;> omega
  have fresh {r : ℕ} (hr : r.Prime) (hrLo : 307 ≤ r) : u.Coprime r := by
    apply Nat.Coprime.symm
    apply hr.coprime_iff_not_dvd.mpr
    intro hd
    obtain ⟨x, hx, he⟩ := coordinatePrime_dvd_exists hr pilotCoordinates.1 hd
    simp [pilotBox, Box.minimum, Slot.minimum] at hx
    rcases hx with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> simp at he <;> omega
  have hseed := prefixCoverFromData (b := pilotBox) (G := 4) (k := 5) pilotCoordinates
    (by decide +kernel) (by decide) (by decide) (by decide) (by decide +kernel) (by decide)
  change Covered u.properDivisors 28 (divisorSum pilotBox.minimum - u - 28) ∧
    pilotCover.seed.Nodup ∧ pilotCover.seed.toFinset ⊆ u.properDivisors at hseed
  have hc := hseed.1
  rw [divisorSum_eq pilotCoordinates, Nat.sum_divisors_eq_sum_properDivisors_add_self] at hc
  change Covered u.properDivisors 28
    ((∑ d ∈ u.properDivisors, d) + u - u - 28) at hc
  rw [Nat.add_sub_cancel] at hc
  have hDense : DenseLowSums u.properDivisors 28 4 :=
    (lowDensityOk_sound hseed.2.1 (by decide +kernel)).mono hseed.2.2
  have hTail : knownTailLiftOk 28 4 pilotBox.minimum [(p, 1), (q, 1)] = true := by
    simp only [knownTailLiftOk, Bool.and_eq_true, decide_eq_true_eq]
    rw [number_append, divisorSum_append]
    rw [show divisorSum [(p, 1)] = 1 + p by simp [divisorSum, powerSum],
      show number [(p, 1)] = p by simp [number]]
    change (p * 4 + 56 ≤ 2644547715043459 + 1 ∧
        2661841688030525 + 56 ≤ (p + 1) * 2644547715043459 + 1) ∧
      (q * 4 + 56 ≤ 5306389403073984 * (1 + p) - 2661841688030525 * p + 1 ∧
        2661841688030525 * p + 56 ≤
          (q + 1) * (5306389403073984 * (1 + p) - 2661841688030525 * p) + 1) ∧
      True
    rw [show 5306389403073984 * (1 + p) - 2661841688030525 * p =
        2644547715043459 * p + 5306389403073984 by omega]
    refine ⟨⟨by omega, by omega⟩, ⟨by omega, ?_⟩, trivial⟩
    have hmul := Nat.mul_le_mul_right (2644547715043459 * p + 5306389403073984)
      (show 2 ≤ q + 1 by omega)
    omega
  have hFull := knownTailLiftOk_sound hvalid (by decide : 0 < 28) (by decide : 0 < 4)
    (by change 56 ≤ ∑ d ∈ u.properDivisors, d; rw [hT]; decide) hDense hc hTail
  have hnum : number (pilotBox.minimum ++ [(p, 1), (q, 1)]) = u * p * q := by
    rw [number_append]
    simp [number, u, Nat.mul_assoc]
  rw [hnum] at hFull
  refine twoTail_not_weird_of_cover_and_remainders hp hq hpq
    (fresh hp hlo) (fresh hq (by omega)) hdefp hdefq ?_ hFull ?_
  · calc
      28 ≤ u := by rw [hu]; decide
      _ ≤ u * p := Nat.le_mul_of_pos_right _ hp.pos
      _ ≤ u * p * q := Nat.le_mul_of_pos_right _ hq.pos
  · dsimp only
    intro e _ he
    have hform : p = 307 + 2 * ((p - 307) / 2) := by
      obtain ⟨k, hk⟩ := hpo
      omega
    have hi : (p - 307) / 2 ∈ List.range 153 := List.mem_range.mpr (by omega)
    have ok := List.all_eq_true.mp (List.all_eq_true.mp pilotRemainders _ hi) e
      (List.mem_range.mpr he)
    simp only [Bool.or_eq_true, decide_eq_true_eq] at ok
    rcases ok with ok | ok
    · left
      obtain ⟨t, ht, hsum⟩ := testBit_subsetBits hseed.2.1 ok
      have hpos : 0 < u := by rw [hu]; decide
      have hsub := properDivisors_subset_of_dvd (Nat.mul_pos (Nat.mul_pos hpos hp.pos) hq.pos)
        ((dvd_mul_right u p).trans (dvd_mul_right (u * p) q))
      exact ⟨t, ht.trans (hseed.2.2.trans hsub), hsum⟩
    · right
      rw [← hform] at ok
      rw [hs, hu]
      exact ok

#print axioms fangTwoTailPilot_not_weird

private theorem coordinates_eq_of_fixed {ss : List Slot} {xs : Coordinates}
    (h : List.Forall₂ Slot.Fits ss xs) (hf : ∀ s ∈ ss, s.fixed = true) :
    xs = ss.map Slot.minimum := by
  induction h with
  | nil => rfl
  | @cons s x ss xs hx _ ih =>
    have hx' : x = s.minimum := Prod.ext hx.2.1.symm (hx.2.2.2 (hf s (by simp))).symm
    rw [List.map_cons, hx', ih (fun t ht => hf t (List.mem_cons_of_mem _ ht))]

set_option maxHeartbeats 0 in
theorem fangTwoTailPilot_box_closed : pilotBox.ClosedBelow (10 ^ 21) := by
  intro xs ys ⟨hfit, htail, hlen⟩ hv hsize hw hproper
  have hxs : xs = pilotBox.minimum := coordinates_eq_of_fixed hfit (by
    intro s hs
    simp [pilotBox] at hs
    rcases hs with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> rfl)
  subst xs
  obtain ⟨⟨p, a⟩, ⟨q, b⟩, rfl⟩ := List.length_eq_two.mp hlen
  obtain ⟨_, _, hp, hpo, ha, hpq, _, hq, _, hb, _⟩ := htail
  let u := 2661841688030525
  let n := u * p ^ a * q ^ b
  have hnum : number (pilotBox.minimum ++ [(p, a), (q, b)]) = n := by
    rw [number_append]
    change u * (p ^ a * (q ^ b * 1)) = n
    simp [n, Nat.mul_assoc]
  rw [hnum] at hsize hw hproper
  have hum : 0 < u := by decide
  have hpa : p ≤ p ^ a := by simpa using Nat.pow_le_pow_right hp.pos ha
  have hqb : q ≤ q ^ b := by simpa using Nat.pow_le_pow_right hq.pos hb
  have hdefp : (u * p).Deficient := by
    apply hproper
    refine Nat.mem_properDivisors.mpr ⟨?_, ?_⟩
    · exact (Nat.mul_dvd_mul_left u (dvd_pow_self p ha.ne')).trans (dvd_mul_right _ _)
    · exact (Nat.mul_le_mul_left u hpa).trans_lt
        (lt_mul_of_one_lt_right (Nat.mul_pos hum (pow_pos hp.pos _)) (hq.one_lt.trans_le hqb))
  have hdefq : (u * q).Deficient := by
    apply hproper
    refine Nat.mem_properDivisors.mpr ⟨?_, ?_⟩
    · rw [show n = u * q ^ b * p ^ a by dsimp [n]; ac_rfl]
      exact (Nat.mul_dvd_mul_left u (dvd_pow_self q hb.ne')).trans (dvd_mul_right _ _)
    · rw [show n = u * q ^ b * p ^ a by dsimp [n]; ac_rfl]
      exact (Nat.mul_le_mul_left u hqb).trans_lt
        (lt_mul_of_one_lt_right (Nat.mul_pos hum (pow_pos hq.pos _)) (hp.one_lt.trans_le hpa))
  have hp307 : 307 ≤ p := by
    have hcoords : PrimeCoordinates (pilotBox.minimum ++ [(p, 1)]) := by
      obtain ⟨hpr, hord⟩ := hv
      rw [List.pairwise_append] at hord
      refine ⟨?_, List.pairwise_append.mpr ⟨hord.1, by simp, ?_⟩⟩
      · intro x hx
        rcases List.mem_append.mp hx with h | h
        · exact pilotCoordinates.1 x h
        · obtain rfl := List.mem_singleton.mp h
          exact hp
      · intro x hx y hy
        obtain rfl := List.mem_singleton.mp hy
        exact hord.2.2 x hx (p, a) (by simp)
    have hd := (deficient_iff_divisorSum_lt hcoords).mp (by
      rw [number_append]
      rw [show number [(p, 1)] = p by simp [number]]
      exact hdefp)
    rw [divisorSum_append, number_append] at hd
    rw [show divisorSum [(p, 1)] = 1 + p by simp [divisorSum, powerSum],
      show number [(p, 1)] = p by simp [number]] at hd
    change 5306389403073984 * (1 + p) < 2 * (2661841688030525 * p) at hd
    omega
  have hp611 : p ≤ 611 := by
    by_contra! h
    have hn : u * 612 * 614 ≤ n :=
      Nat.mul_le_mul (Nat.mul_le_mul_left u ((show 612 ≤ p by omega).trans hpa))
        ((show 614 ≤ q from by omega).trans hqb)
    exact hsize.not_ge ((by decide : 10 ^ 21 ≤ u * 612 * 614).trans hn)
  have hq1223 : q ≤ 1223 := by
    by_contra! h
    have hn : u * 307 * 1224 ≤ n :=
      Nat.mul_le_mul (Nat.mul_le_mul_left u (hp307.trans hpa)) ((show 1224 ≤ q by omega).trans hqb)
    exact hsize.not_ge ((by decide : 10 ^ 21 ≤ u * 307 * 1224).trans hn)
  have ha1 : a = 1 := by
    by_contra h
    have hpa2 : 307 ^ 2 ≤ p ^ a := (Nat.pow_le_pow_left hp307 _).trans
      (Nat.pow_le_pow_right hp.pos (by omega))
    have hn : u * 307 ^ 2 * 309 ≤ n :=
      Nat.mul_le_mul (Nat.mul_le_mul_left u hpa2) ((show 309 ≤ q from by omega).trans hqb)
    exact hsize.not_ge ((by decide : 10 ^ 21 ≤ u * 307 ^ 2 * 309).trans hn)
  have hb1 : b = 1 := by
    by_contra h
    have hqb2 : 309 ^ 2 ≤ q ^ b := (Nat.pow_le_pow_left (show 309 ≤ q from by omega) _).trans
      (Nat.pow_le_pow_right hq.pos (by omega))
    have hn : u * 307 * 309 ^ 2 ≤ n :=
      Nat.mul_le_mul (Nat.mul_le_mul_left u (hp307.trans hpa)) hqb2
    exact hsize.not_ge ((by decide : 10 ^ 21 ≤ u * 307 * 309 ^ 2).trans hn)
  exact fangTwoTailPilot_not_weird hp hq hpo (by omega) hp307 hp611 hq1223 hdefp hdefq
    (by simpa [n, ha1, hb1] using hw)

#print axioms fangTwoTailPilot_box_closed

end OddWeirdSubproblems
