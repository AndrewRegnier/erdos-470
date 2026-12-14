import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

namespace OddWeird

def successorRatio (n : ℕ) : ℚ := 1 + 1 / n

theorem successorRatio_antitone {a b : ℕ} (ha : 0 < a) (hab : a ≤ b) :
    successorRatio b ≤ successorRatio a := by
  unfold successorRatio
  have h : (1 : ℚ) / b ≤ 1 / a := one_div_le_one_div_of_le (by exact_mod_cast ha) (by exact_mod_cast hab)
  linarith

theorem ratioProduct_one_le (xs : List ℕ) : 1 ≤ (xs.map successorRatio).prod := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.prod_cons]
    have hx : 1 ≤ successorRatio x := by
      unfold successorRatio
      have : (0 : ℚ) ≤ 1 / (x : ℚ) := by positivity
      linarith
    nlinarith

theorem successorRatioProduct_compare {xs ys : List ℕ}
    (h : List.Forall₂ (fun x y => 0 < y ∧ y ≤ x) xs ys) :
    (xs.map successorRatio).prod ≤ (ys.map successorRatio).prod := by
  induction h with
  | nil => simp
  | @cons x y xs ys hxy htail ih =>
    simp only [List.map_cons, List.prod_cons]
    have ht : 0 ≤ (ys.map successorRatio).prod := by
      have h := ratioProduct_one_le ys
      linarith
    have hx : 0 ≤ successorRatio x := by
      unfold successorRatio
      positivity
    have hs : 0 ≤ (xs.map successorRatio).prod := by
      have h := ratioProduct_one_le xs
      linarith
    have hy : 0 ≤ successorRatio y := by
      unfold successorRatio
      positivity
    exact mul_le_mul (successorRatio_antitone hxy.1 hxy.2) ih hs hy

theorem successorRatioProduct_extra (xs ys zs : List ℕ)
    (h : List.Forall₂ (fun x y => 0 < y ∧ y ≤ x) xs ys) :
    (xs.map successorRatio).prod ≤ ((ys ++ zs).map successorRatio).prod := by
  have h1 := ratioProduct_one_le zs
  rw [List.map_append, List.prod_append]
  have hy : 0 ≤ (ys.map successorRatio).prod := le_trans (by norm_num) (ratioProduct_one_le ys)
  nlinarith [successorRatioProduct_compare h]

def coprimeComparisonRows : List (List ℕ) :=
  [[11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97],
   [3, 13, 19, 31, 37, 43, 61, 67, 73, 79, 97, 103, 109, 127, 139, 151, 157, 163, 181, 193, 199],
   [3, 7, 19, 31, 37, 43, 61, 67, 73, 79, 103, 109, 127, 151, 157, 163, 193, 199, 211, 229, 241],
   [5, 13, 17, 23, 31, 37, 41, 43, 47, 53, 61, 67, 71, 73, 83, 97, 101, 103, 107, 113, 127],
   [5, 7, 17, 23, 31, 37, 43, 47, 53, 61, 67, 71, 73, 101, 103, 107, 113, 127, 131, 137, 151],
   [5, 11, 13, 17, 23, 31, 37, 41, 47, 53, 61, 67, 71, 73, 83, 97, 101, 103, 107, 113, 127],
   [5, 7, 11, 23, 31, 37, 47, 53, 61, 67, 71, 73, 101, 103, 107, 113, 127, 137, 151, 157, 163],
   [5, 7, 11, 17, 31, 37, 47, 53, 61, 71, 73, 103, 107, 113, 127, 137, 151, 157, 163, 173, 191],
   [5, 7, 11, 17, 23, 37, 47, 53, 61, 71, 73, 103, 107, 113, 127, 151, 157, 163, 173, 191, 193],
   [5, 7, 11, 17, 23, 31, 47, 53, 71, 73, 103, 107, 113, 127, 151, 157, 163, 173, 191, 193, 211],
   [5, 7, 11, 17, 23, 31, 37, 47, 53, 71, 103, 107, 113, 127, 151, 157, 163, 173, 191, 193, 211],
   [7, 11, 17, 19, 23, 29, 31, 37, 43, 47, 53, 59, 61, 67, 71, 73, 79, 89, 101, 103, 107]]

/-- Exact rational product bounds only; enumeration and tree coverage are separate. -/
theorem coprimeComparisonProducts_lt_two :
    ∀ row ∈ coprimeComparisonRows, (row.map successorRatio).prod < 2 := by
  intro row h
  simp only [coprimeComparisonRows, List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [successorRatio, List.map, List.prod_cons, List.prod_nil]

/-- Finite admissibility table: cutoff and every allowed smaller next prime. -/
def coprimePrefixCases : List (List ℕ × ℕ × List ℕ) :=
  [([], 11, [3, 5, 7]),
   ([3], 13, [7]),
   ([3, 7], 19, []),
   ([5], 13, [7, 11]),
   ([5, 7], 17, [11]),
   ([5, 11], 13, []),
   ([5, 7, 11], 23, [17]),
   ([5, 7, 11, 17], 31, [23]),
   ([5, 7, 11, 17, 23], 37, [31]),
   ([5, 7, 11, 17, 23, 31], 47, [37]),
   ([5, 7, 11, 17, 23, 31, 37], 47, []),
   ([7], 11, [])]

def admissibleFor (pre : List ℕ) (p : ℕ) : Bool :=
  decide (p.Prime ∧ Odd p ∧ Nat.Coprime pre.prod (p+1))

def smallNext (pre : List ℕ) (cutoff : ℕ) : List ℕ :=
  (List.range cutoff).filter (fun p => admissibleFor pre p && decide (pre.all (· < p)))

/-- Finite next-prime branches only. The symbolic rank step remains separate. -/
theorem coprimePrefixCases_smallNext :
    ∀ entry ∈ coprimePrefixCases, smallNext entry.1 entry.2.1 = entry.2.2 := by
  intro entry h
  simp only [coprimePrefixCases, List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide

/-- Every comparison row is its prefix followed by the first required
admissible tail primes through the recorded finite bound 241. -/
def admissibleTail (pre : List ℕ) (cutoff : ℕ) : List ℕ :=
  ((List.range 242).drop cutoff).filter (admissibleFor pre)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
theorem coprimeComparisonRows_tailTable :
    ∀ i : Fin 12,
      (coprimeComparisonRows[i.val]!).drop (coprimePrefixCases[i.val]!).1.length =
        (admissibleTail (coprimePrefixCases[i.val]!).1
          (coprimePrefixCases[i.val]!).2.1).take (21 - (coprimePrefixCases[i.val]!).1.length) := by
  intro i
  fin_cases i <;> decide

end OddWeird
