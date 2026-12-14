import Reciprocal211

namespace Harmonic211
open Internal470 Reciprocal211

/-- Rank the primes outside I. Each failure of the width test pays at most
one harmonic term. The bound allows arbitrary omitted primes. -/
theorem ranked {S I : Finset ℕ} {R G M : ℕ} {rank : ℕ → ℕ}
    (hr : 0 < R) (inj : Set.InjOn rank ↑(S \ I))
    (positive : ∀ p ∈ S \ I, 0 < rank p)
    (fail : ∀ p ∈ S \ I, rank p * R < G*p) :
    (∑ p ∈ S, M/p) ≤ (∑ p ∈ I, M/p) +
      ∑ i ∈ (S \ I).image rank, G*M/(i*R) := by
  have sub : S ⊆ I ∪ (S \ I) := by
    intro p hp
    by_cases h : p ∈ I
    · exact Finset.mem_union_left _ h
    · exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hp,h⟩)
  have dis : Disjoint I (S \ I) :=
    Finset.disjoint_left.mpr fun _ hi hs => (Finset.mem_sdiff.mp hs).2 hi
  refine (Finset.sum_le_sum_of_subset sub).trans ?_
  rw [Finset.sum_union dis, Finset.sum_image inj]
  apply Nat.add_le_add_left
  refine Finset.sum_le_sum fun p hp => ?_
  apply (Nat.le_div_iff_mul_le (Nat.mul_pos (positive p hp) hr)).mpr
  calc
    _ ≤ M/p * (G*p) := Nat.mul_le_mul_left _ (fail p hp).le
    _ = G*(M/p*p) := by ring
    _ ≤ G*M := Nat.mul_le_mul_left _ (Nat.div_mul_le_self M p)

/-- Abundance forces a lower bound on the cost of omitted primes and
the harmonic sum up to the tail length. -/
theorem harmonic {m n P k M R G : ℕ} {I : Finset ℕ} {rank : ℕ → ℕ}
    (t : Tail m n P k) (pos : 0 < M) (den : ∀ p ∈ support m n, p ∣ M)
    (hd : sig m ≤ 2*m) (ab : 2*n < sig n)
    (hr : 0 < R) (inj : Set.InjOn rank ↑(support m n \ I))
    (bounds : ∀ p ∈ support m n \ I, 0 < rank p ∧ rank p ≤ k)
    (fail : ∀ p ∈ support m n \ I, rank p * R < G*p) :
    (2*m-sig m)*M < 2*m*((∑ p ∈ I, M/p) +
      ∑ i ∈ Finset.Icc 1 k, G*M/(i*R)) := by
  refine (deficientBudget t pos den hd ab).trans_le (Nat.mul_le_mul_left _ ?_)
  refine (ranked hr inj (fun p hp => (bounds p hp).1) fail).trans ?_
  apply Nat.add_le_add_left
  apply Finset.sum_le_sum_of_subset
  intro i hi
  obtain ⟨p,hp,rfl⟩ := Finset.mem_image.mp hi
  exact Finset.mem_Icc.mpr (bounds p hp)

#print axioms harmonic
end Harmonic211
