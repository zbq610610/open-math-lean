import Mathlib

/-!
# Lower bound for the repetition number of triangulations with minimum degree 5

Problem 001 (`problems/001-mp-spread`). For a plane triangulation on `n` vertices the
handshake identity gives `∑ deg = 6n - 12`. If every degree is at least `5` and no degree
value occurs more than `r` times, then `n + 12 ≤ 3r` and `12 ≤ r`.

Planarity is not formalised here (Mathlib has no plane graphs); the theorem takes the
degree function and the identity `∑ deg + 12 = 6n` as hypotheses.
-/

namespace OpenMath.MPSpread

open Finset

/-- Counting lower bound: with all degrees `≥ 5`, `∑ deg + 12 = 6n`, and each degree value
occurring at most `r` times, we get `n + 12 ≤ 3r` and `12 ≤ r`. -/
theorem rep_lower_bound {V : Type*} [Fintype V] (deg : V → ℕ)
    (hmin : ∀ v, 5 ≤ deg v)
    (hsum : (∑ v, deg v) + 12 = 6 * Fintype.card V)
    (r : ℕ) (hr : ∀ d, (univ.filter (fun v => deg v = d)).card ≤ r) :
    Fintype.card V + 12 ≤ 3 * r ∧ 12 ≤ r := by
  have ha := hr 5
  have hb := hr 6
  rw [Finset.card_filter] at ha hb
  have h1 : ∑ _v : V, 7 ≤
      ∑ v : V, (deg v + 2 * (if deg v = 5 then 1 else 0) + (if deg v = 6 then 1 else 0)) := by
    apply Finset.sum_le_sum
    intro v _
    have := hmin v
    split_ifs <;> omega
  have h2 : ∑ v : V, ((if deg v = 5 then 1 else 0) + (if deg v = 6 then 1 else 0)) ≤
      ∑ _v : V, 1 := by
    apply Finset.sum_le_sum
    intro v _
    split_ifs <;> omega
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, Finset.card_univ,
    smul_eq_mul, mul_one] at h1 h2
  constructor <;> omega

/-- The same bound in ceiling form: `r ≥ max 12 ⌈(n + 12) / 3⌉`. -/
theorem rep_lower_bound_ceil {V : Type*} [Fintype V] (deg : V → ℕ)
    (hmin : ∀ v, 5 ≤ deg v)
    (hsum : (∑ v, deg v) + 12 = 6 * Fintype.card V)
    (r : ℕ) (hr : ∀ d, (univ.filter (fun v => deg v = d)).card ≤ r) :
    max 12 ((Fintype.card V + 12 + 2) / 3) ≤ r := by
  obtain ⟨h1, h2⟩ := rep_lower_bound deg hmin hsum r hr
  apply max_le h2
  omega

/-- Arithmetic only: the target value `⌈(n + 12) / 3⌉` grows by exactly 2 when `n` grows
by 6. (Motivation, not formalised here: inserting one tube period adds two vertices of
each degree 5, 6, 7.) -/
theorem target_step (n : ℕ) : (n + 6 + 12 + 2) / 3 = (n + 12 + 2) / 3 + 2 := by
  omega

/-- Arithmetic only: after inserting `t` periods (`n` grows by `6t`) the target value
grows by exactly `2t`. -/
theorem target_step_iter (n t : ℕ) : (n + 6 * t + 12 + 2) / 3 = (n + 12 + 2) / 3 + 2 * t := by
  omega

end OpenMath.MPSpread
