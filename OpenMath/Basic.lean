import Mathlib

/-! Sanity check: the toolchain and Mathlib load. -/

theorem OpenMath.sanity : (2 : ℕ) + 2 = 4 := by norm_num
