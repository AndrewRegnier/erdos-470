import Assembly210
open OddWeird Internal470 Assembly210
namespace Target214

/-- Each exchange of two unused digits increases width by their difference. -/
theorem trade {xs : List ℕ} {a b L : ℕ} (cov : Covers xs L)
    (ab : a≤b) (fit : b+2*L≤xs.sum+1+a) : Covers (a::b::xs) (L+a) := by
  intro t lo hi
  simp only [List.sum_cons] at hi
  by_cases left : t+L≤xs.sum+a
  · have h := Attains.take a (Attains.skip b (cov (t-a) (by omega) (by omega)))
    rwa [show a+(t-a)=t by omega] at h
  have h := Attains.skip a (Attains.take b (cov (t-b) (by omega) (by omega)))
  rwa [show b+(t-b)=t by omega] at h

def ReadyAt (S : Finset ℕ) (L : ℕ) : Prop :=
  ∃ xs : List ℕ, xs.Nodup ∧ (∀ d, d ∈ xs ↔ d ∈ S) ∧ xs.sum = ∑ d ∈ S,d ∧ Covers xs L

theorem finish {n E L : ℕ} {S : Finset ℕ} (hn : 0<n)
    (tot : ∑ d ∈ n.properDivisors,d = n+E) (low : L≤E)
    (sub : S ⊆ n.properDivisors) (start : ReadyAt S L)
    (endpt : E+L≤∑ d ∈ S,d) : ¬n.Weird := by
  obtain ⟨xs,nd,mem,mass,cov⟩ := start
  obtain ⟨t,ht,he⟩ := finsetOfAttains (cov E low (by omega)) nd
  have st : t ⊆ n.properDivisors := fun d hd => sub ((mem d).mp (ht d hd))
  have := Finset.sum_sdiff (f:=fun d : ℕ => d) st
  exact fun hw => hw.2 ⟨hn, n.properDivisors \ t, Finset.sdiff_subset, by omega⟩

/-- An earlier mass covering the target suffices even if the next digit does not fit. -/
theorem target {n L E : ℕ} {I : Finset ℕ} (hn : 0<n)
    (tot : ∑ d ∈ n.properDivisors,d = n+E) (low : L≤E) (size : L≤n)
    (sub : I ⊆ n.properDivisors) (start : ReadyAt I L)
    (budget : ∀ z ∈ n.properDivisors, z ∉ I →
      let A := I ∪ n.properDivisors.filter (· < z)
      z+2*L ≤ (∑ d ∈ A,d)+1 ∨ E+L ≤ ∑ d ∈ A,d) : ¬n.Weird := by
  have final : ReadyAt n.properDivisors L ∨ ¬n.Weird := by
    apply grow (fun S => ReadyAt S L ∨ ¬n.Weird) sub (.inl start)
    intro S is sd state z hz fresh prev
    rcases state with h|done
    · let A := I ∪ n.properDivisors.filter (· < z)
      have ss : A ⊆ S := by
        intro w hw
        rcases Finset.mem_union.mp hw with a|a
        · exact is a
        exact prev w (Finset.mem_filter.mp a).1 (Finset.mem_filter.mp a).2
      have le := Finset.sum_le_sum_of_subset (f:=fun x : ℕ => x) ss
      have pay := budget z hz (fun e => fresh (is e))
      change z+2*L ≤ (∑ d ∈ A,d)+1 ∨ E+L ≤ ∑ d ∈ A,d at pay
      rcases pay with fit|done
      · obtain ⟨xs,nd,mem,mass,cov⟩ := h
        refine .inl ⟨z::xs,List.nodup_cons.mpr ⟨fun e => fresh ((mem z).mp e),nd⟩,?_,?_,
          extendInterval cov (by omega)⟩
        · intro d; simp [mem]
        rw [List.sum_cons,mass,Finset.sum_insert fresh]
      exact .inr (finish hn tot low sd h (done.trans le))
    exact .inr done
  exact final.elim (fun h => finish hn tot low (Finset.Subset.refl _) h (by omega)) id

#print axioms trade
#print axioms target
end Target214
