Written by an AI model, not read by a person.

# NOTES: `nine_ratios_routes` (round 14, agent `nine`, 29 November 2026 UTC)

Experiment, not counted. The census and its counts are not changed; no existing file was edited. The lead was a
summary of a conductor agent ("X9") whose files were not available: everything here is an independent
re-derivation and is labelled so. No priority is claimed.

## Files

| file | what | run (from the repository root) | time here (2 cores shared, loaded) |
|---|---|---|---|
| `NR_LEMMA.md` | Lemma NR-1 (the case split), proof, the hostile reading (findings F1–F4) | — | — |
| `NINE_RATIOS.md` | the table of nine routes, the NR-1 route step by step with tags, alternatives, relation to `LP.md`, where steps are weaker than claimed | — | — |
| `NR_lib.py` | quartics, models, local classes in `ℚ_p` and `ℚ_p(√2)`, descents (2-isogeny, `ℚ³`, `ℚ × ℚ(√2)`), brute-force trees, last step. No PARI | (library) | — |
| `NR_routes.py` → `NR_routes.txt`, `NR_sheets.json` | the four routes: cases, models, PARI column, own descents, brute force, torsion, last step | `python3 -I experiments/research-pairing/nine_ratios_routes/NR_routes.py` | about 4 min |
| `NR_sheets_md.py` → `sheet_223_167.md`, `sheet_719_161.md`, `sheet_809_409.md`, `sheet_991_263.md`, `NR_sheets_md.txt` | the Lean-ready data sheets, from the JSON | `python3 -I …/NR_sheets_md.py` | < 1 s |
| `NR_identify.py` → `NR_identify.txt` | the (991,263) curve is the summary's curve and is not isogenous to 22 curves of `LP.md` | `python3 -I …/NR_identify.py` | about 1 min |
| `NR_selftest.py` → `NR_selftest.txt` | the descents against PARI on unrelated curves; brute force against local images | `python3 -I …/NR_selftest.py` | about 2 min |
| `NR_wide.py` → `NR_wide.txt` | task 5: the 45 ratios left with `1000 < m ≤ 3000` | `python3 -I …/NR_wide.py` | about 17 min |

All scripts end with `# matches`. They need `cypari2` (PARI column, self-test, identification, wide) and `sympy`
(rational roots in the last step); none imports Sage.

## Proved (written out; read by no person)

- **NR-1** (`NR_LEMMA.md`), parts 1–5. Depends on: step 3 of `SECOND_DESCENT_CHAIN.md` with five classes
  (taken from the repository, not re-run), the factor identities, the Lean partner identities, and standard facts
  (Jacobian of a genus-1 curve with a rational Weierstrass point; `σ` commutes with the group law).

## Computed, with counts

- Routes run: 4 ratios ((991,263), (719,161), (809,409), (223,167)), each in 2 cases: 8 runs of the last step,
  rational `t` returned `{0, ∞}` in 8 of 8.
- The summary's three statements reproduced: 3 of 3 (the curve `y² = x(x − 42978642333)(x + 43697445792)`,
  `dim Sel² = 2`; a 2-isogeny bound 0 at (719,161); `dim Sel² = 1` over `ℚ × ℚ(√2)` at (809,409)).
- Two methods for each rank: PARI (`ellrank` upper bound 0 with `s = 0`: 4 of 4; `ell2cover`: 2, 1, 1, 2 quartics)
  and this folder's exact descents (4 of 4 agree).
- Brute force (Hensel-lifted search): the complete local image equals the one generated from local points at
  10 + 7 + 8 = 25 of 25 (curve, bad prime) pairs for the three complete descents; 60 of 60 excluded classes of the
  2-isogeny descent of (719,161) confirmed insoluble at the stated place; 0 skipped.
- Self-test: 2-isogeny bound never below PARI's upper bound on 24 curves; `dim Sel²` equal to PARI's on 16 curves
  with full 2-torsion and on 12 curves with algebra `ℚ × ℚ(√2)`; brute force equal to local images on 444 of 444
  (class, place) pairs of 10 small curves.
- Identification: 22 curves compared (11 names at each of the two ratios; some coincide), 22 of 22 not isogenous.
- Task 5 (`NR_wide.txt`): of the 45 ratios left (the line "left:" of `wide_open.py`), case 0 of some non-even
  quartic of the twice-square member has a summand with PARI upper bound 0 for **45 of 45**: 36 with `s = 0` on
  some curve of the class ("plain"), 9 only with `s > 0` (Cassels pairing). **This differs from the summary's
  "31 of 45"**, and it is a weaker statement: rank input only (PARI bounds, one program), no step 3 for the
  twice-square member (for 11 of the 45 its `m` exceeds 3000; whether the repository's local step covers those was not checked; the 45 ratios have 31 distinct twice-square members, 24 plain and 7 pairing), no last
  step, no torsion check. Missing input for more: the five-class local step for those members.

## What failed, and errors made on the way

- First run of the 2-isogeny descent at (719,161) gave bound 2: the script had scaled `(a, b)` by `(c, c²)`, a
  quadratic twist, instead of `(c², c⁴)`. Found because PARI gave 0; fixed. The same error had given
  `dim Sel² = 3` at (809,409).
- The first brute-force tree used one criterion for the whole quartic value and did not terminate next to roots;
  rewritten with one criterion per factor.
- The torsion bound by point counts alone gives 8 at (991,263) (a multiple, not the order); replaced by "a power of
  2, and no point of order 2 is in `2E(ℚ)`".
- The self-test first reported 0 of 12 in (C): its own count of `dim E(ℚ)[2]` was wrong; fixed, 12 of 12.
- One earlier complete run of `NR_routes.py` ended with `# DIFFERS` although every printed check was true; the
  cause was not identified. The checks were then labelled; the final run has no failed check and ends `# matches`.
- (1481,241), the partner of (861,620): no new plain-2-descent route (session exploration only, not in a script).

## Not done

- Step 3 of the chain was not re-run for any ratio; `LOCAL_STEP_SPEC.md` of round 12 was not re-read against the
  five-class requirement of F1.
- No Lean build; the existing checker `RankZeroGen` was not run on the two full-2-torsion curves; no per-class
  certificate file in its input format.
- No second implementation of the last step; no second implementation of the descents other than PARI.
- The exploration behind F2 (PARI bounds of all 24 quartics, both cases, both signs, for five twice-square
  ratios) was run in the session and is not a committed script; `NR_wide.py` contains the same loop for case 0.
- PARI's internal use of `bnfinit` in `ellrank` was not examined.
- References are named from memory; none was opened.

## Prior-art search (what was searched; no priority claim)

Two web searches (terms: magic square of squares, elliptic curve, 2-descent, `ℚ(i)`, quartic twist, degenerate
solution; and: two-cover descent, elliptic curve Chabauty, twist fixed by Selmer class), and the abstract page of
arXiv:2609.09351 (Auel, Singer, September 2026: the geometry of the surface of 3×3 magic squares of squares; the
abstract mentions no descent over `ℚ(i)`, no ratios, no census; the paper itself was not read). The second search
returned the general literature on two-cover descent (Bruin–Stoll, arXiv:0803.2052), of which this construction
is an instance. **Not searched in this round:** Zenodo, GitHub (including uwe-schwarz), MathPages, multimagie.com,
Igkerdouki, Kantharr, Samieinejad–Wolinski, Kepler71. So nothing here may be called new.

---

# Follow-up (round 14b, same day): new files, runs, counts

Nothing here changes the census. New files only; the sections above are unchanged (their "step 3 not re-run" is
superseded for the four route ratios by A below).

| file | what | run (from the repository root) | time here (machine shared by three agents) |
|---|---|---|---|
| `NR_step3.py` → `NR_step3.txt` | A: step 3 with five classes for the four twice-square members: own test, and the repository's `indep_class.py` and `gauss_descent.py` by subprocess | `python3 -I …/NR_step3.py` (`--own`: own test only) | about 9 min (own part about 3 s per ratio) |
| `NR_beyond_table.py` → `NR_beyond_table.jsonl`, `NR_beyond_table.txt` | B: PARI bounds, 31 members × 21 quartics × 2 signs × the 2-isogeny class | `python3 -I …/NR_beyond_table.py` (skips members already in the jsonl; delete it to recompute) | about 20 min |
| `NR_beyond.py` → `NR_beyond.txt` | B: one line per ratio (step 3, rank input, own descent or the repository's exact pairing, last step), tallies, reconciliation, what the unclosed have in common | `python3 -I …/NR_beyond.py` | about 4 min |

Counts.
- A: 4 ratios, 3 programs each: exactly `{τ0, τ∞}` in 12 of 12 runs; last primes 41, 29, 37, 37 in all three.
- B: 45 ratios, 31 members. Step 3 (own): 31 of 31 members. Status: 27 closed-plain-own, 9 closed-plain-PARI-only,
  5 closed-with-pairing-exact, 4 needs-pairing, 0 step-3-fails. Last step: `{0, ∞}` for 45 of 45.
- Reconciliation: no reading gives the summary's 31 and 14 (readings give 45, 36, 34, 13 ratios; 31 is the number
  of distinct members).
- Session only (not a script here; outputs not committed): `indep_class.py` on the 31 members by a shell loop
  (`python3 -I indep_class.py m,n` in `scripts/second_descent`), 31 of 31 finished, 31 of 31 with 2 tuples left,
  equal to the degenerate tuples (2 s to 354 s each).

Not done in the follow-up: `gauss_descent.py` on the 31 members; a brute-force recheck of the local images for the
45; a complete 2-descent over `ℚ × ℚ(i)` or `ℚ × ℚ(√D)` (7 members rest on PARI for the plain bound); any pairing
on a curve with one point of order 2 (3 members); a second seed study of the repository's pairing beyond its two
seeds; the own step-3 test uses the sets `D_j` as given, it does not re-derive the Lemma.

Errors made on the way: the first run of the own step-3 test on (1817,1193) left 4 tuples with primes up to 61
and bad primes below 1000; with primes up to 199 (as the repository uses) and its bad prime 1193 it leaves 2
(last change at 109). No exclusion is unsound either way: the search only ever removes tuples.
