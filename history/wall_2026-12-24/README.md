Written with Claude (an AI model) for this project, 24 December 2026 (UTC), by DOCS for the integration INT095, after release 0.9.2. Not checked by a person.

# `history/wall_2026-12-24/`: the record of the wall rounds of 23–24 December 2026

**Nothing in this folder is evidence for a tier or count**: [LEDGER.md](../../LEDGER.md) is the authority. This is the
record of the "wall" research rounds of 23–24 December 2026 (an AI research session, its agents and its separate AI
reviews), as their reports were delivered: each file is copied byte for byte from the round's output folders, with only
the machine paths of the workspaces written `<workspace>/` (the counts are below). No file has been edited otherwise;
the corrections a reader needs are in this README. Several of the files are working reports written for the owner of the repository and address him. **Everything here is tier D**, AI-written, and no person has read it.
The three results of the rounds that entered `LEDGER.md` were repackaged with their own programs and reviews and rest on those folders, not on this record: "Three primes, squarefree" (`experiments/centre_primes/nine_three_primes_squarefree/`), "The class censuses of W (surface W)" (`experiments/exceptional_locus/surface_w/class_census/`) and "The sign law for the twisted surfaces `W_k` (surface W)" (`experiments/exceptional_locus/surface_w/twists_sign/`), whose proof B's hand case analyses are the two records `proof_g.md`, `proof_g2.md` here.

## Read first: corrections

1. **Much of what the rounds derived was already known.** The rounds re-derived results that were already in this
   repository or in the public notes of C. D. Long (github long-mathematics/magic-square-of-squares, commit 1699c2ee,
   notes of 8 to 13 December 2026) and U. Schwarz (github uwe-schwarz/magic-squares-of-squares, commit d35c18fd,
   August 2026), both unrefereed and AI-assisted by their own description. In particular (from `FRONTIER.md`, bottom
   line, and the round's final report, sections 0 and 15.4, which is not copied here): the étale covers of the smooth
   locus `(ℤ/2)^7` and the orbifold group of order `2^15` (already this repository's R-085-MS, release 0.8.5, and in
   Long's `notes/progression-covers.md`, by coset enumeration too); the eight progressions and their gcds, among them the
   two diagonal classes `ρ1`, `ρ2` (Long's `A, B`); the fourth-power sign law (Long, 12 December 2026); the exclusion of
   two-prime and `pqr` centre roots (Schwarz's `two-block-exponent-one.md` and `three-block-squarefree.md`; Long proposes
   more). `wall_r2_REPORT.md` also re-derived results of this repository's research of 8 December 2026 (its own
   correction at its head: its "Theorem S", "Lemma E" and "Law S"). Where a report here says "new" or "not found",
   read "new to this session". The literature file `lit2.md` had most of this at 02:30 UTC; it was not carried into the
   later part of the rounds.
2. **The session's master document is not copied here.** It was a working document that reduced the problem to three unproved statements, called A5, A8 and A9 in these reports (the class `e = 1`, the mixed classes and the surfaces `W_k`
   of sign +1, each beyond the ranges of the class censuses), given a list of results it trusted (B1 to B11). It is a
   reduction, not a proof, and no method is known here or in the public notes for any of the three
   (`docs/BARRIER.md`). Where a report here cites it, read it as that reduction.
3. **A count.** Reports of the rounds speak of "12 survivor lines" or "12 fibres" of the mixed census for
   `13,001 ≤ r ≤ 79,000`. The chunk logs have **11** SURVIVOR lines there (7 in `79,001 … 118,000`, 1 beyond: 19 in
   all), as `experiments/exceptional_locus/surface_w/class_census/CLASS_CENSUS.md` §6 says (found while packaging).
4. **Not reviewed.** `rank4.md` was read by no review. `descent.md`, `bridge_mod.md` and `special.md` (negative
   results) were each written by one agent and reviewed by none; `bridge_surf.md` was reviewed only for its finite tower
   (rev_pi1, part 1).

## Files

| File | What | Written by | Separate AI review | LEDGER row resting on it | Machine paths replaced |
|---|---|---|---|---|---|
| `FRONTIER.md` | The comparison of the rounds with Long's and Schwarz's notes: their headline results, our items with no counterpart found, numbers to compare, a dictionary of labels | agent FRONTIER (reading only) | none | none (cited by `docs/NOVELTY.md` SW-07) | 3 |
| `lit2.md` | The prior-art search record of the rounds (Brauer–Manin, sign +1 classes, non-square gcds, strategies on record) | agent LIT2 (reading only) | none | none (cited by `docs/NOVELTY.md` TRI-03, SW-07) | 0 |
| `rank4.md` | The four-prime case `M = M0·p1·p2·p3·p4`: exploratory | agent RANK4 | **none** | none | 1 |
| `descent.md` | Negative result: no infinite descent for the seven-square statement A+ from the sources tried | agent DESCENT | none | none | 0 |
| `bridge_mod.md` | Negative result: no forbidden torsion, isogeny or 2-adic image on 66 attached elliptic curves | agent BRIDGE_MOD | none | none | 0 |
| `bridge_surf.md` | Whether the surfaces belong to a studied family; the finite cover tower | agent BRIDGE_SURF | the tower only (rev_pi1, part 1: holds) | none (the tower is R-085-MS, release 0.8.5) | 0 |
| `special.md` | Negative result: no curve of geometric genus 0 or 1 of low plane degree on the nine- and seven-square surfaces besides the known ones | agent SPECIAL | none | none | 0 |
| `rev_core.md` | REV_CORE, the hostile review of the session's "diagnosis" that the trivial class cannot be closed by local or Brauer–Manin arguments: overstated; its graded version | agent REV_CORE (a review) | it is one | none | 1 |
| `wall_r1_REPORT.md` | The report of round 1 (23 December 2026): searches for the class `c = 1` | research session wall_r1 | as it states | none | 1 |
| `wall_r2_REPORT.md` | The report of round 2 (23–24 December 2026): the classes `e = 1`, `f = 1` on small fibres, with its correction at the head | research session wall_r2 | as it states | none | 1 |
| `proof_g.md` | PROOF_G Part 1 (session bm_r3, 24 December 2026): proof B of the sign −1 theorem through `β_d` and `Γ_d`, with the hand analyses of §4.2 and §4.4 (L_good) cited by `twists_sign/SIGN_LAW.md` §4.4; copied by the conductor byte for byte (26,276 bytes; no machine path); it cites programs that are not in the repository | agent PROOF_G | REV_PG (`reviews/review_rev_pg.md`, Part 1) | proof B of "The sign law for the twisted surfaces `W_k` (surface W)" (its hand analyses) | 0 |
| `proof_g2.md` | PROOF_G Part 2: closing L_2, L_d and L_good (§B: the four configurations of L_d; §C: the 25 corner points of L_good); copied byte for byte (17,775 bytes) | agent PROOF_G | REV_PG (Part 2); not re-derived by REVQ | the same | 0 |
| `bm_r3_REPORT.md` | A systematic numerical Brauer–Manin search on `W_k` and the class covers of W (round 3, another session): nothing found | research session bm_r3 | as it states | none | 0 |

Not copied: the final report of round 3 and the master document with its table of assumptions (working documents
addressed to the owner; their results are in the two repackaged folders, in `FRONTIER.md` and in the reports here),
drafts and prompt files, and the agents' programs and logs (bulky; the three results that entered `LEDGER.md` have their own programs); the report `lawq` (proof A of the sign law) is not copied: its statements and proofs are restated in `twists_sign/SIGN_LAW.md`. The sha256 of
each source file before the path replacement is in the integration's report (not in the repository).
