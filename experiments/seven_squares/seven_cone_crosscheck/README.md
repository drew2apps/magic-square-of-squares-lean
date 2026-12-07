# seven_cone_crosscheck: each cone family's curves through the other family's 2-descent program (run 16, research round 14)

Written with Claude (an AI model) for this project (agent I16c, the run-16 integrator).

**What.** `NOTES.md` and two scripts: the 12 Jacobians of the symmetric family through `seven_cone_diagonal/h2descent.py`
(`cross_sym_by_diag.py`, 35 s) and six curves of the diagonal family through `seven_cone_symmetric/hyp2descent.py`
(`cross_diag_by_sym.py`, 7.5 min; with `all` one slow case more). All Selmer dimensions agree (12 of 12, 6 of 6). The
two programs were written by sub-agents that did not see each other's work and use different sets `S`.

**Tier.** D (a computation comparing two programs of the same session).

**Reviewer.** z50, indirectly: its own third 2-descent (`reviews/checks/z50/z50_descent.py`) reproduces the six
Selmer bounds the closures use. These two scripts were not rerun by a reviewer and are not in CI.

**Depends on.** The two sibling folders; PARI/cypari2 (no Sage).

**Files.** As delivered.
