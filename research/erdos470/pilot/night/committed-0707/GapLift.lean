import DivisorIntervals

namespace OddWeird

/-- Each integer cut between the endpoints is bracketed by attainable sums. -/
def Brackets (xs : List ℕ) (g : ℕ) : Prop :=
  ∀ t, t < xs.sum → ∃ a b, Attains xs a ∧ Attains xs b ∧ a ≤ t ∧ t < b ∧ b ≤ a + g

private theorem combineDigits {xs ys : List ℕ} {i j : ℕ} (u : ℕ)
    (hi : Attains xs i) (hj : Attains ys j) :
    Attains (xs ++ ys.map (u * ·)) (i + u*j) := by
  induction hi with
  | empty =>
    simp only [List.nil_append, Nat.zero_add]
    induction hj with
    | empty => simpa using Attains.empty
    | skip w _ ih => exact .skip (u*w) ih
    | take w _ ih => simpa [Nat.mul_add] using Attains.take (u*w) ih
  | skip w _ ih => exact .skip w ih
  | take w _ ih => simpa [Nat.add_assoc] using Attains.take w ih

private theorem scaledTotal (ys : List ℕ) (u : ℕ) :
    (ys.map (u * ·)).sum = u * ys.sum := by
  induction ys with
  | nil => simp
  | cons y ys ih => simp [ih, Nat.mul_add]

private theorem takeAll (ys : List ℕ) : Attains ys ys.sum := by
  induction ys with
  | nil => exact .empty
  | cons y ys ih => exact .take y ih

/-- The digit list can have holes and need not be sorted. -/
theorem coversGapLift {xs ys : List ℕ} {c u g : ℕ}
    (hc : Covers xs c) (hg : Brackets ys g) (hu : 0 < u)
    (hw : u*g + 2*c ≤ xs.sum + 1) :
    Covers (xs ++ ys.map (u * ·)) c := by
  intro e hlo hhi
  rw [List.sum_append, scaledTotal] at hhi
  by_cases ht : c + u*ys.sum ≤ e
  · have h := combineDigits u (hc (e-u*ys.sum) (by omega) (by omega)) (takeAll ys)
    rwa [Nat.sub_add_cancel (by omega : u*ys.sum ≤ e)] at h
  let t := (e-c)/u
  have lt : t < ys.sum := (Nat.div_lt_iff_lt_mul hu).2 (by rw [Nat.mul_comm]; omega)
  obtain ⟨a,b,ha,_,hat,htb,hgap⟩ := hg t lt
  have lo : u*a ≤ e-c := by
    rw [Nat.mul_comm]
    exact (Nat.le_div_iff_mul_le hu).1 hat
  have hi : e-c < u*b := by
    rw [Nat.mul_comm]
    exact (Nat.div_lt_iff_lt_mul hu).1 htb
  have bound := Nat.mul_le_mul_left u hgap
  rw [Nat.mul_add] at bound
  have h := combineDigits u (hc (e-u*a) (by omega) (by omega)) ha
  rwa [Nat.sub_add_cancel (by omega : u*a ≤ e)] at h

#print axioms OddWeird.coversGapLift

/-- Old low sums and their new complements protect the two ends. -/
theorem preserveBrackets {xs zs : List ℕ} {c g : ℕ}
    (hold : Brackets xs g) (hsub : ∀ i, Attains xs i → Attains zs i)
    (hsize : c ≤ xs.sum) (hc : Covers zs c) (hg : 0 < g) :
    Brackets zs g := by
  intro t ht
  by_cases lo : t < c
  · obtain ⟨a,b,ha,hb,h1,h2,h3⟩ := hold t (by omega)
    exact ⟨a,b,hsub _ ha,hsub _ hb,h1,h2,h3⟩
  by_cases hi : t+1+c ≤ zs.sum
  · exact ⟨t,t+1,hc _ (by omega) (by omega),hc _ (by omega) hi,
      le_rfl,by omega,by omega⟩
  obtain ⟨a,b,ha,hb,h1,h2,h3⟩ := hold (zs.sum-(t+1)) (by omega)
  obtain ⟨x,hx,ex⟩ := complement (hsub _ hb)
  obtain ⟨y,hy,ey⟩ := complement (hsub _ ha)
  exact ⟨x,y,hx,hy,by omega,by omega,by omega⟩

/-- Coverage, gap control and every old representation survive a scaled lift. -/
theorem gapLiftInvariant {xs ys : List ℕ} {c u g k : ℕ}
    (hc : Covers xs c) (hk : Brackets xs k) (hg : Brackets ys g)
    (hu : 0 < u) (hpos : 0 < k) (hsize : c ≤ xs.sum)
    (hw : u*g + 2*c ≤ xs.sum + 1) :
    let zs := xs ++ ys.map (u * ·)
    Covers zs c ∧ Brackets zs k ∧ (∀ i, Attains xs i → Attains zs i) := by
  have hz : Attains ys 0 := by
    clear hg
    induction ys with
    | nil => exact .empty
    | cons y ys ih => exact .skip y ih
  have hs : ∀ i, Attains xs i → Attains (xs ++ ys.map (u * ·)) i := by
    intro i hi
    simpa using combineDigits u hi hz
  have cover := coversGapLift hc hg hu hw
  exact ⟨cover, preserveBrackets hk hs hsize cover hpos, hs⟩

/-- Complements handle both the central interval and exceptional small multiples. -/
theorem notWeirdOfLowMultiples {xs : List ℕ} {n e c h : ℕ}
    (hn : 0 < n) (hd : xs.Nodup) (hp : ∀ d ∈ xs, d ∈ n.properDivisors)
    (ht : xs.sum = n + e) (hc : Covers xs c) (hl : c ≤ n)
    (hm : h ∣ e) (small : ∀ t, t < c → h ∣ t → Attains xs t) :
    ¬ n.Weird := by
  by_cases he : c ≤ e
  · exact notWeirdOfInterval hn hd hp ht hc he hl
  obtain ⟨x,hx,heq⟩ := complement (small e (by omega) hm)
  have hxn : x = n := by omega
  subst x
  obtain ⟨s,hs,hsum⟩ := finsetOfAttains hx hd
  exact fun hw => hw.2 ⟨hn,s,fun d h => hp d (hs d h),hsum⟩

#print axioms OddWeird.preserveBrackets
#print axioms OddWeird.gapLiftInvariant
#print axioms OddWeird.notWeirdOfLowMultiples

theorem scaledBrackets {ys : List ℕ} {g u : ℕ}
    (hg : Brackets ys g) (hu : 0 < u) :
    Brackets (ys.map (u * ·)) (u*g) := by
  intro t ht
  rw [scaledTotal, Nat.mul_comm] at ht
  obtain ⟨a,b,ha,hb,ha',hb',h⟩ := hg (t/u) ((Nat.div_lt_iff_lt_mul hu).2 ht)
  refine ⟨u*a,u*b,?_,?_,?_,?_,?_⟩
  · simpa using combineDigits u Attains.empty ha
  · simpa using combineDigits u Attains.empty hb
  · rw [Nat.mul_comm]; exact (Nat.le_div_iff_mul_le hu).1 ha'
  · rw [Nat.mul_comm]; exact (Nat.div_lt_iff_lt_mul hu).1 hb'
  · simpa [Nat.mul_add] using Nat.mul_le_mul_left u h

theorem insertBracketWeight {xs : List ℕ} {g w : ℕ}
    (hg : Brackets xs g) (hw : w ≤ xs.sum + g) : Brackets (w :: xs) g := by
  intro t ht
  rw [List.sum_cons] at ht
  by_cases left : t < xs.sum
  · obtain ⟨a,b,ha,hb,h1,h2,h3⟩ := hg t left
    exact ⟨a,b,.skip w ha,.skip w hb,h1,h2,h3⟩
  by_cases right : w ≤ t
  · obtain ⟨a,b,ha,hb,h1,h2,h3⟩ := hg (t-w) (by omega)
    exact ⟨w+a,w+b,.take w ha,.take w hb,by omega,by omega,by omega⟩
  obtain ⟨z,hz,he⟩ := complement (takeAll xs)
  exact ⟨xs.sum,w+z,.skip w (takeAll xs),.take w hz,by omega,by omega,by omega⟩

/-- A scaled subset of weights controls the full set if the extras fit its span. -/
theorem cofactorBrackets {ys : List ℕ} {g u : ℕ} (extra : List ℕ)
    (hg : Brackets ys g) (hu : 0 < u) (he : ∀ w ∈ extra, w ≤ u*ys.sum) :
    Brackets (extra ++ ys.map (u * ·)) (u*g) := by
  induction extra with
  | nil => exact scaledBrackets hg hu
  | cons w ws ih =>
    have hw := he w List.mem_cons_self
    apply insertBracketWeight (ih (fun a h => he a (List.mem_cons_of_mem _ h)))
    rw [List.sum_append, scaledTotal]
    omega

#print axioms OddWeird.scaledBrackets
#print axioms OddWeird.insertBracketWeight
#print axioms OddWeird.cofactorBrackets
end OddWeird
