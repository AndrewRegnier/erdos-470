import DivisorIntervals
namespace Internal470
open OddWeird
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

def Gap (xs : List ℕ) (G : ℕ) : Prop :=
  ∀ y ≤ xs.sum, ∃ i ≤ y, y < i + G ∧ Attains xs i

theorem twoDigits {ds : List ℕ} {G y : ℕ}
    (hg : Gap (1 :: ds) G) (hy : y ≤ (1 :: ds).sum) (hp : 0 < y) :
    ∃ i j, i < j ∧ j ≤ y ∧ y ≤ i + G ∧ Attains (1 :: ds) i ∧ Attains (1 :: ds) j := by
  obtain ⟨u, hu, hb, ha⟩ := hg y hy
  by_cases he : u = y
  · subst u
    obtain ⟨i, hi, h, a⟩ := hg (y-1) (by omega)
    exact ⟨i,y,by omega,le_rfl,by omega,a,ha⟩
  cases ha with
  | skip _ h => exact ⟨_,_,by omega,by omega,by omega,.skip 1 h,.take 1 h⟩
  | take _ h => exact ⟨_,_,by omega,by omega,by omega,.skip 1 h,.take 1 h⟩

theorem twoWindowLift {xs ds : List ℕ} {V L z G : ℕ}
    (hc : Covers xs L) (hg : Gap (1 :: ds) G)
    (hz : 0 < z) (hgap : V + 2*L ≤ xs.sum + z)
    (hw : z*(G+1) + 2*L ≤ V + xs.sum + 1)
    (hsmall : z + 2*L ≤ xs.sum + 1)
    (hspan : V + xs.sum ≤ z * (1 :: ds).sum) :
    Covers ((V :: xs) ++ (1 :: ds).map (z * ·)) L := by
  have low : ∀ t, L ≤ t → t ≤ z*(1 :: ds).sum + L →
      Attains ((V :: xs) ++ (1 :: ds).map (z * ·)) t := by
    intro t ht hb
    have join : ∀ i, Attains (1 :: ds) i → z*i+L ≤ t →
        t+L ≤ z*i+V+xs.sum → (t+L ≤ z*i+xs.sum ∨ z*i+V+L ≤ t) →
        Attains ((V :: xs) ++ (1 :: ds).map (z * ·)) t := by
      intro i hi h1 h2 h3
      have h : Attains (V :: xs) (t-z*i) := by
        rcases h3 with h|h
        · exact .skip V (hc _ (by omega) (by omega))
        · have a := Attains.take V (hc (t-z*i-V) (by omega) (by omega))
          rwa [show V+(t-z*i-V)=t-z*i by omega] at a
      have a := attainsAppend h (attainsScale z hi)
      rwa [show t-z*i+z*i=t by omega] at a
    let y := (t-L)/z
    have h1 : z*y ≤ t-L := Nat.mul_div_le _ _
    have h2 : t-L < z*(y+1) := by
      rw [Nat.mul_comm]
      exact (Nat.div_lt_iff_lt_mul hz).mp (by exact Nat.lt_succ_self y)
    have hy : y ≤ (1 :: ds).sum := by
      apply Nat.le_of_mul_le_mul_left _ hz
      omega
    by_cases h0 : y=0
    · obtain ⟨i,hi,_,a⟩ := hg 0 (Nat.zero_le _)
      have : i=0 := by omega
      subst i
      rw [h0,Nat.zero_add,Nat.mul_one] at h2
      apply join 0 a <;> simp only [Nat.mul_zero] <;> omega
    obtain ⟨i,j,hij,hj,hg',ai,aj⟩ := twoDigits hg hy (Nat.pos_of_ne_zero h0)
    have m1 := Nat.mul_le_mul_left z hj
    have m2 := Nat.mul_le_mul_left z hg'
    have m3 := Nat.mul_le_mul_left z hij
    rw [Nat.mul_add] at m2
    rw [Nat.mul_succ] at h2 m3 hw
    by_cases h : t+L ≤ z*j+xs.sum ∨ z*j+V+L ≤ t
    · apply join j aj <;> omega
    · apply join i ai <;> omega
  intro t ht hb
  by_cases h : t ≤ z*(1 :: ds).sum + L
  · exact low t ht h
  have sm : ∀ ys : List ℕ, (ys.map (z * ·)).sum = z*ys.sum := by
    intro ys
    induction ys with
    | nil => simp
    | cons _ _ ih => simp only [List.map_cons,List.sum_cons,ih,Nat.mul_add]
  simp only [List.sum_append,sm,List.sum_cons] at hb hspan h
  obtain ⟨u,hu,eq⟩ := complement (low (V+xs.sum+z*(1+ds.sum)-t) (by omega)
    (by simp only [List.sum_cons]; omega))
  simp only [List.sum_append,sm,List.sum_cons] at eq
  rwa [show u=t by omega] at hu
#print axioms twoWindowLift
end Internal470

namespace Internal470
open OddWeird

/-- The saturation inequality and a deficiency margin force the large-layer width. -/
theorem dynamicWidth {p S D k G L : ℕ}
    (hd : 0 < D) (hp : 0 < p)
    (hsat : D * (p-1) < k*S)
    (hcount : k*(G+1) < D)
    (hsize : D*(G+1+2*L) ≤ S) :
    p*(G+1)+2*L ≤ S+1 := by
  have a := Nat.mul_le_mul_right (G+1) hsat.le
  have b := Nat.mul_le_mul_right S hcount
  have c : D * ((p-1)*(G+1)+(G+1+2*L)) ≤ D*S := by
    calc
      _ = D*(p-1)*(G+1)+D*(G+1+2*L) := by ring
      _ ≤ k*S*(G+1)+S := Nat.add_le_add a hsize
      _ = (k*(G+1)+1)*S := by ring
      _ ≤ D*S := b
  have e := Nat.le_of_mul_le_mul_left c hd
  rw [show p*(G+1)=(p-1)*(G+1)+(G+1) by
    conv => lhs; rw [show p=p-1+1 by omega]
    ring]
  omega

theorem coveredDynamicLayer {xs ds : List ℕ} {V L p G D k : ℕ}
    (hc : Covers xs L) (hg : Gap (1 :: ds) G)
    (hp : 0 < p) (hgap : V + 2*L ≤ xs.sum + p)
    (hsmall : p + 2*L ≤ xs.sum + 1)
    (hspan : V + xs.sum ≤ p * (1 :: ds).sum)
    (hd : 0 < D) (hsat : D*(p-1) < k*(V+xs.sum))
    (hcount : k*(G+1) < D)
    (hsize : D*(G+1+2*L) ≤ V+xs.sum) :
    Covers ((V :: xs) ++ (1 :: ds).map (p * ·)) L :=
  twoWindowLift hc hg hp hgap (dynamicWidth hd hp hsat hcount hsize) hsmall hspan
#print axioms coveredDynamicLayer
end Internal470

namespace Internal470
open OddWeird

/-- A fresh multiplier need not itself be prime.  The two layers alone
    suffice, even when the base list omits some proper divisors. -/
theorem notWeirdFreshTwoWindows {ds : List ℕ} {m p L G D : ℕ}
    (hm : 0 < m) (hp : 1 < p) (hf : ¬ p ∣ m)
    (hd : (1 :: ds).Nodup)
    (hdiv : ∀ d ∈ 1 :: ds, d ∈ m.properDivisors)
    (hc : Covers (1 :: ds) L) (hg : Gap (1 :: ds) G)
    (hD : m = (1 :: ds).sum + D) (hcount : G+1 < D)
    (hsize : D*(G+1+2*L) ≤ m + (1 :: ds).sum)
    (hgap : D + 2*L ≤ p)
    (hsmall : p + 2*L ≤ (1 :: ds).sum + 1)
    (hspan : m + (1 :: ds).sum ≤ p * (1 :: ds).sum)
    (hex : p*D+L ≤ m + (1 :: ds).sum) : ¬ (p*m).Weird := by
  let xs := 1 :: ds
  have pos : 0 < p := by omega
  have sat : D*(p-1) < 1*(m + (1 :: ds).sum) := by
    rw [Nat.mul_sub, Nat.mul_one, Nat.one_mul, Nat.mul_comm D p]
    omega
  have cov := coveredDynamicLayer hc hg pos (V:=m) (by omega) hsmall hspan
    (by omega) sat (by omega) hsize
  have base : ∀ d ∈ m :: xs, d ∣ m ∧ d ≤ m := by
    intro d h
    rcases List.mem_cons.mp h with rfl|h
    · exact ⟨dvd_refl _,le_rfl⟩
    obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (hdiv d h)
    exact ⟨u,v.le⟩
  have nodup : ((m :: xs) ++ xs.map (p * ·)).Nodup := by
    apply List.nodup_append.mpr
    refine ⟨List.nodup_cons.mpr ⟨?_,hd⟩,List.Nodup.map
      (fun _ _ h => Nat.eq_of_mul_eq_mul_left pos h) hd,?_⟩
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
        simpa using Nat.mul_lt_mul_of_pos_right hp hm)⟩
    obtain ⟨y,hy,rfl⟩ := List.mem_map.mp h
    obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (hdiv y hy)
    exact ⟨Nat.mul_dvd_mul_left _ u,Nat.mul_lt_mul_of_pos_left v pos⟩
  have sm : ∀ ys : List ℕ, (ys.map (p * ·)).sum = p*ys.sum := by
    intro ys
    induction ys with
    | nil => simp
    | cons _ _ ih => simp only [List.map_cons,List.sum_cons,ih,Nat.mul_add]
  have hm' := Nat.mul_le_mul_right m hp.le
  rw [Nat.one_mul] at hm'
  have eq := congrArg (p * ·) hD
  simp only [Nat.mul_add] at eq
  apply notWeirdOfInterval (Nat.mul_pos pos hm) nodup proper
    (e := m + xs.sum - p*D) _ cov
  · unfold xs; omega
  · omega
  · rw [List.sum_append,sm,List.sum_cons]
    unfold xs
    omega
#print axioms notWeirdFreshTwoWindows
end Internal470
