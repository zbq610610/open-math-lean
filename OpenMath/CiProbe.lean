import Mathlib

/-! Temporary probe: this file must make CI fail (one sorry, one type error). -/

theorem OpenMath.ciProbeSorry : (1 : ℕ) = 1 := by sorry

theorem OpenMath.ciProbeWrong : (2 : ℕ) + 2 = 5 := by norm_num
