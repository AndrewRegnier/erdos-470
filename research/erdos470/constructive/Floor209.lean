import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.Tactic.Linarith

namespace Floor209

def sig (n : ℕ) := ∑ e ∈ n.divisors, e
def D (n : ℕ) := 2*n - sig n

variable {C t : ℕ}

private theorem sigmaStep (p : t.Prime) (f : ¬ t ∣ C) (a : ℕ) :
    sig (C*t^(a+1)) = t*sig (C*t^a) + sig C := by
  have powSig (i : ℕ) : sig (C*t^i) = sig C * ∑ j ∈ Finset.range (i+1), t^j := by
    unfold sig
    rw [((p.coprime_iff_not_dvd.mpr f).symm.pow_right i).sum_divisors_mul,
      Nat.sum_divisors_prime_pow p]
  rw [powSig, powSig, Finset.sum_range_succ' (fun j => t^j) (a+1)]
  simp only [pow_succ', pow_zero, ← Finset.mul_sum]
  ring

private theorem recurrence (p : t.Prime) (f : ¬ t ∣ C) (a : ℕ)
    (hd : 0 < D (C*t^(a+1))) :
    D (C*t^(a+1)) + sig C = t * D (C*t^a) := by
  unfold D at *
  rw [sigmaStep p f, pow_succ', show C*(t*t^a) = t*(C*t^a) by ring,
    show 2*(t*(C*t^a)) = t*(2*(C*t^a)) by ring] at hd ⊢
  rw [Nat.mul_sub]
  omega

private theorem firstBound (p : t.Prime) (f : ¬ t ∣ C) (a : ℕ)
    (hd : 0 < D (C*t^(a+1))) (h : 2*C ≤ t*D C) :
    D C + t*D C ≤ D (C*t^(a+1)) + 2*C := by
  have hs : sig C + D C = 2*C := by
    have := p.pos
    have : 0 < D C := Nat.pos_of_mul_pos_left (by
      have hc : C ≠ 0 := fun e => f (e ▸ dvd_zero t)
      exact lt_of_lt_of_le (by omega : 0 < 2*C) h)
    unfold D at *
    omega
  induction a with
  | zero =>
    have e := recurrence p f 0 hd
    simp only [pow_zero,mul_one] at e
    omega
  | succ a ih =>
    have e := recurrence p f (a+1) hd
    have hprev : 0 < D (C*t^(a+1)) := Nat.pos_of_mul_pos_left (by omega : 0 < t*D (C*t^(a+1)))
    have hh := ih hprev
    have := Nat.mul_le_mul_left t (by omega : D C ≤ D (C*t^(a+1)))
    omega

/-- Inputs still to derive from a minimal violating step g at b.
The lower case uses the next proper C-divisor or the extra digit x.
The equal case uses x = t C F and either a divisor j in the short
interval or the index estimate for the small-prime part L.
The upper case uses the scaled step on the preceding power. -/
structure StepBounds (C t a b g : ℕ) : Prop where
  lower : b < C → 2*g ≤ D C ∨
    ∃ x : ℕ, g + C + x ≤ D C + b ∧
      (b = t*x ∨ ∃ j : ℕ, Odd j ∧ t < j ∧ b*j = t*C)
  equal : b = C → ∃ x : ℕ, g + x ≤ D C ∧
    ((∃ j : ℕ, t < j ∧ j ≤ t*t ∧ t*C ≤ x*j) ∨
     (∃ L : ℕ, L < t ∧ 2*t*C ≤ L*(t*D C+x)))
  upper : C < b → 2*(g + sig C) ≤ t*D (C*t^a)

private theorem charge {d x g B : ℕ} (ht : 3 ≤ t)
    (h : 2*C ≤ t*d) (hb : d + t*d ≤ B + 2*C)
    (hg : g+x ≤ d) (hx : C ≤ t*x) : 2*g ≤ B := by
  have aux : 2*t*C + t*d ≤ t*(t*d) + 2*t*x := by
    nlinarith only [Nat.mul_le_mul_left (t-1) h, hx,
      congrArg (fun z => z*C) (show t-1+1=t by omega),
      congrArg (fun z => z*(t*d)) (show t-1+1=t by omega)]
  apply le_of_mul_le_mul_left _ (by omega : 0 < t)
  nlinarith only [aux, Nat.mul_le_mul_left t hb, Nat.mul_le_mul_left t hg]

private theorem lowerCost {b x : ℕ} (ht : 3 ≤ t) (odd : Odd t) (hb : b < C)
    (hx : b = t*x ∨ ∃ j : ℕ, Odd j ∧ t < j ∧ b*j = t*C) :
    C ≤ t*(C-b+x) := by
  have sub : C-b+b = C := Nat.sub_add_cancel hb.le
  have split := congrArg (t * ·) sub
  rcases hx with e | ⟨j,oj,lt,eq⟩
  · nlinarith only [sub, split, e, Nat.mul_le_mul_right (C-b) ht, Nat.zero_le (C-b)]
  · have hj : t+2 ≤ j := by
      obtain ⟨u,hu⟩ := odd
      obtain ⟨v,hv⟩ := oj
      omega
    have h2 : 2*b ≤ t*(C-b) := by
      nlinarith only [split, eq, Nat.mul_le_mul_left b hj]
    nlinarith only [sub, h2, Nat.mul_le_mul_right (C-b) ht, Nat.zero_le (t*x)]

private theorem equalCost {d x g B : ℕ} (ht : 3 ≤ t)
    (h : 2*C ≤ t*d) (hb : d + t*d ≤ B + 2*C) (hg : g+x ≤ d)
    (hx : (∃ j : ℕ, t < j ∧ j ≤ t*t ∧ t*C ≤ x*j) ∨
     (∃ L : ℕ, L < t ∧ 2*t*C ≤ L*(t*d+x))) : 2*g ≤ B := by
  rcases hx with ⟨j,_,hj,he⟩ | ⟨L,hl,he⟩
  · apply charge ht h hb hg
    apply le_of_mul_le_mul_left _ (by omega : 0 < t)
    nlinarith only [he, Nat.mul_le_mul_left x hj]
  · have hL := Nat.mul_le_mul_right (t*d+x) (show L+1 ≤ t by omega)
    apply le_of_mul_le_mul_left _ (by omega : 0 < t)
    nlinarith only [hL, he, Nat.mul_le_mul_left t hb, Nat.mul_le_mul_left t hg,
      Nat.zero_le x, Nat.zero_le (t*x)]

/-- Deficiency at the last power implies deficiency at the first.
When t D(C) < 2 C the deficiencies decrease. -/
private theorem descend (p : t.Prime) (f : ¬ t ∣ C) (a : ℕ)
    (hd : 0 < D (C*t^(a+1))) (h : t*D C < 2*C) :
    2*C < (t+1)*D C ∧ D (C*t^(a+1)) ≤ D C := by
  have hs : 2*C ≤ sig C + D C := by unfold D; omega
  induction a with
  | zero =>
    have e := recurrence p f 0 hd
    simp only [pow_zero,mul_one] at e
    rw [add_mul,one_mul]
    omega
  | succ a ih =>
    have e := recurrence p f (a+1) hd
    have hprev : 0 < D (C*t^(a+1)) := Nat.pos_of_mul_pos_left (by omega : 0 < t*D (C*t^(a+1)))
    obtain ⟨lo,hi⟩ := ih hprev
    have := Nat.mul_le_mul_left t hi
    exact ⟨lo,by omega⟩

/-- Conditional full-power deletion. Here V = C*t^(a+1). The last
inequality is the denominator-cleared saturation bound after cancelling
t^(a+1). No minimality or divisor-step enumeration is inferred here. -/
theorem deletion {a b g : ℕ} (p : t.Prime) (odd : Odd t) (f : ¬ t ∣ C)
    (hd : 0 < D (C*t^(a+1))) (bad : D (C*t^(a+1)) < 2*g)
    (s : StepBounds C t a b g) :
    b ≤ C ∧ 2*C / D C = t ∧ 0 < 2*C % D C ∧ t*D (C*t^(a+1)) < 2*C := by
  have ht : 3 ≤ t := by
    have := p.two_le
    obtain ⟨i,hi⟩ := odd
    omega
  have le : b ≤ C := by
    by_contra! lt
    have up := s.upper lt
    have e := recurrence p f a hd
    omega
  have h : t*D C < 2*C := by
    by_contra! ge
    have hb := firstBound p f a hd ge
    apply (not_le_of_gt bad)
    rcases le.eq_or_lt with eq | lt
    · obtain ⟨x,hx,he⟩ := s.equal eq
      exact equalCost ht ge hb hx he
    · rcases s.lower lt with small | ⟨x,hx,he⟩
      · omega
      · exact charge ht ge hb (by omega) (lowerCost ht odd lt he)
  obtain ⟨lo,hi⟩ := descend p f a hd h
  have q : 2*C / D C = t := Nat.div_eq_of_lt_le h.le lo
  have rem := Nat.mod_add_div (2*C) (D C)
  rw [q, mul_comm (D C)] at rem
  exact ⟨le,q,by omega,(Nat.mul_le_mul_left t hi).trans_lt h⟩

#print axioms deletion
end Floor209
