import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.FactorisationProperties

namespace OddWeird

private def sigma (n : ℕ) := ∑ d ∈ n.divisors, d

private theorem sigma_lt_twice {n : ℕ} (h : n.Deficient) : sigma n < 2*n := by
  unfold Nat.Deficient at h
  unfold sigma
  rw [Nat.sum_divisors_eq_sum_properDivisors_add_self]
  omega

/-- Deleting one copy of p bounds the excess by the divisor sum with
the whole p-power removed. -/
theorem excessBound {m p a e : ℕ} (hp : p.Prime) (hc : m.Coprime p)
    (hdef : (m*p^a).Deficient) (hmdef : m.Deficient)
    (he : (∑ d ∈ (m*p^(a+1)).divisors, d) = 2*(m*p^(a+1)) + e) :
    e < 2*m := by
  have recurrence : sigma (p^(a+1)) = p*sigma (p^a)+1 := by
    unfold sigma
    rw [Nat.sum_divisors_prime_pow hp, Nat.sum_divisors_prime_pow hp, geom_sum_succ]
  have h1 : sigma (m*p^a) = sigma m * sigma (p^a) :=
    (hc.pow_right a).sum_divisors_mul
  have h2 : sigma (m*p^(a+1)) = sigma m * sigma (p^(a+1)) :=
    (hc.pow_right (a+1)).sum_divisors_mul
  change sigma (m*p^(a+1)) = _ at he
  rw [h2, recurrence, Nat.mul_add, Nat.mul_one, pow_succ] at he
  have hstrict := Nat.mul_lt_mul_of_pos_right (sigma_lt_twice hdef) hp.pos
  rw [h1] at hstrict
  have hm := sigma_lt_twice hmdef
  grind

theorem excessNotDivisor {n e : ℕ} (hw : n.Weird) (he : e < n)
    (total : (∑ d ∈ n.properDivisors, d) = n+e) : ¬ e ∣ n := by
  intro hd
  have hsub : {e} ⊆ n.properDivisors :=
    Finset.singleton_subset_iff.mpr (Nat.mem_properDivisors.mpr ⟨hd,he⟩)
  have hsum := Finset.sum_sdiff (f := fun x : ℕ => x) hsub
  simp only [Finset.sum_singleton] at hsum
  exact hw.2 ⟨by omega, n.properDivisors \ {e}, Finset.sdiff_subset, by omega⟩

/-- Every full prime power in a minimal counterexample is strictly
smaller than n/gcd(n,e), with e its excess. -/
theorem primePowerBelowDenominator {m p a e : ℕ} (hp : p.Prime) (hc : m.Coprime p)
    (hdef : (m*p^a).Deficient) (hmdef : m.Deficient)
    (hw : (m*p^(a+1)).Weird)
    (he : (∑ d ∈ (m*p^(a+1)).divisors, d) = 2*(m*p^(a+1)) + e) :
    p^(a+1) < (m*p^(a+1)) / (m*p^(a+1)).gcd e := by
  let P := p^(a+1)
  let n := m*P
  let g := n.gcd e
  have heBound := excessBound hp hc hdef hmdef he
  have hP : 2 ≤ P := by
    dsimp [P]
    rw [pow_succ]
    have hpow := Nat.pow_pos hp.pos (n := a)
    have := Nat.mul_le_mul_right p hpow
    have := hp.two_le
    omega
  have htotal : (∑ d ∈ n.properDivisors, d) = n+e := by
    change (∑ d ∈ n.divisors, d) = 2*n+e at he
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at he
    omega
  have hnBound : 2*m ≤ n := by
    have := Nat.mul_le_mul_left m hP
    dsimp [n]
    grind
  have hnd := excessNotDivisor hw (lt_of_lt_of_le heBound hnBound) htotal
  have hnpos : 0 < n := by omega
  have hpos : 0 < e := by
    have ha : n < ∑ d ∈ n.properDivisors, d := hw.1
    omega
  obtain ⟨t, ht⟩ := Nat.gcd_dvd_right n e
  change e = g*t at ht
  have ht2 : 2 ≤ t := by
    by_contra! hh
    rcases (show t = 0 ∨ t = 1 by omega) with h | h
    · simp [h] at ht
      omega
    · have heq : e = g := by simpa [h] using ht
      exact hnd (heq ▸ Nat.gcd_dvd_left n e)
  have hgm : g < m := by
    have := Nat.mul_le_mul_left g ht2
    omega
  have hg := Nat.gcd_dvd_left n e
  have heqn : n/g*g = n := Nat.div_mul_cancel hg
  have hgpos : 0 < g := Nat.gcd_pos_of_pos_left e hnpos
  have hmul := Nat.mul_lt_mul_of_pos_right hgm (by omega : 0 < P)
  change P < n/g
  by_contra! hle
  have hh := Nat.mul_le_mul_right g hle
  change n/g*g = m*P at heqn
  grind

end OddWeird

namespace OddWeird

/-- A proper deficient factor whose primes are absent from the reduced
denominator must receive a prime factor from the other divisor sum. -/
theorem incomingFactor {u v : ℕ} (hu : 1 < u) (hd : u.Deficient) (hc : u.Coprime v)
    (hk : u.Coprime ((u*v) / (u*v).gcd (∑ d ∈ (u*v).divisors, d))) :
    ¬ u.Coprime (∑ d ∈ v.divisors, d) := by
  intro hcop
  let n := u*v
  let s := sigma n
  let g := n.gcd s
  let k := n/g
  change u.Coprime k at hk
  have hng : k*g=n := Nat.div_mul_cancel (Nat.gcd_dvd_left n s)
  obtain ⟨b, hb⟩ := Nat.gcd_dvd_right n s
  change s = g*b at hb
  have hnks : n ∣ k*s := ⟨b, by rw [hb, ← Nat.mul_assoc, hng]⟩
  have hus : u ∣ s := hk.dvd_of_dvd_mul_left ((dvd_mul_right u v).trans hnks)
  change u ∣ ∑ d ∈ (u*v).divisors, d at hus
  rw [hc.sum_divisors_mul] at hus
  have hud := hcop.dvd_of_dvd_mul_right hus
  have h1 := Nat.one_mem_properDivisors_iff_one_lt.mpr hu
  have hpos : 1 ≤ ∑ d ∈ u.properDivisors, d :=
    Finset.single_le_sum (fun x _ => Nat.zero_le x) h1
  have hlt := sigma_lt_twice hd
  obtain ⟨a, ha⟩ := hud
  have htotal := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := u)
  change (∑ d ∈ u.divisors, d) < 2*u at hlt
  by_cases h : 2 ≤ a
  · have := Nat.mul_le_mul_left u h
    grind
  · have : a=0 ∨ a=1 := by omega
    rcases this with hz | ho
    · rw [hz, Nat.mul_zero] at ha
      omega
    · rw [ho, Nat.mul_one] at ha
      omega

end OddWeird
