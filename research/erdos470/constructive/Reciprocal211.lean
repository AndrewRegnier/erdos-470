import Multi

namespace Reciprocal211
open Internal470

/-- Distinct primes introduced after the initial core. -/
def support (m n : ℕ) := n.primeFactors.filter (fun p => ¬ p ∣ m)

theorem peel {m n p a : ℕ} (hp : p.Prime) (hf : ¬p ∣ m)
    (ha : 0 < a) (hn : n ≠ 0) (dvd : m*p^a ∣ n) :
    support m n = insert p (support (m*p^a) n) ∧ p ∉ support (m*p^a) n := by
  have pd : p ∣ m*p^a := dvd_mul_of_dvd_right (dvd_pow_self p ha.ne') _
  have pn := Nat.mem_primeFactors.mpr ⟨hp,pd.trans dvd,hn⟩
  refine ⟨?_,by simp [support,pd]⟩
  ext q
  simp only [support,Finset.mem_filter,Finset.mem_insert]
  constructor
  · rintro ⟨qn,qm⟩
    by_cases eq : q = p
    · exact Or.inl eq
    have hq := (Nat.mem_primeFactors.mp qn).1
    refine Or.inr ⟨qn,fun h => ?_⟩
    exact eq ((Nat.prime_dvd_prime_iff_eq hq hp).mp
      (hq.dvd_of_dvd_pow ((hq.dvd_mul.mp h).resolve_left qm)))
  · rintro (rfl | ⟨qn,qm⟩)
    · exact ⟨pn,hf⟩
    · exact ⟨qn,fun h => qm (dvd_mul_of_dvd_left h _)⟩

theorem budget {m n P k M : ℕ} (t : Tail m n P k)
    (pos : 0 < M) (den : ∀ p ∈ support m n, p ∣ M) (ab : 2*n < sig n) :
    2*m*M < sig m*M + 2*m*(∑ p ∈ support m n, M/p) := by
  have hn : n ≠ 0 := by rintro rfl; simp [sig] at ab
  induction t with
  | @nil m l =>
    have empty : support m m = ∅ := by
      apply Finset.eq_empty_of_forall_notMem
      intro q h
      obtain ⟨hq,nd⟩ := Finset.mem_filter.mp h
      exact nd (Nat.mem_primeFactors.mp hq).2.1
    rw [empty,Finset.sum_empty,mul_zero,add_zero]
    exact Nat.mul_lt_mul_of_pos_right ab pos
  | @cons m n l k p a hp hf hl ha rest ih =>
    obtain ⟨eq,out⟩ := peel hp hf ha hn rest.divides
    rw [eq] at den ⊢
    rw [Finset.sum_insert out]
    have dp := den p (Finset.mem_insert_self _ _)
    have tail := ih (fun q h => den q (Finset.mem_insert_of_mem h)) ab hn
    have sat := Nat.mul_le_mul_right M (sigSat hp hf a)
    have hpos : 0 < p-1 := by have := hp.two_le; omega
    have step := Nat.mul_lt_mul_of_pos_left tail hpos
    let S := ∑ q ∈ support (m*p^a) n, M/q
    have eqM := congrArg (fun z => 2*(m*p^a)*z) (Nat.mul_div_cancel' dp)
    apply lt_of_mul_lt_mul_right _ (Nat.zero_le (p*p^a))
    have h : p-1+1=p := by omega
    have left := congrArg (fun z => z*(2*(m*p^a)*M)) h
    have right := congrArg (fun z => z*(2*(m*p^a)*S)) h
    dsimp [S] at right
    linarith only [step,sat,left,right,eqM,Nat.zero_le (2*(m*p^a)*∑ q ∈ support (m*p^a) n, M/q)]

theorem deficientBudget {m n P k M : ℕ} (t : Tail m n P k)
    (pos : 0 < M) (den : ∀ p ∈ support m n, p ∣ M)
    (hd : sig m ≤ 2*m) (ab : 2*n < sig n) :
    (2*m-sig m)*M < 2*m*(∑ p ∈ support m n, M/p) := by
  have h := budget t pos den ab
  rw [Nat.sub_mul]
  have := Nat.mul_le_mul_right M hd
  omega

#print axioms deficientBudget
end Reciprocal211
