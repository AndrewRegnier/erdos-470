import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.IntervalCases
import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc

namespace OddWeird

theorem weirdOfMissingExcess {n e : ℕ} (he : 0 < e)
    (heq : ∑ d ∈ n.divisors, d = 2 * n + e)
    (hmiss : ∀ t ⊆ n.properDivisors, ∑ d ∈ t, d ≠ e) : n.Weird := by
  refine ⟨Nat.abundant_iff_sum_divisors.mpr (by omega), ?_⟩
  rintro ⟨_, s, hs, hsum⟩
  have hc := Finset.sum_sdiff (f := fun d : ℕ => d) hs
  rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at heq
  exact hmiss (n.properDivisors \ s) Finset.sdiff_subset (by omega)

theorem weirdOfSmallExcess {n e : ℕ} (he : 1 < e)
    (heq : ∑ d ∈ n.divisors, d = 2 * n + e)
    (hsmall : ∀ d ∈ n.properDivisors, d ≤ e → d = 1) : n.Weird := by
  apply weirdOfMissingExcess (by omega) heq
  intro t ht hs
  have ht1 : t ⊆ {1} := by
    intro d hd
    have hle : d ≤ ∑ x ∈ t, x := Finset.single_le_sum (fun x _ => Nat.zero_le x) hd
    simp [hsmall d (ht hd) (by omega)]
  have hle := Finset.sum_le_sum_of_subset (f := fun d : ℕ => d) ht1
  simp only [Finset.sum_singleton] at hle
  omega

theorem oddWeirdOfExcessTwo {n : ℕ} (ho : Odd n)
    (heq : ∑ d ∈ n.divisors, d = 2 * n + 2) : n.Weird ∧ Odd n := by
  refine ⟨weirdOfSmallExcess (by decide) heq ?_, ho⟩
  intro d hd hle
  obtain ⟨k, hk⟩ := ho.of_dvd_nat (Nat.mem_properDivisors.mp hd).1
  omega

/-- A gap between the total divisor sum of a base and the first new prime
certifies weirdness whenever the actual excess lies in that gap. -/
theorem weirdOfExcessBelowNewPrimes {m k e : ℕ} (hm : m ≠ 0)
    (hgap : (∑ d ∈ m.divisors, d) < e)
    (hlarge : ∀ q : ℕ, q.Prime → q ∣ k → e < q)
    (hs : (∑ d ∈ (m * k).divisors, d) = 2 * (m * k) + e) : (m * k).Weird := by
  apply weirdOfMissingExcess (by omega) hs
  intro t ht heq
  have hsub : t ⊆ m.divisors := by
    intro d hd
    have hpos := Nat.pos_of_mem_properDivisors (ht hd)
    have hle : d ≤ e := by
      rw [← heq]
      exact Finset.single_le_sum (f := fun i : ℕ => i) (fun i _ => Nat.zero_le i) hd
    have hc : d.Coprime k := Nat.coprime_of_dvd fun q hq hqd hqk =>
      (hlarge q hq hqk).not_ge ((Nat.le_of_dvd hpos hqd).trans hle)
    exact Nat.mem_divisors.mpr
      ⟨hc.dvd_of_dvd_mul_right (Nat.mem_properDivisors.mp (ht hd)).1, hm⟩
  have hbound := Finset.sum_le_sum_of_subset (f := fun d : ℕ => d) hsub
  omega

/-- An odd almost-perfect number m gives an odd weird number when m+2
is prime and m is large enough for the excess m-3 to be positive. -/
theorem almostPerfectExtension {m p : ℕ} (hm : 3 < m) (ho : Odd m)
    (hs : (∑ d ∈ m.divisors, d) + 1 = 2*m)
    (hgap : p = m+2) (hp : p.Prime) : (m*p).Weird ∧ Odd (m*p) := by
  have cop {d : ℕ} (hd : 0 < d) (hlt : d < p) : d.Coprime p :=
    (hp.coprime_iff_not_dvd.mpr (fun h => (Nat.le_of_dvd hd h).not_gt hlt)).symm
  have hsp : ∑ d ∈ p.divisors, d = 1+p := by
    rw [hp.divisors]
    simp [Ne.symm hp.ne_one]
  have hsig := (cop (by omega : 0 < m) (by omega)).sum_divisors_mul
  rw [hsp] at hsig
  have heq : ∑ d ∈ (m*p).divisors, d = 2*(m*p)+(m-3) := by
    have h := congrArg (fun x : ℕ => x * (1+p)) hs
    simp only [Nat.add_mul, Nat.one_mul] at h
    rw [hsig]
    have ht : m-3+3=m := by omega
    grind
  refine ⟨weirdOfMissingExcess (by omega) heq ?_, ho.mul (by
    obtain ⟨k, hk⟩ := ho
    exact ⟨k+1, by omega⟩)⟩
  intro t ht hsum
  have hsub : t ⊆ m.properDivisors := by
    intro d hd
    have hle : d ≤ ∑ x ∈ t, x := Finset.single_le_sum (fun x _ => Nat.zero_le x) hd
    have hpos := Nat.pos_of_mem_properDivisors (ht hd)
    have hdvd := (Nat.mem_properDivisors.mp (ht hd)).1
    exact Nat.mem_properDivisors.mpr
      ⟨(cop hpos (by omega)).dvd_of_dvd_mul_right hdvd, by omega⟩
  have htotal := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := m)
  have hcomp := Finset.sum_sdiff (f := fun d : ℕ => d) hsub
  let c := m.properDivisors \ t
  have htwo : ∑ d ∈ c, d = 2 := by dsimp [c]; omega
  have hc : c ⊆ {1} := by
    intro d hd
    have hle : d ≤ ∑ x ∈ c, x := Finset.single_le_sum (fun x _ => Nat.zero_le x) hd
    have hdvd := (Nat.mem_properDivisors.mp (Finset.mem_sdiff.mp hd).1).1
    obtain ⟨k,hk⟩ := ho.of_dvd_nat hdvd
    simp only [Finset.mem_singleton]
    omega
  have hh := Finset.sum_le_sum_of_subset (f := fun d : ℕ => d) hc
  simp only [Finset.sum_singleton] at hh
  omega

/-- A subset attaining the excess gives a complementary representation. -/
theorem pseudoperfectOfRepresentedExcess {n e : ℕ} (hn : 0 < n)
    (he : ∑ d ∈ n.divisors, d = 2 * n + e)
    {t : Finset ℕ} (ht : t ⊆ n.properDivisors) (hs : ∑ d ∈ t, d = e) :
    n.Pseudoperfect := by
  refine ⟨hn, n.properDivisors \ t, Finset.sdiff_subset, ?_⟩
  have hc := Finset.sum_sdiff (f := fun d : ℕ => d) ht
  rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at he
  omega

theorem oddWeirdIffOfExcessFour {n : ℕ} (ho : Odd n)
    (he : ∑ d ∈ n.divisors, d = 2*n+4) : n.Weird ↔ ¬3 ∣ n := by
  constructor
  · intro hw hd
    have hn : 3 < n := by
      by_contra! h
      interval_cases n <;> revert he <;> decide
    apply hw.2
    apply pseudoperfectOfRepresentedExcess (by omega) he (t := {1,3})
    · intro d h
      simp only [Finset.mem_insert, Finset.mem_singleton] at h
      rcases h with rfl | rfl <;> exact Nat.mem_properDivisors.mpr ⟨by simp_all, by omega⟩
    · decide
  · intro h3
    apply weirdOfSmallExcess (by decide) he
    intro d hd hle
    obtain ⟨dvd, _⟩ := Nat.mem_properDivisors.mp hd
    obtain ⟨k, hk⟩ := ho.of_dvd_nat dvd
    have : d ≠ 3 := by rintro rfl; exact h3 dvd
    omega

theorem oddWeirdIffOfExcessSix {n : ℕ} (ho : Odd n)
    (he : ∑ d ∈ n.divisors, d = 2*n+6) : n.Weird ↔ ¬5 ∣ n := by
  constructor
  · intro hw hd
    have hn : 5 < n := by
      by_contra! h
      interval_cases n <;> revert he <;> decide
    apply hw.2
    apply pseudoperfectOfRepresentedExcess (by omega) he (t := {1,5})
    · intro d h
      simp only [Finset.mem_insert, Finset.mem_singleton] at h
      rcases h with rfl | rfl <;> exact Nat.mem_properDivisors.mpr ⟨by simp_all, by omega⟩
    · decide
  · intro h5
    apply weirdOfMissingExcess (by decide) he
    intro t ht hs
    have ht' : t ⊆ {1,3} := by
      intro d hd
      have dvd := (Nat.mem_properDivisors.mp (ht hd)).1
      obtain ⟨k, hk⟩ := ho.of_dvd_nat dvd
      have hle : d ≤ ∑ x ∈ t, x :=
        Finset.single_le_sum (fun x _ => Nat.zero_le x) hd
      have : d ≠ 5 := by rintro rfl; exact h5 dvd
      simp only [Finset.mem_insert, Finset.mem_singleton]
      omega
    have hbound := Finset.sum_le_sum_of_subset (f := fun d : ℕ => d) ht'
    norm_num at hbound
    omega

/-- The affine divisor-sum equation at index three halves gives a witness
after multiplication by three when the cofactor is prime to fifteen. -/
theorem oddWeirdOfThreeHalves {m : ℕ} (ho : Odd m) (hc : m.Coprime 15)
    (he : 2 * (∑ d ∈ m.divisors, d) = 3 * (m + 1)) : (m*3).Weird ∧ Odd (m*3) := by
  have h3 : m.Coprime 3 := hc.of_dvd_right (by decide)
  have h5 : m.Coprime 5 := hc.of_dvd_right (by decide)
  have hs : (∑ d ∈ (m*3).divisors, d) = 2*(m*3)+6 := by
    rw [h3.sum_divisors_mul, show (∑ d ∈ (3 : ℕ).divisors, d) = 4 by decide]
    omega
  have hodd : Odd (m*3) := ho.mul (by decide)
  refine ⟨(oddWeirdIffOfExcessSix hodd hs).2 ?_, hodd⟩
  intro hd
  rcases Nat.prime_five.dvd_mul.mp hd with h | h
  · exact Nat.prime_five.not_dvd_one (h5 ▸ Nat.dvd_gcd h (dvd_refl 5))
  · exact (by decide : ¬5 ∣ 3) h

/-- An odd prime whose upper neighbor two steps away has deficiency two
gives an odd weird number, with excess exactly two. -/
theorem oddWeirdOfPrimeNeighborDeficiencyTwo {p : ℕ} (hp : p.Prime) (ho : Odd p)
    (hs : (∑ d ∈ (p+2).divisors, d) = 2*(p+1)) :
    (p*(p+2)).Weird ∧ Odd (p*(p+2)) := by
  have hc : p.Coprime (p+2) := by
    apply hp.coprime_iff_not_dvd.mpr
    intro h
    have hd : p ∣ 2 := (Nat.dvd_add_right (dvd_refl p)).mp h
    have hp2 := Nat.le_of_dvd (by decide : 0 < 2) hd
    have hlow := hp.two_le
    obtain ⟨i,hi⟩ := ho
    omega
  have hpo : Odd (p+2) := by
    obtain ⟨k,hk⟩ := ho
    exact ⟨k+1,by omega⟩
  apply oddWeirdOfExcessTwo (ho.mul hpo)
  rw [hc.sum_divisors_mul,hs,hp.divisors]
  simp [hp.ne_one.symm]
  ring

end OddWeird

namespace OddWeird

/-- An odd almost-perfect cofactor with 2m−3 prime has an excess-two
prime extension. -/
theorem oddWeirdOfAlmostPerfectDouble {m p : ℕ} (hm : 3<m) (ho : Odd m)
    (hp : p.Prime) (hgap : p+3=2*m) (hs : (∑ d ∈ m.divisors, d)+1=2*m) :
    (m*p).Weird ∧ Odd (m*p) := by
  have hc : m.Coprime p := (hp.coprime_iff_not_dvd.mpr
    (fun h => (Nat.le_of_dvd (by omega : 0<m) h).not_gt (by omega))).symm
  have hpo : Odd p := ⟨m-2,by omega⟩
  apply oddWeirdOfExcessTwo (ho.mul hpo)
  rw [hc.sum_divisors_mul,hp.divisors]
  simp [hp.ne_one.symm]
  nlinarith only [congrArg (·*(p+1)) hs,hgap]

end OddWeird

namespace OddWeird

/-- Conversely, a prime larger than its cofactor in an excess-two
integer determines an almost-perfect cofactor and the prime itself. -/
theorem almostPerfectOfDominantPrime {m p : ℕ} (hm : 1<m) (hlt : m<p)
    (hp : p.Prime) (he : (∑ d ∈ (m*p).divisors, d)=2*(m*p)+2) :
    (∑ d ∈ m.divisors, d)+1=2*m ∧ p+3=2*m := by
  have hc : m.Coprime p := (hp.coprime_iff_not_dvd.mpr
    (fun h => (Nat.le_of_dvd (by omega : 0<m) h).not_gt hlt)).symm
  rw [hc.sum_divisors_mul,hp.divisors] at he
  simp [hp.ne_one.symm] at he
  let s := ∑ d ∈ m.divisors, d
  change s * (1+p)=2*(m*p)+2 at he
  have hs : s<2*m := by
    by_contra! h
    have := Nat.mul_le_mul_right (1+p) h
    nlinarith only [this,he,hm]
  have hs' : 2*m≤s+1 := by
    by_contra! h
    have := Nat.mul_le_mul_right (1+p) (show s+2≤2*m by omega)
    nlinarith only [this,he,hlt]
  have eq : s+1=2*m := by omega
  exact ⟨eq,by nlinarith only [congrArg (·*(1+p)) eq,he]⟩

/-- The small divisors permitted by the excess-seventeen Pell equation
cannot represent seventeen. -/
theorem oddWeirdOfExcessSeventeen {n : ℕ} (ho : Odd n)
    (he : ∑ d ∈ n.divisors, d = 2*n+17)
    (h5 : ¬5 ∣ n) (h7 : ¬7 ∣ n) (h13 : ¬13 ∣ n) (h17 : ¬17 ∣ n) :
    n.Weird ∧ Odd n := by
  refine ⟨weirdOfMissingExcess (by decide : 0 < 17) he ?_, ho⟩
  intro t ht hsum
  have hsub : t ⊆ ({1, 3, 9, 11} : Finset ℕ) := by
    intro d hd
    have hle : d ≤ 17 := hsum ▸ Finset.single_le_sum (f := id) (fun i _ => Nat.zero_le i) hd
    have hdiv := (Nat.mem_properDivisors.mp (ht hd)).1
    obtain ⟨k, hk⟩ := ho.of_dvd_nat hdiv
    interval_cases d <;> first | decide | omega
  have hcert : ∀ s ∈ ({1, 3, 9, 11} : Finset ℕ).powerset, ∑ i ∈ s, i ≠ 17 := by decide
  exact hcert t (Finset.mem_powerset.mpr hsub) hsum

/-- An exact divisor-sum match on either excess-seventeen Pell orbit
produces an odd weird number. -/
theorem pellSeventeenWitness {b c p : ℕ} (hb : Odd b) (hn : c^2 = 2*b^2 + 7)
    (hp : p.Prime) (hpbig : 17 < p) (hshape : p = 3*c+8)
    (hs : (∑ d ∈ ((3*b)^2).divisors, d) + 3*c = 18*b^2+8) :
    ((3*b)^2*p^2).Weird ∧ Odd ((3*b)^2*p^2) := by
  have hgeom : p^2+p+1 = 2*(3*b)^2+17*p := by
    rw [hshape]
    nlinarith only [hn]
  have hc : p.Coprime (3*b) := hp.coprime_iff_not_dvd.mpr (by
    intro hd
    let : Fact p.Prime := ⟨hp⟩
    have h := congrArg (fun t : ℕ => (t : ZMod p)) hgeom
    have hz := (ZMod.natCast_eq_zero_iff _ _).mpr hd
    push_cast at h hz
    simp [hz] at h)
  have hsig : (∑ d ∈ ((3*b)^2*p^2).divisors, d) = 2*((3*b)^2*p^2)+17 := by
    rw [(hc.symm.pow 2 2).sum_divisors_mul, Nat.sum_divisors_prime_pow hp]
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, pow_zero, pow_one, zero_add]
    generalize (∑ d ∈ ((3*b)^2).divisors, d) = s at hs ⊢
    have hs' : s+17*p = p^2+17 := by nlinarith only [hs, hgeom, hshape]
    have h1 := congrArg (fun t : ℕ => t*(p^2+p+1)) hs'
    have h2 := congrArg (fun t : ℕ => t*p^2) hgeom
    nlinarith only [h1,h2]
  have hnor (q : ℕ) (hqp : q.Prime) (h3 : ¬q ∣ 3) (hle : q ≤ 17)
      (hqb : ¬q ∣ b) : ¬ q ∣ (3*b)^2*p^2 := by
    intro h
    rcases hqp.dvd_mul.mp h with h | h
    · exact (hqp.dvd_mul.mp (hqp.dvd_of_dvd_pow h)).elim h3 hqb
    · rcases (Nat.dvd_prime hp).mp (hqp.dvd_of_dvd_pow h) with h | h <;> have := hqp.one_lt <;> omega
  have exclude (q m : ℕ) (hq : m ∣ 2*q^2)
      (hno : ∀ z : ZMod m, z^2 ≠ 7) : ¬q ∣ b := by
    rintro ⟨t, rfl⟩
    have hz := (ZMod.natCast_eq_zero_iff _ _).mpr hq
    have h := congrArg (fun t : ℕ => (t : ZMod m)) hn
    push_cast at h hz
    apply hno c
    linear_combination h + (t : ZMod m)^2 * hz
  have hpo := hp.odd_of_ne_two (by omega)
  exact oddWeirdOfExcessSeventeen (((show Odd 3 by decide).mul hb).pow.mul hpo.pow) hsig
    (hnor 5 (by decide) (by decide) (by decide) (exclude 5 5 (by decide) (by decide)))
    (hnor 7 (by decide) (by decide) (by decide) (exclude 7 49 (by decide) (by decide)))
    (hnor 13 (by decide) (by decide) (by decide) (exclude 13 13 (by decide) (by decide)))
    (hnor 17 (by decide) (by decide) (by decide) (exclude 17 17 (by decide) (by decide)))

end OddWeird
