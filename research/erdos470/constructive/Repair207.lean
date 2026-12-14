import DivisorIntervals
open OddWeird
namespace Repair207

def Gap (xs : List ℕ) (D : ℕ) : Prop :=
  ∀ y ≤ xs.sum, ∃ i ≤ y, y < i + D ∧ Attains xs i

private theorem zeroSum (xs : List ℕ) : Attains xs 0 := by
  induction xs with
  | nil => exact .empty
  | cons x _ ih => exact .skip x ih

private theorem trim {xs : List ℕ} {i p m L E R : ℕ}
    (h : Attains xs i) (hi : p*i ≤ m+L)
    (hw : ∀ x ∈ xs, p*x ≤ m+L → p*x+2*L ≤ R+1)
    (he : L ≤ E) (ht : E+L ≤ R+p*i) :
    ∃ v, Attains xs v ∧ p*v+L ≤ E ∧ E+L ≤ R+p*v := by
  induction h with
  | empty => exact ⟨0,.empty,by simpa,ht⟩
  | skip x _ ih =>
    obtain ⟨v,hv,h1,h2⟩ := ih hi (fun t a => hw t (List.mem_cons_of_mem _ a)) ht
    exact ⟨v,.skip x hv,h1,h2⟩
  | @take ys j x h ih =>
    rw [Nat.mul_add] at hi ht
    by_cases hb : E+L ≤ R+p*j
    · obtain ⟨v,hv,h1,h2⟩ := ih (by omega) (fun t a => hw t (List.mem_cons_of_mem _ a)) hb
      exact ⟨v,.skip x hv,h1,h2⟩
    have h1 := hw x (List.mem_cons_self) (by omega)
    exact ⟨_,.take x h,by rw [Nat.mul_add]; omega,by rw [Nat.mul_add]; omega⟩

theorem repairMargin {xs : List ℕ} {m p d L E : ℕ}
    (hm : Odd m) (hp : Odd p) (hp3 : 3 ≤ p) (hf : ¬p ∣ m)
    (hd : 2 ≤ d) (ht : m=xs.sum+d)
    (hdiv : ∀ x ∈ xs, x ∣ m)
    (hg : Gap (m::xs) d) (he : E+p*d=m+xs.sum) (hl : L ≤ E)
    (hs : 12*p*L ≤ m) :
    ∃ v, Attains xs v ∧ p*v+L ≤ E ∧ E+L ≤ xs.sum+p*v := by
  by_cases hb : E+L ≤ xs.sum
  · exact ⟨0,zeroSum xs,by simpa,by simpa⟩
  have ha : p*d < m+L := by omega
  have hlm : 30*L ≤ m := by nlinarith only [hp3,hs]
  have hpos : 0 < p := by omega
  have hbound : (m+L)/p < m := by
    apply (Nat.div_lt_iff_lt_mul hpos).mpr
    nlinarith only [Nat.mul_le_mul_left m hp3,hlm,show 0 < m by omega]
  obtain ⟨i,hi,hi',att⟩ := hg ((m+L)/p) (by rw [List.sum_cons]; omega)
  have hi1 : p*i ≤ m+L := by
    rw [Nat.mul_comm]; exact (Nat.le_div_iff_mul_le hpos).mp hi
  have hi2 : m+L < p*(i+d) := by
    rw [Nat.mul_comm]; exact (Nat.div_lt_iff_lt_mul hpos).mp hi'
  rw [Nat.mul_add] at hi2
  have ai : Attains xs i := by
    cases att with
    | skip _ h => exact h
    | take _ h => omega
  refine trim ai hi1 ?_ hl (by omega)
  intro x hx bx
  obtain ⟨q,hq⟩ := hdiv x hx
  have hodd := Odd.of_dvd_nat hm (show q ∣ m from ⟨x,by rw [hq,Nat.mul_comm]⟩)
  have hne : q ≠ p := by
    intro eq
    exact hf ⟨x,by rw [hq,eq,Nat.mul_comm]⟩
  have hq2 : p+2 ≤ q := by
    obtain ⟨a,ha'⟩ := hp
    obtain ⟨b,hb'⟩ := hodd
    by_contra! hn
    have le : q+2 ≤ p := by omega
    have xx : 2*x ≤ L := by nlinarith only [le,bx,hq]
    nlinarith only [Nat.mul_le_mul_left p xx,hs,hq,Nat.mul_le_mul_left x le,show 0 < m by omega]
  by_contra! hn
  have small : 2*x < d+2*L := by nlinarith only [hn,hq2,ht,hq]
  have hlp : 3*L ≤ p*L := Nat.mul_le_mul_right L hp3
  have h3 : 3*d ≤ p*d := Nat.mul_le_mul_right d hp3
  have hh := Nat.mul_le_mul_left p small.le
  nlinarith only [hh,hs,ha,ht,hn,h3,hlp]
#print axioms repairMargin
private theorem attainsAppend {xs ys : List ℕ} {a b : ℕ}
    (ha : Attains xs a) (hb : Attains ys b) : Attains (xs ++ ys) (a+b) := by
  induction ha with
  | empty => simpa using hb
  | skip w _ ih => exact Attains.skip w ih
  | take w _ ih => simpa [Nat.add_assoc] using Attains.take w ih

private theorem attainsScale {xs : List ℕ} {a : ℕ} (q : ℕ) (ha : Attains xs a) :
    Attains (xs.map (q * ·)) (q*a) := by
  induction ha with
  | empty => simpa using Attains.empty
  | skip w _ ih => exact Attains.skip (q*w) ih
  | take w _ ih => simpa [Nat.mul_add] using Attains.take (q*w) ih


/-- Every odd fresh multiplier is allowed. The base list may omit divisors. -/
theorem notWeirdOfRepair {xs : List ℕ} {m p d L E : ℕ}
    (hm : Odd m) (hp : Odd p) (hp3 : 3 ≤ p) (hf : ¬p ∣ m)
    (hd : 2 ≤ d) (ht : m=xs.sum+d) (hnd : xs.Nodup)
    (hdiv : ∀ x ∈ xs, x ∈ m.properDivisors)
    (hg : Gap (m::xs) d) (he : E+p*d=m+xs.sum) (hl : L ≤ E)
    (hs : 12*p*L ≤ m ∨ E+L ≤ xs.sum ∨
      (E ≥ m+2*L ∧ L ≤ m) ∨ (Attains xs 1 ∧ p+L ≤ E ∧ E+L ≤ xs.sum+p)) (hc : Covers xs L) : ¬ (p*m).Weird := by
  have inside : ∃ v, Attains xs v ∧ p*v+L ≤ E ∧ E+L ≤ xs.sum+p*v := by
    rcases hs with h|h|⟨h,hL⟩|⟨h,h1,h2⟩
    · exact repairMargin hm hp hp3 hf hd ht
        (fun x hx => (Nat.mem_properDivisors.mp (hdiv x hx)).1) hg he hl h
    · exact ⟨0,zeroSum xs,by simpa,by simpa⟩
    · have hpos : 0 < p := by omega
      have hbound : (m+L)/p < m := by
        apply (Nat.div_lt_iff_lt_mul hpos).mpr
        nlinarith only [Nat.mul_le_mul_left m hp3,hL,show 0 < m by omega]
      obtain ⟨i,hi,hi',att⟩ := hg ((m+L)/p) (by rw [List.sum_cons]; omega)
      have hi1 : p*i ≤ m+L := by
        rw [Nat.mul_comm]; exact (Nat.le_div_iff_mul_le hpos).mp hi
      have hi2 : m+L < p*(i+d) := by
        rw [Nat.mul_comm]; exact (Nat.div_lt_iff_lt_mul hpos).mp hi'
      rw [Nat.mul_add] at hi2
      cases att with
      | skip _ hi => exact ⟨_,hi,by omega,by omega⟩
      | take _ hi => omega
    · exact ⟨1,h,by simpa,by simpa⟩
  obtain ⟨v,hv,hv1,hv2⟩ := inside
  have ha := hc (E-p*v) (by omega) (by omega)
  have hh := attainsAppend (Attains.skip m ha) (attainsScale p hv)
  rw [show E-p*v+p*v=E by omega] at hh
  have pos : 0 < p := by omega
  have mpos : 0 < m := by omega
  have hgt : 1 < p := by omega
  have base : ∀ d ∈ m :: xs, d ∣ m ∧ d ≤ m := by
    intro d h
    rcases List.mem_cons.mp h with rfl|h
    · exact ⟨dvd_refl _,le_rfl⟩
    obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (hdiv d h)
    exact ⟨u,v.le⟩
  have nodup : ((m :: xs) ++ xs.map (p * ·)).Nodup := by
    apply List.nodup_append.mpr
    refine ⟨List.nodup_cons.mpr ⟨?_,hnd⟩,List.Nodup.map
      (fun _ _ h => Nat.eq_of_mul_eq_mul_left pos h) hnd,?_⟩
    · exact fun h => (Nat.lt_irrefl m) (Nat.mem_properDivisors.mp (hdiv m h)).2
    · intro a ha b hb he
      obtain ⟨y,_,hy⟩ := List.mem_map.mp hb
      exact hf (dvd_trans (show p ∣ a from ⟨y,he.trans hy.symm⟩) (base a ha).1)
  have proper : ∀ d ∈ (m :: xs) ++ xs.map (p * ·), d ∈ (p*m).properDivisors := by
    intro d h
    apply Nat.mem_properDivisors.mpr
    rcases List.mem_append.mp h with h|h
    · obtain ⟨u,v⟩ := base d h
      exact ⟨dvd_trans u (dvd_mul_left _ _), v.trans_lt (by
        simpa using Nat.mul_lt_mul_of_pos_right hgt mpos)⟩
    obtain ⟨y,hy,rfl⟩ := List.mem_map.mp h
    obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (hdiv y hy)
    exact ⟨Nat.mul_dvd_mul_left _ u,Nat.mul_lt_mul_of_pos_left v pos⟩
  have sm : ∀ ys : List ℕ, (ys.map (p * ·)).sum = p*ys.sum := by
    intro ys
    induction ys with
    | nil => simp
    | cons _ _ ih => simp only [List.map_cons,List.sum_cons,ih,Nat.mul_add]

  obtain ⟨z,hz,eq⟩ := complement hh
  rw [List.sum_append, List.sum_cons, sm] at eq
  have hm' : p*m = p*xs.sum + p*d := by rw [ht,Nat.mul_add]
  have hval : z = p*m := by omega
  rw [hval] at hz
  obtain ⟨t, hsub, hsum⟩ := finsetOfAttains hz nodup
  exact fun hw => hw.2 ⟨Nat.mul_pos pos mpos,t,fun x hx => proper x (hsub x hx),hsum⟩
#print axioms notWeirdOfRepair

/-- Exact small-excess interval in multiplication form. -/
theorem shortExcess {s d p e : ℕ} (h : e+p*d=s) :
    (0 < e ∧ e < p) ↔ (p*d < s ∧ s < p*(d+1)) := by
  rw [Nat.mul_succ]
  omega
#print axioms shortExcess
/-- The two regimes share a margin depending only on the base. -/
theorem notWeirdOfBaseWindow {xs : List ℕ} {m p d L E : ℕ}
    (hm : Odd m) (hp : Odd p) (hp3 : 3 ≤ p) (hf : ¬p ∣ m)
    (hd : 2 ≤ d) (ht : m=xs.sum+d) (hnd : xs.Nodup)
    (hdiv : ∀ x ∈ xs, x ∈ m.properDivisors)
    (hg : Gap (m::xs) d) (he : E+p*d=m+xs.sum) (hl : L ≤ E)
    (hs : 13*L ≤ d ∨ (E < p ∧ 3*L ≤ xs.sum))
    (hc : Covers xs L) : ¬ (p*m).Weird := by
  apply notWeirdOfRepair hm hp hp3 hf hd ht hnd hdiv hg he hl _ hc
  rcases hs with h | ⟨h,h'⟩
  · by_cases b : E+L ≤ xs.sum
    · exact .inr (.inl b)
    left
    have lt : p*d < m+L := by omega
    by_contra! hn
    nlinarith only [Nat.mul_le_mul_left p h,lt,hn,Nat.mul_le_mul_right L hp3]
  · right; left
    have bound := Nat.mul_le_mul_right d h
    have low := Nat.mul_le_mul_left E hd
    nlinarith only [he,ht,h',bound,low]
#print axioms notWeirdOfBaseWindow

/-- A sufficiently large base needs no multiplier-dependent size test. -/
theorem notWeirdOfSquareMargin {xs : List ℕ} {m p d L E : ℕ}
    (hm : Odd m) (hp : Odd p) (hp3 : 3 ≤ p) (hf : ¬p ∣ m)
    (hd : 2 ≤ d) (ht : m=xs.sum+d) (hnd : xs.Nodup)
    (hdiv : ∀ x ∈ xs, x ∈ m.properDivisors)
    (hg : Gap (m::xs) d) (he : E+p*d=m+xs.sum) (hl : L ≤ E)
    (hs : 192*L*L ≤ m) (hu : Attains xs 1) (hc : Covers xs L) :
    ¬ (p*m).Weird := by
  by_cases hd' : 13*L ≤ d
  · exact notWeirdOfBaseWindow hm hp hp3 hf hd ht hnd hdiv hg he hl (.inl hd') hc
  apply notWeirdOfRepair hm hp hp3 hf hd ht hnd hdiv hg he hl _ hc
  have hl1 : 1 ≤ L := by omega
  have hbig : 192*L ≤ m := by nlinarith only [hs,Nat.mul_le_mul_right L hl1]
  by_cases hp' : p ≤ 16*L
  · left; nlinarith only [hs,Nat.mul_le_mul_right L hp']
  right
  by_cases h : E+L ≤ xs.sum
  · exact .inl h
  right
  by_cases hh : m+2*L ≤ E
  · exact .inl ⟨hh,by omega⟩
  have pd := Nat.mul_le_mul_left p hd
  rw [Nat.mul_comm p 2] at pd
  exact .inr ⟨hu,by omega,by omega⟩
#print axioms notWeirdOfSquareMargin

/-- Add a digit whose step is at most the permitted gap. -/
theorem gapInsert {xs : List ℕ} {D w : ℕ} (hg : Gap xs D)
    (hw : w ≤ xs.sum+D) : Gap (w::xs) D := by
  intro y hy
  rw [List.sum_cons] at hy
  by_cases h : w ≤ y
  · obtain ⟨i,h1,h2,hi⟩ := hg (y-w) (by omega)
    exact ⟨w+i,by omega,by omega,.take w hi⟩
  by_cases lo : y ≤ xs.sum
  · obtain ⟨i,h1,h2,hi⟩ := hg y lo
    exact ⟨i,h1,h2,.skip w hi⟩
  obtain ⟨j,hj,he⟩ := complement (zeroSum xs)
  exact ⟨j,by omega,by omega,.skip w hj⟩

/-- The list is stored in decreasing order, with the largest digit at the head. -/
def Steps (D : ℕ) : List ℕ → Prop
  | [] => True
  | w :: xs => w ≤ xs.sum+D ∧ Steps D xs

private theorem lessSum {xs : List ℕ} {y : ℕ} (h : Attains xs y) : y ≤ xs.sum := by
  induction h with
  | empty => exact le_rfl
  | skip w h ih => rw [List.sum_cons]; omega
  | take w h ih => rw [List.sum_cons]; omega

private theorem eraseAbove {xs : List ℕ} {y w : ℕ}
    (h : Attains (w::xs) y) (hy : y<w) : Attains xs y := by
  cases h with
  | skip _ ha => exact ha
  | take _ ha => omega

theorem gapOfSteps {D : ℕ} (hD : 0 < D) {xs : List ℕ}
    (h : Steps D xs) : Gap xs D := by
  induction xs with
  | nil =>
    intro y hy
    simp only [List.sum_nil] at hy
    exact ⟨0,by omega,by omega,.empty⟩
  | cons w xs ih =>
    rw [Steps] at h
    exact gapInsert (ih h.2) h.1

private theorem stepsBelow {D T : ℕ} {xs : List ℕ}
    (hs : xs.Pairwise (· ≥ ·)) (hb : ∀ x ∈ xs, x ≤ T)
    (h : ∀ y < T, ∃ i ≤ y, y < i+D ∧ Attains xs i) : Steps D xs := by
  induction xs generalizing T with
  | nil => trivial
  | cons w xs ih =>
    rw [List.pairwise_cons] at hs
    have hw := hb w List.mem_cons_self
    have hd : ∀ y < w, ∃ i ≤ y, y < i+D ∧ Attains xs i := by
      intro y hy
      obtain ⟨i,h1,h2,hi⟩ := h y (by omega)
      exact ⟨i,h1,h2,eraseAbove hi (by omega)⟩
    rw [Steps]
    refine ⟨?_,ih hs.2 hs.1 hd⟩
    by_cases hz : w=0
    · omega
    obtain ⟨i,h1,h2,hi⟩ := hd (w-1) (by omega)
    have ho := lessSum hi
    omega

theorem gapIffSteps {D : ℕ} {xs : List ℕ} (hD : 0<D)
    (hs : xs.Pairwise (· ≥ ·)) : Gap xs D ↔ Steps D xs := by
  refine ⟨fun h => stepsBelow (T:=xs.sum) hs ?_ (fun y hy => h y hy.le),gapOfSteps hD⟩
  intro x hx
  exact List.single_le_sum (fun t _ => Nat.zero_le t) x hx
#print axioms gapIffSteps
end Repair207
