import FangAnchorIncrements
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace OddWeird

private theorem abundancyIndex_mul {m n : ℕ} (h : m.Coprime n) :
    (m * n).abundancyIndex = m.abundancyIndex * n.abundancyIndex := by
  simp only [Nat.abundancyIndex, h.sum_divisors_mul, Nat.cast_mul, div_mul_div_comm]

private theorem abundancyIndex_nonneg (n : ℕ) : 0 ≤ n.abundancyIndex := by
  unfold Nat.abundancyIndex
  positivity

private theorem coprime_div_of_exact_factorization {n b : ℕ} (hn : n ≠ 0) (hb : b ∣ n)
    (hexact : ∀ p : ℕ, p.Prime → p ∣ b → n.factorization p = b.factorization p) :
    b.Coprime (n / b) := by
  refine Nat.coprime_of_dvd fun p hp hpb hpu => ?_
  have hu : n / b ≠ 0 := Nat.ne_of_gt (Nat.div_pos (Nat.le_of_dvd hn.bot_lt hb)
    (Nat.pos_of_ne_zero fun hb0 => hn (by simpa [hb0] using hb)))
  have hpos := hp.factorization_pos_of_dvd hu hpu
  rw [Nat.factorization_div hb, Finsupp.coe_tsub, Pi.sub_apply, hexact p hp hpb, Nat.sub_self] at hpos
  omega

private theorem eq_factorization_of_pow_dvd {p n a : ℕ} (hp : p.Prime) (hn : n ≠ 0)
    (hd : p ^ a ∣ n) (hnd : ¬p ^ (a + 1) ∣ n) : a = n.factorization p := by
  have hlo := (hp.pow_dvd_iff_le_factorization hn).mp hd
  have hhi : ¬a + 1 ≤ n.factorization p :=
    fun h => hnd ((hp.pow_dvd_iff_le_factorization hn).mpr h)
  omega

private theorem coprime_div_315 {n : ℕ} (hw : n.Weird) (hb : 315 ∣ n) :
    (315 : ℕ).Coprime (n / 315) := by
  obtain ⟨h3, h5, h7⟩ := OddWeirdSubproblems.weird315_exact_anchor hw hb
  apply coprime_div_of_exact_factorization hw.1.pos.ne' hb
  intro p hp hd
  have hmem := Nat.mem_primeFactors.mpr ⟨hp, hd, by decide +kernel⟩
  rw [show (315 : ℕ).primeFactors = {3, 5, 7} by decide +kernel] at hmem
  simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
  rcases hmem with rfl | rfl | rfl
  · rw [h3]; exact eq_factorization_of_pow_dvd hp (by decide) (by decide) (by decide)
  · rw [h5]; exact eq_factorization_of_pow_dvd hp (by decide) (by decide) (by decide)
  · rw [h7]; exact eq_factorization_of_pow_dvd hp (by decide) (by decide) (by decide)

private theorem coprime_div_1155 {n : ℕ} (hw : n.Weird) (hb : 1155 ∣ n) :
    (1155 : ℕ).Coprime (n / 1155) := by
  obtain ⟨h3, h5, h7, h11⟩ := OddWeirdSubproblems.weird1155_exact_anchor hw hb
  apply coprime_div_of_exact_factorization hw.1.pos.ne' hb
  intro p hp hd
  have hmem := Nat.mem_primeFactors.mpr ⟨hp, hd, by decide +kernel⟩
  rw [show (1155 : ℕ).primeFactors = {3, 5, 7, 11} by decide +kernel] at hmem
  simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
  rcases hmem with rfl | rfl | rfl | rfl
  · rw [h3]; exact eq_factorization_of_pow_dvd hp (by decide) (by decide) (by decide)
  · rw [h5]; exact eq_factorization_of_pow_dvd hp (by decide) (by decide) (by decide)
  · rw [h7]; exact eq_factorization_of_pow_dvd hp (by decide) (by decide) (by decide)
  · rw [h11]; exact eq_factorization_of_pow_dvd hp (by decide) (by decide) (by decide)

private theorem divisor_deficient_iff_index_le_two {n d : ℕ} (hw : n.Weird) (hd : d ∣ n) :
    d.Deficient ↔ d.abundancyIndex ≤ 2 := by
  have hd0 : d ≠ 0 := by
    intro hd0
    exact hw.1.pos.ne' (by simpa [hd0] using hd)
  have hp : ¬d.Perfect := fun h =>
    hw.2 (OddWeirdSubproblems.pseudoperfectOfDvd hw.1.pos hd h.pseudoperfect)
  rw [Nat.deficient_iff_not_abundant_and_not_perfect hd0, Nat.abundant_iff_two_lt_abundancyIndex,
    not_lt, and_iff_left hp]

private theorem retain_anchor_iff_index {n b u m : ℕ} (hw : n.Weird) (hprod : b * u = n)
    (hcop : b.Coprime u) (hm : m ∣ b) (hmb : ¬b ∣ m)
    (hmax : ∀ c ∈ b.properDivisors, c.abundancyIndex ≤ m.abundancyIndex) :
    (∀ d : ℕ, d ∣ n → ¬d.Deficient → b ∣ d) ↔ (m * u).abundancyIndex ≤ 2 := by
  have hmu : m * u ∣ n := hprod ▸ Nat.mul_dvd_mul_right hm u
  constructor
  · intro hall
    apply (divisor_deficient_iff_index_le_two hw hmu).mp
    by_contra hd
    exact hmb (hcop.dvd_of_dvd_mul_right (hall (m * u) hmu hd))
  · intro hindex d hd hdef
    by_contra hno
    let c := d.gcd b
    let v := d.gcd u
    have hb0 : b ≠ 0 := by
      intro hz
      exact hw.1.pos.ne' (by simpa [hz] using hprod.symm)
    have hu0 : u ≠ 0 := by
      intro hz
      exact hw.1.pos.ne' (by simpa [hz] using hprod.symm)
    have hcv : c * v = d := (Nat.gcd_mul_gcd_eq_iff_dvd_mul_of_coprime hcop).mpr (hprod.symm ▸ hd)
    have hcd : c ∣ b := Nat.gcd_dvd_right _ _
    have hcp : c ∈ b.properDivisors := Nat.mem_properDivisors.mpr
      ⟨hcd, lt_of_le_of_ne (Nat.le_of_dvd hb0.bot_lt hcd)
        (fun he => hno (he ▸ Nat.gcd_dvd_left d b))⟩
    have hvd : v ∣ u := Nat.gcd_dvd_right _ _
    have hleft := Nat.abundancyIndex_le_of_dvd hu0 hvd
    have hmul := mul_le_mul (hmax c hcp) hleft (abundancyIndex_nonneg v)
      (abundancyIndex_nonneg m)
    rw [← abundancyIndex_mul (hcop.of_dvd hcd hvd), hcv,
      ← abundancyIndex_mul (hcop.of_dvd_left hm)] at hmul
    exact hdef ((divisor_deficient_iff_index_le_two hw hd).mpr (hmul.trans hindex))

private theorem index105_eq : (105 : ℕ).abundancyIndex = 192 / 105 := by decide +kernel

private theorem properIndex315 (c : ℕ) (hc : c ∈ (315 : ℕ).properDivisors) :
    c.abundancyIndex ≤ (105 : ℕ).abundancyIndex := by
  exact (by decide +kernel : ∀ c ∈ (315 : ℕ).properDivisors,
    c.abundancyIndex ≤ (105 : ℕ).abundancyIndex) c hc

private theorem properIndex1155 (c : ℕ) (hc : c ∈ (1155 : ℕ).properDivisors) :
    c.abundancyIndex ≤ (105 : ℕ).abundancyIndex := by
  exact (by decide +kernel : ∀ c ∈ (1155 : ℕ).properDivisors,
    c.abundancyIndex ≤ (105 : ℕ).abundancyIndex) c hc

private theorem anchor315_index_iff {n e : ℕ} (hw : n.Weird) (hb : 315 ∣ n)
    (he : (∑ d ∈ n.divisors, d) = 2 * n + e) :
    (105 * (n / 315)).abundancyIndex ≤ 2 ↔ 6 * e ≤ n := by
  let u := n / 315
  change (105 * u).abundancyIndex ≤ 2 ↔ _
  have hprod : 315 * u = n := Nat.mul_div_cancel' hb
  have hcop := coprime_div_315 hw hb
  have hidx := abundancyIndex_mul hcop
  rw [show 315 * (n / 315) = n from hprod,
    show (315 : ℕ).abundancyIndex = (624 / 315 : ℚ) by decide +kernel] at hidx
  rw [abundancyIndex_mul (hcop.of_dvd_left (by decide +kernel : 105 ∣ 315)), index105_eq]
  have hratio : (192 / 105 : ℚ) * u.abundancyIndex ≤ 2 ↔ n.abundancyIndex ≤ 13 / 6 := by
    rw [hidx]
    constructor <;> intro h <;> linarith
  rw [hratio, Nat.abundancyIndex, he, div_le_iff₀ (Nat.cast_pos.mpr hw.1.pos)]
  rw [← Nat.cast_le (α := ℚ)]
  push_cast
  constructor <;> intro h <;> linarith

private theorem anchor1155_index_iff {n e : ℕ} (hw : n.Weird) (hb : 1155 ∣ n)
    (he : (∑ d ∈ n.divisors, d) = 2 * n + e) :
    (105 * (n / 1155)).abundancyIndex ≤ 2 ↔ 11 * e ≤ 2 * n := by
  let u := n / 1155
  change (105 * u).abundancyIndex ≤ 2 ↔ _
  have hprod : 1155 * u = n := Nat.mul_div_cancel' hb
  have hcop := coprime_div_1155 hw hb
  have hidx := abundancyIndex_mul hcop
  rw [show 1155 * (n / 1155) = n from hprod,
    show (1155 : ℕ).abundancyIndex = (2304 / 1155 : ℚ) by decide +kernel] at hidx
  rw [abundancyIndex_mul (hcop.of_dvd_left (by decide +kernel : 105 ∣ 1155)), index105_eq]
  have hratio : (192 / 105 : ℚ) * u.abundancyIndex ≤ 2 ↔ n.abundancyIndex ≤ 24 / 11 := by
    rw [hidx]
    constructor <;> intro h <;> linarith
  rw [hratio, Nat.abundancyIndex, he, div_le_iff₀ (Nat.cast_pos.mpr hw.1.pos)]
  rw [← Nat.cast_le (α := ℚ)]
  push_cast
  constructor <;> intro h <;> linarith

/-- Every nondeficient divisor retains 315 exactly up to the excess bound `n / 6`. -/
theorem retain315_iff {n e : ℕ} (hw : n.Weird) (hb : 315 ∣ n)
    (he : (∑ d ∈ n.divisors, d) = 2 * n + e) :
    (∀ d : ℕ, d ∣ n → ¬d.Deficient → 315 ∣ d) ↔ 6 * e ≤ n :=
  (retain_anchor_iff_index hw (Nat.mul_div_cancel' hb) (coprime_div_315 hw hb)
    (by decide +kernel : 105 ∣ 315) (by decide +kernel) properIndex315).trans (anchor315_index_iff hw hb he)

/-- Every nondeficient divisor retains 1155 exactly up to the excess bound `2 * n / 11`. -/
theorem retain1155_iff {n e : ℕ} (hw : n.Weird) (hb : 1155 ∣ n)
    (he : (∑ d ∈ n.divisors, d) = 2 * n + e) :
    (∀ d : ℕ, d ∣ n → ¬d.Deficient → 1155 ∣ d) ↔ 11 * e ≤ 2 * n :=
  (retain_anchor_iff_index hw (Nat.mul_div_cancel' hb) (coprime_div_1155 hw hb)
    (by decide +kernel : 105 ∣ 1155) (by decide +kernel) properIndex1155).trans (anchor1155_index_iff hw hb he)

private theorem weird_and_odd_of_index {n d : ℕ} (hw : n.Weird) (ho : Odd n) (hdiv : d ∣ n)
    (hi : 2 < d.abundancyIndex) : d.Weird ∧ Odd d :=
  ⟨⟨Nat.abundant_iff_two_lt_abundancyIndex.mpr hi,
    fun hp => hw.2 (OddWeirdSubproblems.pseudoperfectOfDvd hw.1.pos hdiv hp)⟩, ho.of_dvd_nat hdiv⟩

/-- Above the 315 retention threshold the divisor obtained by dropping one 3 is odd weird. -/
theorem oddWeird105CofactorOf315 {n e : ℕ} (hw : n.Weird) (ho : Odd n) (hb : 315 ∣ n)
    (he : (∑ d ∈ n.divisors, d) = 2 * n + e) (hlt : n < 6 * e) :
    (105 * (n / 315)).Weird ∧ Odd (105 * (n / 315)) := by
  have hd := Nat.mul_dvd_mul_right (by decide : 105 ∣ 315) (n / 315)
  rw [Nat.mul_div_cancel' hb] at hd
  apply weird_and_odd_of_index hw ho hd
  exact lt_of_not_ge fun h => hlt.not_ge ((anchor315_index_iff hw hb he).mp h)

/-- Above the 1155 retention threshold the divisor obtained by dropping 11 is odd weird. -/
theorem oddWeird105CofactorOf1155 {n e : ℕ} (hw : n.Weird) (ho : Odd n) (hb : 1155 ∣ n)
    (he : (∑ d ∈ n.divisors, d) = 2 * n + e) (hlt : 2 * n < 11 * e) :
    (105 * (n / 1155)).Weird ∧ Odd (105 * (n / 1155)) := by
  have hd := Nat.mul_dvd_mul_right (by decide : 105 ∣ 1155) (n / 1155)
  rw [Nat.mul_div_cancel' hb] at hd
  apply weird_and_odd_of_index hw ho hd
  exact lt_of_not_ge fun h => hlt.not_ge ((anchor1155_index_iff hw hb he).mp h)

end OddWeird
