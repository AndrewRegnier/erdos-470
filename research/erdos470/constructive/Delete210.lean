import Sides210
import Equal210

namespace Floor209

/-- Every step at a proper divisor of every proper divisor of V is
at most half the deficiency of its own base. -/
def Minimal210 (V : ℕ) : Prop :=
  ∀ n, n ∣ V → n<V →
    ∀ u, u ∣ n → u<n → 2*u ≤ D n + 2*(∑ d ∈ under n u, d)

theorem bounds210 {C t a b g : ℕ} (p : t.Prime) (ov : Odd (C*t^(a+1)))
    (f : ¬ t ∣ C) (dv : b ∣ C*t^(a+1)) (lt : b<C*t^(a+1))
    (step : g + (∑ d ∈ under (C*t^(a+1)) b, d) ≤ b)
    (mini : Minimal210 (C*t^(a+1))) : StepBounds C t a b g := by
  have sub : C ∣ C*t^(a+1) := dvd_mul_right _ _
  have oc := ov.of_dvd_nat sub
  have ot : Odd t := ov.of_dvd_nat (by rw [pow_succ,← mul_assoc]; exact dvd_mul_left _ _)
  have pos : 0<C := Nat.pos_of_dvd_of_pos sub (by omega)
  obtain ⟨lo,hi⟩ := sides p ot oc f pos dv lt step mini
  refine ⟨lo,?_,hi⟩
  rintro rfl
  apply equal210 p ot f pos _ step
  intro L dl hl
  have h := mini L (dl.trans sub) ((Nat.le_of_dvd pos dl).trans_lt lt) 1 (one_dvd _) hl
  have empty : under L 1 = ∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro d hd
    obtain ⟨mem,small⟩ := Finset.mem_filter.mp hd
    exact (Nat.pos_of_dvd_of_pos (Nat.mem_divisors.mp mem).1 (by omega)).not_ge (by omega)
  simpa [empty] using h

/-- Deleting the full power of any prime from an odd deficient base with
a minimal violating divisor step determines that prime by integer division. -/
theorem delete210 {V C t a b : ℕ} (eq : V = C*t^(a+1))
    (p : t.Prime) (f : ¬ t ∣ C) (odd : Odd V) (hd : 0 < D V)
    (dv : b ∣ V) (lt : b<V)
    (bad : D V + 2*(∑ d ∈ under V b, d) < 2*b)
    (mini : Minimal210 V) :
    b ≤ C ∧ 2*C / D C = t ∧ 0 < 2*C % D C ∧ t*D V < 2*C := by
  subst V
  have ot : Odd t := odd.of_dvd_nat (by rw [pow_succ,← mul_assoc]; exact dvd_mul_left _ _)
  let g := b - ∑ d ∈ under (C*t^(a+1)) b, d
  apply deletion (g := g) p ot f hd (by unfold g; omega)
  exact bounds210 p odd f dv lt (by unfold g; omega) mini

#print axioms delete210
end Floor209
