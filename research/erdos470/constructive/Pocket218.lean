import Central216
open OddWeird Internal470 Assembly210 Primitive215
namespace Pocket218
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

variable {C q L E G y : ℕ} {xs : List ℕ}

/-- A single scaled subset sum fills the central gap between the two
    translates, preserving the original lower cutoff. -/
theorem bridge (s : Seed C L G xs) (co : C.Coprime q) (pr : q.Prime)
    (prim : Primitive (C*q)) (hc : 0<C)
    (eq : sig (C*q)=2*(C*q)+E) (ep : 0<E) (low : L≤E)
    (hy : Attains xs y) (left : q*y+2*L≤xs.sum+1)
    (right : C+2*L≤xs.sum+q*y+1) : ¬(C*q).Weird := by
  have hn := Nat.mul_pos hc pr.pos
  have fr : ¬q ∣ C := pr.coprime_iff_not_dvd.mp co.symm
  obtain ⟨hi,defi⟩ := deletionFull (C:=C) (p:=q) 0 hn prim pr fr (by simp) eq
  have tot := s.total
  have f := layer co pr.pos s (first s) (dvd_refl q) (by simp [pr.ne_one])
  have h := top co pr.pos f (one_dvd q) pr.one_lt (by simp)
  have z : Attains xs 0 := by
    suffices ∀ l : List ℕ, Attains l 0 from this xs
    intro l
    induction l with
    | nil => exact .empty
    | cons w _ ih => exact .skip w ih
  have v : Attains (1*C :: (xs ++ xs.map (q * ·))) E := by
    by_cases a : E+L≤xs.sum
    · apply Attains.skip
      simpa using append (s.cov E low a) (scale q z)
    by_cases b : C+L≤E
    · by_cases small : E+L≤sig C
      · have u := Attains.take (1*C) (append (s.cov (E-C) (by omega) (by omega)) (scale q z))
        simpa [Nat.add_sub_of_le (show C≤E by omega)] using u
      have u := Attains.take (1*C) (append (s.cov (E-C-q*y) (by omega) (by omega)) (scale q hy))
      rwa [show 1*C+(E-C-q*y+q*y)=E by rw [one_mul]; omega] at u
    apply Attains.skip
    have u := append (s.cov (E-q*y) (by omega) (by omega)) (scale q hy)
    rwa [Nat.sub_add_cancel (by omega : q*y≤E)] at u
  obtain ⟨t,st,tot'⟩ := finsetOfAttains v h.nd
  apply fun hw => (One216.excess hn ep eq).mp hw ⟨t,?_,tot'⟩
  intro d hd
  obtain ⟨w,x,rfl,dw,dx,alt⟩ := h.mem d (st d hd)
  apply Nat.mem_properDivisors.mpr
  rw [mul_comm C]
  refine ⟨Nat.mul_dvd_mul dw dx,?_⟩
  rcases alt with u|u
  · exact (Nat.mul_lt_mul_of_pos_left u.2 (Nat.pos_of_dvd_of_pos dw pr.pos)).trans_le
      (Nat.mul_le_mul_right _ (Nat.le_of_dvd pr.pos dw))
  rw [u.2.2]
  exact Nat.mul_lt_mul_of_pos_right u.2.1 hc

/-- The unscaled top and the one scaled unit fill each other's gap. -/
theorem toggle {m p t : ℕ} (cov : Covers xs L)
    (a : p+2*L≤xs.sum+1) (b : m+2*L≤xs.sum+p+1)
    (lo : L≤t) (hi : t+L≤m+xs.sum+p) :
    Attains (m::p::xs) t := by
  have c := extendInterval (w:=p) cov a
  exact extendInterval (w:=m) c (by simpa [add_comm] using b) t lo
    (by simp only [List.sum_cons]; omega)

/-- A missing target strictly between two covered translates forces a
    quantitative gap, including the integer endpoint correction. -/
theorem hole {m p i j t : ℕ} (cov : Covers xs L)
    (a : p+2*L≤xs.sum+1) (b : m+2*L≤xs.sum+p+1)
    (lo : L+p*i≤t) (hi : t+L≤m+xs.sum+p+p*j)
    (miss : ∀ u ∈ ({i,j} : Finset ℕ), ∀ v, Attains (m::p::xs) v → v+p*u≠t) :
    m+xs.sum+p+1+p*i < p*j+2*L ∧
    m+xs.sum+p+p*i<t+L ∧ t<L+p*j := by
  have left : m+xs.sum+p+p*i<t+L := by
    by_contra! h
    exact miss i (by simp) _ (toggle cov a b (t:=t-p*i) (by omega) (by omega))
      (Nat.sub_add_cancel (by omega))
  have right : t<L+p*j := by
    by_contra! h
    exact miss j (by simp) _ (toggle cov a b (t:=t-p*j) (by omega) (by omega))
      (Nat.sub_add_cancel (by omega))
  omega
end Pocket218
