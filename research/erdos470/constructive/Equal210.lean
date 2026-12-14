import Floor209

namespace Floor209

def below (n b : ℕ) := n.divisors.filter (· < b)

private theorem scaled210 {k : ℕ} (hk : 0 < k) (s : Finset ℕ) :
    (∑ d ∈ s.image (k * ·), d) = k * ∑ d ∈ s, d := by
  rw [Finset.sum_image, Finset.mul_sum]
  exact fun _ _ _ _ e => Nat.eq_of_mul_eq_mul_left hk e

private theorem max210 {C t : ℕ} (ht : 1<t) (pos : 0<C) (f : ¬ t ∣ C)
    (skip : ∀ j, j ∣ C → t < j → ¬ j ≤ t*t) :
    ∃ L, 0<L ∧ L<t ∧ L ∣ C ∧ ∀ j, j ∣ C → j ≤ t → j ∣ L := by
  let s := below C t
  have one : 1 ∈ s := Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨one_dvd _,pos.ne'⟩,ht⟩
  let L := s.max' ⟨1,one⟩
  have mem : L ∈ s := s.max'_mem _
  obtain ⟨mem,lt⟩ := Finset.mem_filter.mp mem
  have dl := (Nat.mem_divisors.mp mem).1
  have lp := Nat.pos_of_dvd_of_pos dl pos
  refine ⟨L,lp,lt,dl,?_⟩
  intro j dj jt
  have dv := Nat.lcm_dvd dl dj
  have lt' : L.lcm j < t := by
    rcases lt_trichotomy (L.lcm j) t with h|h|h
    · exact h
    · exact (f (h ▸ dv)).elim
    · exact (skip _ dv h ((Nat.lcm_le_mul lp (Nat.pos_of_dvd_of_pos dj pos)).trans
        (Nat.mul_le_mul lt.le jt))).elim
  have le : L.lcm j ≤ L := Finset.le_max' s _
    (Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dv,pos.ne'⟩,lt'⟩)
  have eq := le.antisymm (Nat.le_of_dvd (Nat.pos_of_dvd_of_pos dv pos) (Nat.dvd_lcm_left _ _))
  exact eq ▸ Nat.dvd_lcm_right L j

private theorem large210 {C t L : ℕ} (pos : 0<C) (lp : 0<L)
    (all : ∀ j, j ∣ C → j ≤ t → j ∣ L) :
    L * (∑ d ∈ C.divisors with ¬ t*d < C, d) ≤ C * sig L := by
  unfold sig
  rw [← scaled210 lp, ← scaled210 pos]
  apply Finset.sum_le_sum_of_subset
  intro z hz
  obtain ⟨d,hd,rfl⟩ := Finset.mem_image.mp hz
  obtain ⟨hd,ge⟩ := Finset.mem_filter.mp hd
  have dd := (Nat.mem_divisors.mp hd).1
  have dp := Nat.pos_of_dvd_of_pos dd pos
  obtain ⟨j,eq⟩ := dd
  have dj : j ∣ C := ⟨d,eq.trans (mul_comm _ _)⟩
  have jt : j ≤ t := le_of_mul_le_mul_left (by rw [← eq,mul_comm]; omega : d*j ≤ d*t) dp
  obtain ⟨u,eu⟩ := all j dj jt
  refine Finset.mem_image.mpr ⟨u,Nat.mem_divisors.mpr ⟨⟨j,eu.trans (mul_comm _ _)⟩,lp.ne'⟩,?_⟩
  rw [eq,eu]
  ring

private theorem cost210 {C t a g : ℕ} (p : t.Prime) (f : ¬ t ∣ C) (pos : 0 < C)
    (step : g + (∑ d ∈ below (C*t^(a+1)) C, d) ≤ C) :
    g + t * (∑ d ∈ C.divisors with t*d < C, d) ≤ D C := by
  let A := C.divisors.erase C
  let B := (C.divisors.filter (fun d => t*d<C)).image (t * ·)
  have dis : Disjoint A B := by
    rw [Finset.disjoint_left]
    intro d hd hb
    have dd := (Nat.mem_divisors.mp (Finset.mem_erase.mp hd).2).1
    obtain ⟨u,_,rfl⟩ := Finset.mem_image.mp hb
    exact f (dvd_trans (dvd_mul_right _ _) dd)
  have nz : C*t^(a+1) ≠ 0 := (Nat.mul_pos pos (pow_pos p.pos _)).ne'
  have sub : A ∪ B ⊆ below (C*t^(a+1)) C := by
    intro d hd
    rcases Finset.mem_union.mp hd with h|h
    · obtain ⟨ne,mem⟩ := Finset.mem_erase.mp h
      have dd := (Nat.mem_divisors.mp mem).1
      exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr
        ⟨dvd_trans dd (dvd_mul_right _ _),nz⟩,(Nat.le_of_dvd pos dd).lt_of_ne ne⟩
    · obtain ⟨u,hu,rfl⟩ := Finset.mem_image.mp h
      obtain ⟨mem,lt⟩ := Finset.mem_filter.mp hu
      refine Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨?_,nz⟩,lt⟩
      rw [mul_comm t u,pow_succ]
      exact Nat.mul_dvd_mul (Nat.mem_divisors.mp mem).1 (dvd_mul_left _ _)
  have le := Finset.sum_le_sum_of_subset (f := fun d => d) sub
  rw [Finset.sum_union dis] at le
  unfold B at le
  rw [scaled210 p.pos] at le
  have eq : (∑ d ∈ A, d) + C = sig C :=
    Finset.sum_erase_add _ (fun d => d) (Nat.mem_divisors.mpr ⟨dvd_refl _,pos.ne'⟩)
  unfold D
  omega

theorem equal210 {C t a g : ℕ} (p : t.Prime) (odd : Odd t) (f : ¬ t ∣ C) (pos : 0 < C)
    (small : ∀ L, L ∣ C → 1 < L → 2 ≤ D L)
    (step : g + (∑ d ∈ below (C*t^(a+1)) C, d) ≤ C) :
    ∃ x : ℕ, g+x ≤ D C ∧ ((∃ j : ℕ, t<j ∧ j≤t*t ∧ t*C≤x*j) ∨
      (∃ L : ℕ, L<t ∧ 2*t*C ≤ L*(t*D C+x))) := by
  let Y := ∑ d ∈ C.divisors with t*d < C, d
  refine ⟨t*Y,cost210 p f pos step,?_⟩
  by_cases hit : ∃ j, j ∣ C ∧ t < j ∧ j ≤ t*t
  · obtain ⟨j,dj,lt,le⟩ := hit
    left
    refine ⟨j,lt,le,?_⟩
    obtain ⟨d,eq⟩ := dj
    have dd : d ∣ C := ⟨j,eq.trans (mul_comm _ _)⟩
    have td : t*d < C := (Nat.mul_lt_mul_of_pos_right lt (Nat.pos_of_dvd_of_pos dd pos)).trans_eq eq.symm
    have low : d ≤ Y := Finset.single_le_sum (f := fun d => d) (fun _ _ => Nat.zero_le _)
      (Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dd,pos.ne'⟩,td⟩)
    rw [mul_assoc,eq,mul_comm j d]
    exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ low)
  right
  push Not at hit
  obtain ⟨L,lp,lt,dl,all⟩ := max210 p.one_lt pos f (fun j dj hj => not_le.mpr (hit j dj hj))
  have le := large210 pos lp all
  have split : Y + (∑ d ∈ C.divisors with ¬ t*d < C, d) = sig C :=
    Finset.sum_filter_add_sum_filter_not _ (fun d => t*d<C) (fun d => d)
  have lo : 2*C ≤ D C + sig C := by unfold D; omega
  rw [← split] at lo
  rcases (show 1 ≤ L from lp).eq_or_lt with eq|gt
  · subst L
    have ht : 2<t := by
      obtain ⟨i,hi⟩ := odd
      have := p.two_le
      omega
    refine ⟨2,ht,?_⟩
    rw [one_mul, show sig 1 = 1 by simp [sig],mul_one] at le
    have aux : C ≤ D C + Y := by omega
    nlinarith only [Nat.mul_le_mul_left t aux]
  · refine ⟨L,lt,?_⟩
    have h := small L dl gt
    unfold D at h
    have aux : sig L + 2 ≤ 2*L := by omega
    have key : 2*C ≤ L*(D C+Y) := by
      nlinarith only [Nat.mul_le_mul_left L lo,le,Nat.mul_le_mul_left C aux]
    nlinarith only [Nat.mul_le_mul_left t key]

#print axioms equal210
end Floor209
