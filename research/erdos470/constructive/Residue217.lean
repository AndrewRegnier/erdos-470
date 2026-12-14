import Central216
open OddWeird Internal470
namespace Residue217
private theorem append {xs ys : List ℕ} {a b : ℕ}
    (ha : Attains xs a) (hb : Attains ys b) : Attains (xs ++ ys) (a+b) := by
  induction ha with
  | empty => simpa using hb
  | skip w _ ih => exact Attains.skip w ih
  | take w _ ih => simpa [Nat.add_assoc] using Attains.take w ih

private theorem scale {xs : List ℕ} {a : ℕ} (q : ℕ) (ha : Attains xs a) :
    Attains (xs.map (q * ·)) (q*a) := by
  induction ha with
  | empty => simpa using Attains.empty
  | skip w _ ih => exact Attains.skip (q*w) ih
  | take w _ ih => simpa [Nat.mul_add] using Attains.take (q*w) ih

variable {p q B t : ℕ} {xs : List ℕ}

private theorem separate {i j a b d e : ℕ} (pq : p≤q) (co : p.Coprime q)
    (ij : i<j) (span : j<i+p) (_dl : B≤d) (du : d<B+p) (el : B≤e) (eu : e<B+p)
    (eq : d+p*a+q*i=e+p*b+q*j) : b<a ∧ d≠e := by
  have step := Nat.mul_le_mul_left q ij
  rw [Nat.mul_succ] at step
  constructor
  · by_contra! h
    have := Nat.mul_le_mul_left p h
    omega
  · rintro rfl
    have dv : p ∣ q*(j-i) := by
      rw [Nat.mul_sub,show q*j-q*i=p*a-p*b by omega]
      exact Nat.dvd_sub (dvd_mul_right _ _) (dvd_mul_right _ _)
    have := Nat.le_of_dvd (by omega : 0<j-i) (co.dvd_of_dvd_mul_left dv)
    omega

theorem residue (pq : p≤q) (co : p.Coprime q) (J F G : Finset ℕ)
    (a d : ℕ → ℕ) (span : ∀ i ∈ J, ∀ j ∈ J, j<i+p)
    (eq : ∀ i ∈ J, t=d i+p*a i+q*i)
    (rangeD : ∀ i ∈ J, B≤d i ∧ d i<B+p)
    (good : ∀ i ∈ J, i ∉ F → a i ∉ F → d i ∉ G →
      Attains xs i ∧ Attains xs (a i) ∧ Attains xs (d i))
    (many : 2*F.card+G.card<J.card) :
    Attains ((xs ++ xs.map (p * ·)) ++ xs.map (q * ·)) t := by
  have sep : ∀ i ∈ J, ∀ j ∈ J, i<j → a j<a i ∧ d i≠d j := by
    intro i hi j hj lt
    exact separate pq co lt (span i hi j hj) (rangeD i hi).1 (rangeD i hi).2
      (rangeD j hj).1 (rangeD j hj).2 ((eq i hi).symm.trans (eq j hj))
  have bound (f : ℕ → ℕ) (S : Finset ℕ)
      (inj : ∀ i ∈ J, ∀ j ∈ J, i<j → f i≠f j) :
      (J.filter fun i => f i ∈ S).card ≤ S.card := by
    apply Finset.card_le_card_of_injOn f
    · intro i hi
      exact (Finset.mem_filter.mp hi).2
    intro i hi j hj h
    have u := (Finset.mem_filter.mp hi).1
    have v := (Finset.mem_filter.mp hj).1
    rcases lt_trichotomy i j with l|l|l
    · exact (inj i u j v l h).elim
    · exact l
    · exact (inj j v i u l h.symm).elim
  have x := bound (fun i => i) F (fun _ _ _ _ l => l.ne)
  have y := bound a F (fun i hi j hj l => (sep i hi j hj l).1.ne')
  have z := bound d G (fun i hi j hj l => (sep i hi j hj l).2)
  by_contra fail
  let U := J.filter fun i => i ∈ F
  let V := J.filter fun i => a i ∈ F
  let W := J.filter fun i => d i ∈ G
  have sub : J ⊆ U ∪ V ∪ W := by
    intro i hi
    simp only [U,V,W,Finset.mem_union,Finset.mem_filter,hi,true_and]
    by_contra! bad
    obtain ⟨h1,h2,h3⟩ := good i hi bad.1.1 bad.1.2 bad.2
    apply fail
    rw [eq i hi]
    exact append (append h3 (scale p h2)) (scale q h1)
  have := Finset.card_le_card sub
  have u := Finset.card_union_le U V
  have v := Finset.card_union_le (U ∪ V) W
  change U.card ≤ F.card at x
  change V.card ≤ F.card at y
  change W.card ≤ G.card at z
  omega

theorem floorTest {U D E : ℕ} (pos : 0<D)
    (eq : 2*U=(p+1)*D+E) :
    (2*U/D=p+1 ↔ E<D) ∧ (E<D ↔ (p+2)*E<2*U) := by
  constructor
  · rw [Nat.div_eq_iff pos,eq]
    omega
  · rw [eq,show (p+2)*E=(p+1)*E+E by ring,Nat.add_lt_add_iff_right]
    exact (Nat.mul_lt_mul_left (by omega : 0<p+1)).symm

theorem belowLargest {M D E : ℕ} (pos : 0<D) (short : E<q)
    (eq : 2*(M*q)=(p+1)*D+E) (bound : p+2≤2*M) :
    2*(M*q)/D=p+1 := by
  apply (floorTest pos eq).1.mpr
  apply (floorTest pos eq).2.mpr
  rw [← mul_assoc]
  exact (Nat.mul_lt_mul_of_pos_left short (by omega : 0<p+2)).trans_le
    (Nat.mul_le_mul_right q bound)
end Residue217
