import OpenMath

/-!
# Axiom audit

Every main theorem of this repository must be listed here.
`scripts/check.sh` fails unless each depends only on `propext`, `Classical.choice`, `Quot.sound`.
-/

#print axioms OpenMath.sanity
