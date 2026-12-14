import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.LSeries.PrimesInAP

namespace OddWeird

/-- If the divisors below the top layer carry total weight less than k,
a subset summing to n*k would have to come entirely from the top layer. -/
theorem weirdMultiply {n k : ℕ} (hw : n.Weird) (hk : 0 < k) (hc : n.Coprime k)
    (hsmall : (∑ i ∈ n.divisors, i) * (∑ j ∈ k.properDivisors, j) < k) :
    (n*k).Weird := by
  classical
  have hn : 0 < n := Nat.pos_of_ne_zero (fun he => Nat.not_weird_zero (he ▸ hw))
  have hnk := Nat.mul_pos hn hk
  refine ⟨hw.1.of_dvd (dvd_mul_right n k) hnk.ne', ?_⟩
  rintro ⟨_, t, ht, htSum⟩
  let A := n.divisors.image (· * k)
  let u := n.properDivisors.filter (fun i => i*k ∈ t)
  let v := u.image (· * k)
  have hA : A ⊆ (n*k).divisors := by
    intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    exact Nat.mem_divisors.mpr ⟨Nat.mul_dvd_mul_right (Nat.dvd_of_mem_divisors ha) k, hnk.ne'⟩
  have hv : v ⊆ t := by
    intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    exact (Finset.mem_filter.mp ha).2
  have hrem : t \ v ⊆ (n*k).divisors \ A := by
    intro x hx
    obtain ⟨hxt, hxv⟩ := Finset.mem_sdiff.mp hx
    refine Finset.mem_sdiff.mpr ⟨Nat.properDivisors_subset_divisors (ht hxt), ?_⟩
    intro hxa
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hxa
    apply hxv
    apply Finset.mem_image.mpr
    have hlt := (Nat.mem_properDivisors.mp (ht hxt)).2
    exact ⟨a, Finset.mem_filter.mpr ⟨Nat.mem_properDivisors.mpr
      ⟨Nat.dvd_of_mem_divisors ha, Nat.lt_of_mul_lt_mul_right hlt⟩, hxt⟩, rfl⟩
  have imageSum (z : Finset ℕ) :
      (∑ i ∈ z.image (· * k), i) = (∑ i ∈ z, i) * k := by
    rw [Finset.sum_image, Finset.sum_mul]
    intro a _ b _ hab
    exact mul_right_cancel₀ hk.ne' hab
  have hASum : (∑ i ∈ A, i) = _ := imageSum n.divisors
  have hvSum : (∑ i ∈ v, i) = _ := imageSum u
  have hleft := Finset.sum_sdiff (f := fun x : ℕ => x) hv
  have hright := Finset.sum_sdiff (f := fun x : ℕ => x) hA
  have hle := Finset.sum_le_sum_of_subset (f := fun x : ℕ => x) hrem
  rw [hc.sum_divisors_mul, Nat.sum_divisors_eq_sum_properDivisors_add_self (n := k),
    Nat.mul_add, hASum] at hright
  rw [htSum, hvSum] at hleft
  have hrest : (∑ i ∈ t \ v, i) < k := by omega
  have hu : (∑ i ∈ u, i) = n := by
    rcases lt_trichotomy (∑ i ∈ u, i) n with h | h | h
    · have hmore := Nat.mul_le_mul_right k (show (∑ i ∈ u, i)+1 ≤ n by omega)
      rw [Nat.add_mul, Nat.one_mul] at hmore
      omega
    · exact h
    · have := Nat.mul_lt_mul_of_pos_right h hk
      omega
  exact hw.2 ⟨hn, u, Finset.filter_subset _ _, hu⟩

theorem existsIffInfinite :
    (∃ n : ℕ, n.Weird ∧ Odd n) ↔ Set.Infinite {n : ℕ | n.Weird ∧ Odd n} := by
  constructor
  · rintro ⟨n, hw, ho⟩
    rw [Set.infinite_iff_exists_gt]
    intro bound
    let s := ∑ d ∈ n.divisors, d
    obtain ⟨p, hpbig, hp⟩ := Nat.exists_infinite_primes (bound + n + s + 3)
    have hn : 0 < n := Nat.pos_of_ne_zero (fun he => Nat.not_weird_zero (he ▸ hw))
    have hc := (hp.coprime_iff_not_dvd.mpr
      (fun hd => (Nat.le_of_dvd hn hd).not_gt (by omega))).symm
    have hk : s * (∑ d ∈ p.properDivisors, d) < p := by
      rw [Nat.sum_properDivisors_eq_one_iff_prime.mpr hp, Nat.mul_one]
      omega
    refine ⟨n*p, ⟨weirdMultiply hw hp.pos hc hk, ho.mul (hp.odd_of_ne_two (by omega))⟩, ?_⟩
    have := Nat.mul_le_mul_right p (show 1 ≤ n by omega)
    simp only [Nat.one_mul] at this
    omega
  · intro h
    exact h.nonempty

/-- For a modulus coprime to a witness, prime multiplication puts odd
weird numbers in every invertible residue class, above every bound. -/
theorem witnessesInUnits {n q : ℕ} [NeZero q] (hw : n.Weird) (ho : Odd n)
    (hcq : n.Coprime q) (a : (ZMod q)ˣ) (bound : ℕ) :
    ∃ N > bound, N.Weird ∧ Odd N ∧ (N : ZMod q) = a := by
  let u := (ZMod.isUnit_iff_coprime n q).mpr hcq
  let s := ∑ d ∈ n.divisors, d
  obtain ⟨p, hbig, hp, hmod⟩ := Nat.forall_exists_prime_gt_and_eq_mod
    (u.unit⁻¹ * a).isUnit (bound + n + s + 3)
  have hn : 0 < n := Nat.pos_of_ne_zero (fun he => Nat.not_weird_zero (he ▸ hw))
  have hcop := (hp.coprime_iff_not_dvd.mpr
    (fun hd => (Nat.le_of_dvd hn hd).not_gt (by omega))).symm
  have hk : s * (∑ d ∈ p.properDivisors, d) < p := by
    rw [Nat.sum_properDivisors_eq_one_iff_prime.mpr hp, Nat.mul_one]
    omega
  have hle := Nat.mul_le_mul_right p (show 1 ≤ n by omega)
  simp only [Nat.one_mul] at hle
  refine ⟨n*p, by omega, weirdMultiply hw hp.pos hcop hk,
    ho.mul (hp.odd_of_ne_two (by omega)), ?_⟩
  rw [Nat.cast_mul, hmod]
  calc
    _ = (u.unit : ZMod q) * ↑(u.unit⁻¹ * a) :=
      congrArg (· * (↑(u.unit⁻¹ * a) : ZMod q)) u.unit_spec.symm
    _ = _ := congrArg (fun v : (ZMod q)ˣ => (v : ZMod q)) (mul_inv_cancel_left u.unit a)

/-- Any witness gives arbitrarily large witnesses with prime denominator
when the abundancy index is written in lowest terms. -/
theorem witnessesWithPrimeDenominator {n : ℕ} (hw : n.Weird) (ho : Odd n)
    (bound : ℕ) :
    ∃ N > bound, N.Weird ∧ Odd N ∧ (N / N.gcd (∑ d ∈ N.divisors, d)).Prime := by
  have hn : 0 < n := Nat.pos_of_ne_zero (fun he => Nat.not_weird_zero (he ▸ hw))
  let : NeZero n := ⟨hn.ne'⟩
  let s := ∑ d ∈ n.divisors, d
  obtain ⟨p, hbig, hp, hmod⟩ := Nat.forall_exists_prime_gt_and_eq_mod
    (isUnit_neg_one : IsUnit (-1 : ZMod n)) (bound + s + n + 3)
  have hcop := (hp.coprime_iff_not_dvd.mpr
    (fun hd => (Nat.le_of_dvd hn hd).not_gt (by omega))).symm
  have hk : s * (∑ d ∈ p.properDivisors, d) < p := by
    rw [Nat.sum_properDivisors_eq_one_iff_prime.mpr hp, Nat.mul_one]
    omega
  have hle := Nat.mul_le_mul_right p (show 1 ≤ n by omega)
  simp only [Nat.one_mul] at hle
  refine ⟨n*p, by omega, weirdMultiply hw hp.pos hcop hk,
    ho.mul (hp.odd_of_ne_two (by omega)), ?_⟩
  have hdiv : n ∣ p+1 := by
    apply Nat.modEq_zero_iff_dvd.mp
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    simp [hmod]
  obtain ⟨j, hj⟩ := hdiv
  have hsig : (∑ d ∈ (n*p).divisors, d) = n*(s*j) := by
    rw [hcop.sum_divisors_mul, hp.sum_divisors]
    change s*(p+1)=_
    rw [hj]
    ac_rfl
  have hps : p.Coprime s := hp.coprime_iff_not_dvd.mpr (by
    have hs : 0 < s := by
      have hpos := hw.1
      rw [Nat.abundant_iff_sum_divisors] at hpos
      change 2*n < s at hpos
      omega
    exact fun h => (Nat.le_of_dvd hs h).not_gt (by omega))
  have hpj : p.Coprime j := hp.coprime_iff_not_dvd.mpr (by
    intro h
    have hdvd : p ∣ p+1 := hj ▸ dvd_mul_of_dvd_right h n
    exact hp.not_dvd_one ((Nat.dvd_add_right (dvd_refl p)).mp hdvd))
  rw [hsig, Nat.gcd_mul_left, (hps.mul_right hpj).gcd_eq_one, Nat.mul_one,
    Nat.mul_div_cancel_left _ hn]
  exact hp

end OddWeird
