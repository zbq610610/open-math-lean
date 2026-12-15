import OpenMath

/-!
# Axiom audit

Every main theorem of this repository must be listed here.
`scripts/check.sh` fails unless each depends only on `propext`, `Classical.choice`, `Quot.sound`.
-/

#print axioms OpenMath.sanity
#print axioms OpenMath.MPSpread.rep_lower_bound
#print axioms OpenMath.MPSpread.rep_lower_bound_ceil
#print axioms OpenMath.MPSpread.target_step
#print axioms OpenMath.MPSpread.target_step_iter
