import PrimitiveLastGap

namespace OddWeird

set_option maxRecDepth 20000 in
set_option maxHeartbeats 4000000 in
/-- The stride-three core used in the last-gap obstruction. -/
theorem properCoverage105 {z : ℕ} (hz : z ≤ 29) :
    AttainedSum (105 : ℕ).properDivisors (3*z) := by
  have h : ∀ z ∈ Finset.range 30, ∃ S ∈ (105 : ℕ).properDivisors.powerset,
      ∑ x ∈ S, x = 3*z := by decide
  obtain ⟨S,hS,hzS⟩ := h z (Finset.mem_range.mpr (by omega))
  exact ⟨S, Finset.mem_powerset.mp hS, hzS⟩

/-- At the 105 core the normalized last-gap deficiency is two.
The cofactor is forced into one residue class, and its divisor sum avoids
the primes five and seven. -/
theorem lastGap105Equation {u U d : ℕ}
    (hdef : 64*U+d=70*u) (hd : 0<d) (hgap : 29*d<64) :
    35*u=32*U+1 ∧ u%32=11 ∧ Nat.Coprime U 35 := by
  have heq : 35*u=32*U+1 := by omega
  refine ⟨heq, by omega, ?_⟩
  change U.gcd 35 = 1
  have hl : U.gcd 35 ∣ 32*U := (Nat.gcd_dvd_left U 35).trans (dvd_mul_left U 32)
  have hr : U.gcd 35 ∣ 35*u := (Nat.gcd_dvd_right U 35).trans (dvd_mul_right 35 u)
  rw [heq] at hr
  exact Nat.dvd_one.mp ((Nat.dvd_add_iff_right hl).mpr hr)

/-- A covered cofactor below a final prime in the 105 family must solve
an exact divisor-sum equation and lie in the residue class eleven mod 32. -/
theorem primitiveLastGap105 {u q a : ℕ} (hq : q.Prime) (ha : 0<a)
    (hfu : Nat.Coprime 105 u) (hfq : Nat.Coprime 105 q) (huq : u.Coprime q)
    (hcover : ∀ z ≤ 29 * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ 29) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hw : (105*u*q^a).Weird)
    (hprimitive : ∀ t ∈ (105*u*q^a).properDivisors, t.Deficient) :
    let U := ∑ t ∈ u.divisors, t
    29*U+1<q ∧ 35*u=32*U+1 ∧ u%32=11 ∧ Nat.Coprime U 35 := by
  let U := ∑ t ∈ u.divisors, t
  have hu : 0 < 105*u := Nat.pos_of_mul_pos_right hw.1.pos
  have hpow : 1 < q^a := one_lt_pow₀ hq.one_lt (by omega)
  have hlt : 105*u < 105*u*q^a := by simpa using Nat.mul_lt_mul_of_pos_left hpow hu
  have hdef := hprimitive (105*u) (Nat.mem_properDivisors.mpr ⟨dvd_mul_right _ _, hlt⟩)
  have hsum : (∑ t ∈ (105:ℕ).divisors,t) = 192 := by decide
  have hsmall : (∑ t ∈ (105*u).divisors,t) < 2*(105*u) := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self]
    change (∑ t ∈ (105 * u).properDivisors, t) < 105*u at hdef
    omega
  rw [hfu.sum_divisors_mul, hsum] at hsmall
  change 192*U < 2*(105*u) at hsmall
  let d := 70*u-64*U
  have hd : 64*U+d=70*u := by dsimp [d]; omega
  have hbase : CoversProperMultiples 105 3 := by
    intro z hz
    have hproper : (∑ x ∈ (105:ℕ).properDivisors, x)=87 := by decide
    rw [hproper] at hz
    exact properCoverage105 (by omega)
  obtain ⟨hgap,hbound⟩ := primitiveLastGapDeficiencyBound (g:=3) (F:=35) (H:=29)
    (by decide) hq hfu hfq huq rfl hsum hbase hcover hd hw hprimitive
  exact ⟨hgap, lastGap105Equation hd (by omega) hbound⟩

end OddWeird
