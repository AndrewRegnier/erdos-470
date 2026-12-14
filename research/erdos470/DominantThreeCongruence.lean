import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity
import Mathlib.Tactic.LinearCombination

namespace OddWeird

private theorem cast_sum_divisors_prime_even_power {r p a : ℕ} (hp : p.Prime) :
    ((∑ d ∈ (p ^ (2 * a)).divisors, d : ℕ) : ZMod r) =
      ∑ i ∈ Finset.range (2 * a + 1), (p : ZMod r) ^ i := by
  simp only [Nat.sum_divisors_prime_pow hp, Nat.cast_sum, Nat.cast_pow]

private theorem oneOrSevenMul : ∀ u v : ZMod 8,
    u = 1 ∨ u = 7 → v = 1 ∨ v = 7 → u * v = 1 ∨ u * v = 7 := by decide

private theorem oneOrSevenPow {u : ZMod 8} (hu : u = 1 ∨ u = 7) (a : ℕ) :
    u ^ a = 1 ∨ u ^ a = 7 := by
  induction a with
  | zero => exact Or.inl (pow_zero u)
  | succ a ih => rw [pow_succ]; exact oneOrSevenMul _ _ ih hu

/-- The square equation for a dominant prime at excess three, together with
the prime's one modulo eight branch, forces it to be one modulo sixteen. -/
theorem dominantExcessThreePrimeModSixteen {p x a : ℕ} (hp : p.Prime) (hp8 : p % 8 = 1)
    (he : (∑ d ∈ (p ^ (2 * a)).divisors, d) = 2 * x ^ 2 + 3 * p) :
    p % 16 = 1 := by
  let u := (p + 1) / 2
  have hu : p + 1 = 2 * u := by dsimp [u]; omega
  have hu4 : u % 4 = 1 := by omega
  have huo : Odd u := Nat.odd_iff.mpr (by omega)
  have hu0 : u ≠ 0 := by omega
  have hr8 : ∀ r ∈ u.primeFactors, (r : ZMod 8) = 1 ∨ (r : ZMod 8) = 7 := by
    intro r hr
    obtain ⟨hrp, hrd, _⟩ := Nat.mem_primeFactors.mp hr
    have hr2 : r ≠ 2 := by
      intro h
      subst r
      exact (by decide : ¬ Odd (2 : ℕ)) (huo.of_dvd_nat hrd)
    let : Fact r.Prime := ⟨hrp⟩
    have hrd' : r ∣ p + 1 := by rw [hu]; exact dvd_mul_of_dvd_right hrd 2
    have hz0 := (ZMod.natCast_eq_zero_iff (p + 1) r).2 hrd'
    push_cast at hz0
    have hz : (p : ZMod r) = -1 := eq_neg_of_add_eq_zero_left hz0
    have hs := congrArg (fun n : ℕ => (n : ZMod r)) he
    rw [cast_sum_divisors_prime_even_power hp] at hs
    push_cast at hs
    have hne : ¬ Even (2 * a + 1) := by
      rintro ⟨b, hb⟩
      omega
    rw [hz, neg_one_geom_sum, if_neg hne] at hs
    have htwo : (2 : ZMod r) ≠ 0 := by
      intro h
      have hdiv := (ZMod.natCast_eq_zero_iff 2 r).mp (by exact_mod_cast h)
      exact hr2 ((Nat.dvd_prime Nat.prime_two).mp hdiv |>.resolve_left hrp.ne_one)
    have hsq : (x : ZMod r) ^ 2 = 2 := by
      apply mul_left_cancel₀ htwo
      linear_combination -hs
    rcases (ZMod.exists_sq_eq_two_iff hr2).mp ⟨(x : ZMod r), by rw [← hsq, pow_two]⟩ with h | h
    · exact Or.inl ((ZMod.natCast_eq_natCast_iff r 1 8).2 h)
    · exact Or.inr ((ZMod.natCast_eq_natCast_iff r 7 8).2 h)
  have hu8 : (u : ZMod 8) = 1 ∨ (u : ZMod 8) = 7 := by
    rw [← Nat.prod_factorization_pow_eq_self hu0,
      Nat.prod_factorization_eq_prod_primeFactors, Nat.cast_prod]
    apply Finset.prod_induction _ (fun z : ZMod 8 => z = 1 ∨ z = 7)
    · exact oneOrSevenMul
    · exact Or.inl rfl
    · intro r hr
      simpa using oneOrSevenPow (hr8 r hr) (u.factorization r)
  rcases hu8 with h | h
  · have := (ZMod.natCast_eq_natCast_iff u 1 8).1 h
    change u % 8 = 1 at this
    omega
  · have := (ZMod.natCast_eq_natCast_iff u 7 8).1 h
    change u % 8 = 7 at this
    omega

/-- When the dominant prime is one modulo twenty-four, its square equation
forces the prime to be one modulo forty-eight and the half exponent to be
two modulo twenty-four. -/
theorem dominantExcessThreePrimeAndExponent {p x a : ℕ} (hp : p.Prime) (hp24 : p % 24 = 1)
    (hx : Odd x) (hx3 : ¬ 3 ∣ x)
    (he : (∑ d ∈ (p ^ (2 * a)).divisors, d) = 2 * x ^ 2 + 3 * p) :
    p % 48 = 1 ∧ a % 24 = 2 := by
  have hp16 := dominantExcessThreePrimeModSixteen hp (by omega) he
  have h3 := congrArg (fun n : ℕ => (n : ZMod 3)) he
  rw [cast_sum_divisors_prime_even_power hp] at h3
  push_cast at h3
  have hp3 : (p : ZMod 3) = 1 :=
    (ZMod.natCast_eq_natCast_iff p 1 3).2 (by change p % 3 = 1; omega)
  have hx3' : (x : ZMod 3) ≠ 0 := (ZMod.natCast_eq_zero_iff x 3).not.mpr hx3
  have hx3sq := (by decide : ∀ z : ZMod 3, z ≠ 0 → 2 * z ^ 2 + 3 = 2) _ hx3'
  rw [hp3] at h3
  simp only [one_pow, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one] at h3
  have h3mod : (2 * a + 1) % 3 = 2 := (ZMod.natCast_eq_natCast_iff _ 2 3).1
    (h3.trans hx3sq)
  have h16 := congrArg (fun n : ℕ => (n : ZMod 16)) he
  rw [cast_sum_divisors_prime_even_power hp] at h16
  push_cast at h16
  have hp16' : (p : ZMod 16) = 1 :=
    (ZMod.natCast_eq_natCast_iff p 1 16).2 hp16
  have hx16sq : (2 : ZMod 16) * (x : ZMod 16) ^ 2 + 3 = 5 := by
    obtain ⟨b, hb⟩ := hx
    rw [hb]
    push_cast
    exact (by decide : ∀ z : ZMod 16, 2 * (2*z+1) ^ 2 + 3 = 5) _
  rw [hp16'] at h16
  simp only [one_pow, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one] at h16
  have h16mod : (2 * a + 1) % 16 = 5 := (ZMod.natCast_eq_natCast_iff _ 5 16).1
    (h16.trans hx16sq)
  omega

end OddWeird
