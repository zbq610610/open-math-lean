# open-math-lean

Automated research on open mathematical problems: literature notes, proofs, Lean 4 formalizations and paper drafts.

All work is AI-assisted (Claude). Results marked "partial" or "conjecture" are not claimed as complete proofs.

## Layout

- `PROTOCOL.md` — rules every automated session follows (in Chinese)
- `docs/DUET_WORKFLOW.md` — how to work in the Claude Duet cloud environment: Lean checked via CI (`scripts/ci_wait.sh`), literature via WebFetch (in Chinese)
- `PROGRESS.md` — current status and log
- `problems/` — one folder per problem: selection, literature, roadmap, results, review, paper
- `OpenMath/` — Lean 4 formalizations (Mathlib). No `sorry` allowed; checked by `scripts/check.sh` and CI
- `Drafts/` — unfinished Lean, not part of the verified library
- `ERRATA.md`, `NEEDS_HUMAN.md`
