# Referee run 14b (follow-up commit 4e9b6d8)

Written by an AI model (referee_run14b), not read by a person.

Started: Sat Nov 28 17:54:12 UTC 2026

## Progress (18:05 UTC)

- Diff pub1314/tree vs int14 (excluding .git, MANIFEST): 13 changed files, new folders nine_two_primes/, referee_z33/,
  reviews/review_z33.md, reviews/referee_run14.md. int14 working tree has untracked, ignored __pycache__/ in three
  folders (l2-exceptional, l4-few-primes, sunit_r2): not tracked (`git ls-files | grep -c pycache` = 0), .gitignore has
  `__pycache__/`; they appear in the `diff -ru` only. Not a finding for the commit.
- F1-F4 of referee_run14.md: every replacement text found verbatim in int14 (experiments/README:34, sunit_r2/NOTES:23,29,55,
  ROUND8:38,57-59,109,121,125, good_prime NOTES:44, xexc NOTES:34,69,89, NOTES_L4:43, CHANGES:11, LEDGER:160, EMIX_RANK:158,164).
- probe9b_copy.py sha256 = conductor's probe9/probe9b.py (2ff4081d…): byte copy, as NOTES says.
- Counts against committed outputs (my summing script): uniform_12 A+AB+BA+BB = 663552+1327104+1327104+663552 = 3,981,312
  = 192·12⁴; nine2_1_1_5_5 cases 120,000 = 192·5⁴, curve/zroot/wroot/open all 0; nine2fast_12 cases 3,981,312, famI 255,776;
  nine2fast_9_9_full famI 80,336, famI_distinct 10,204, open 0; direct124 total 187,392 (sum of lines = total line);
  direct90 77,824; direct40 17,408; unfiltered_15 645,888; fs2_check common roots 32+64 = 96; extremes_check k,l ≤ 3
  15,552 = 192·3⁴; crosscheck 192+576+576+1728 = 3,072; uniform_6_res 248,832 = 192·6⁴. All match the prose.
- OUTPUTS: 14 new rows (8 A, 6 B), totals 278 = 264 + 14, 133 = 125 + 8, 86 = 80 + 6: holds. Every new .txt in
  nine_two_primes/ (19) and referee_z33/ (6) is in a row.
- CI lines run by me (clean `git archive` of 4e9b6d8 in referee14b/clean, the job's `d`/`hm` helpers copied from
  ci.yml:733-735, `set -e -o pipefail`, SYMPY_GROUND_TYPES=gmpy, nice): `fs2_primes.py 66/120/180` 3.6 s, `direct90.py 40`
  6.4 s, `z33_bb.py 40 40 --plant` (d) 4.0 s, the `z33_elim.py 2 --plant` line 3.5 s, `nine2.py --negative` 0.1 s: all
  pass; sha256 of every file before/after equal (tree unchanged). Times agree with ci.yml's comments.
- Forged outputs (referee14b/forge): direct40.txt one count changed (k=40 l=40 evaluations=0 → 90): refused;
  z33_elim_2.txt `cases=192` → `1192`: refused; the same file with only `t=0s` → `t=999s`: accepted (by design, times
  stripped); fs2_primes_180.txt `2^78+1:v=2` → `v=3`: refused.
- direct40.txt = the k, l ≤ 40 lines of direct90.txt plus their total (script): holds, as OUTPUTS/NOTES say; and the
  k, l ≤ 90 lines of direct124.txt equal direct90.txt's (1093 enters only at n = 182).
- FS2 table spot check (referee14b/bin/fs2_spot.py, integers only): v_5(2^10+1) = 2, v_13(2^78+1) = 2, v_17(2^68+1) = 2,
  v_1093(2^182+1) = 2, and v_p(2^n − 1) = 0 at those n: all four are the "+1" sign, as fs2_primes_248.txt lists.
  v_5(2^250+1) = 4; 1093 is Wieferich, ord_1093(2) = 364. Independent of PARI for p < 500 (which covers every
  non-Wieferich p, as p·ord_p(2) | 2n ≤ 496): the primes ≡ 1 (4) below 500 with p² | 2^n ± 1, n ≤ 248, are exactly
  5, 13, 17 with exactly the entries of fs2_primes_248.txt. The Wieferich part (1093 only) rests on PARI's factorisations.
- Proposition A re-derived from §1.2-§3 (my own derivation): at π, B_j has monomials w^0 (X1), w^m (S1), w^{2l} (X2);
  in pattern A at π both relations contain S2, so B1, B2 are binomials sharing the exponent of the other vector of {a,b};
  gcd of the two differences = gcd(m, 2l) =: d, d | m and d | 2l − m, so d ≤ min(l − β, l + β) = h; Bézout gives
  w0^d ≡ ±1 (mod π^{2g}); Lemma S: π^{2g} divides 2Re(σ^{2d}) or 2i·Im(σ^{2d}), an integer, non-zero (σ ∤ σ̄^{2d}),
  of absolute value < q^d, so p^{2g} < q^d ≤ q^h. At σ likewise q^{2h} < p^{d'} ≤ p^g (d' = gcd(m', 2k) ≤ min(m', 2k − m') ≤ g).
  So p^{4g} < q^{2h} < p^g with g ≥ 1: impossible. Holds. FS2's proof re-derived as well (the binomial from the relation
  with S2, the trinomial 2w0^{e(a)} ≡ ±w0^{e(r)} after substitution, (±2)^{u'/d} ≡ ±1): holds. The AB step: Re/Im of σ²
  for q = 5, 13, 17, 1093 are 3, 4; 5, 12; 15, 8; 1085 = 5·7·31, 132: no p² with p ≡ 1 (4): holds.
- Mutation tests of my own on direct90.py (scratch copies, not the tree): T with `+` for `−` fails at once on
  "control (1, 1)" (k=5, l=34); P2 with `− s_b T(v_b)` fails on "control P2" (k=5, l=34, (17, 5)). The positive control
  catches both, as CHANGES says of the integrator's mutations.
- I14b's dry run (`/home/claude/conductor/i14b/dry.status`: "exit 0 165 s", DRY_OK; d90_124.log: 50 s, 193 s, 82 s,
  `# matches`; forge.sh: four forged outputs). After 5127b31 (the dry-run commit) no script, output or CI command line
  changed (`git diff --stat 5127b31 4e9b6d8`: text files and one ci.yml comment only), so the dry run stands for HEAD.
- z33's counts: z33_bb_124 SUMMARY 23,522,304 = 384·247·248 (z33 also enumerates the redundant `(0, −l)`, a superset),
  exact_zero 0; z33_elim_3 (15,552) + z33_elim_4max (33,600) = 49,152 = 192·4⁴, curves 0, solutions 0; z33_table_248:
  960 factors, 171 above 2^64, p ∈ {5, 13, 17, 1093}. All as CHANGES/LEDGER/NOTES say.
- review_z33 §5 replacement texts 1-7: all found in NINE_TWO_PRIMES.md (lines 3-8, 14, 24-27, 39, 57-58, 201-202, §7),
  NOTES.md:35, fs2_primes.py:7-8, direct90.py (control): landed.

## Headline statements of the delta (Lens 1)

| # | Where | Statement | Tier | My check | Verdict |
|---|---|---|---|---|---|
| 1 | LEDGER:106, CHANGES:5, NINE_TWO_PRIMES §0:14-15, NOTES:8-10, experiments/README:35 | Theorem 124: coprime entries, `e = p^k q^l`, `1 ≤ k, l ≤ 124` impossible (nine squares) | C (AI-read written proof + exact scripts) | §1-§4 re-read; Prop A, FS2, Lemma S, AB step re-derived; table spot-checked; direct40/90/124 consistency; mutations | holds |
| 2 | LEDGER:106, CHANGES:5, README:66, §0:18-22 | Corollary with Lemma R1: ≤ 2 primes ≡ 1 (4), each exponent ≤ 124 (2, 3-mod-4 primes free); README: ≥ 3 primes, or two with one exponent > 124 | C (+A for R1) | scaling: primitive root divides e, exponents do not grow; 0 or 1 prime by R1 | holds |
| 3 | §0:30-38, LEDGER:106 | Propositions A, FS2 for all k, l; mixed-pattern corollary (k ≤ 124, any l) | C | re-derived | holds |
| 4 | §0:39-42, §3:174-182 | Proposition FS in pattern B; equality with extreme coefficients checked k, l ≤ 3 (not proved) | C / D | extremes_check_3: lo_equals_hi = cases, lo_equals_ResB = ResB_nonzero | holds |
| 5 | §0:44-51 | nine2 (120,000 cases, k, l ≤ 5), nine2fast (3,981,312, famI 255,776; --full 80,336 / 10,204), crosscheck 3,072 | D | sums of committed outputs | holds |
| 6 | §3:184-186, CHANGES:5, LEDGER:106 | table n ≤ 248: 5 (n = 10..240, v ≤ 3), 17 (68, 136, 204), 13 (78, 156, 234), 1093 (182) | C (PARI isprime) | fs2_spot.py: exact for p < 500; 1093 Wieferich; all four first entries are `+1` | holds |
| 7 | §4:202-208, CHANGES:5 | 187,392 evaluations (77,824 to 90; 645,888 unfiltered to 15; z33 23,522,304) none zero | C/D | file sums; my CI runs | holds |
| 8 | ci.yml:713-714, :879-893, CHANGES:5 | 15 CI runs, 166 s dry run, slow lines in no job | — | 15 counted; my runs; I14b's dry.status 165 s | holds (N2) |
| 9 | REFERENCES:174-176, LEDGER:106, §7 | prior art: Auel-Singer geometry only; Weisenberg extracts only; kmath417 not a proof of the two-prime case | E | consistent across rows except the word "covers" (N1) | holds |
| 10 | LEDGER:105 | p²q row now says seven squares; nine squares excluded by Theorem 124 | C | k = 2, l = 1 ≤ 124 | holds |
| 11 | CHANGES:14 | CI fix of f7624e9 pointed to 0.7.0 (published in b7a3788) | — | CHANGES:44 has the bullet; publish_r1314.sh names b7a3788 as main's base | holds |

## Findings

- **F1 [fix] README.md:66: a tier-C result is a row of the Lean table.** README:11 says "Every theorem here is checked by
  the Lean kernel", and the table under "### Other results" pairs each result with a Lean theorem; the new row's
  theorem cell is "not in Lean". The row itself states its tier, so nothing is false, but the front page puts it among
  the kernel-checked results. Replacement: delete README.md:66 and insert, after the paragraph that follows the table
  ("In the three reformulations … group law. …", before "### Checks against published examples"), the paragraph:
  "Not in Lean (tier C: a written proof with exact scripts, read only by AI agents; since run 14, not released): in a
  3×3 magic square of nine distinct squares the root `e` of the centre has at least three distinct prime factors
  `≡ 1 (mod 4)`, or exactly two with one of them to an exponent above 124 (Theorem 124 with Lemma R1,
  `experiments/research-pairing/nine_two_primes/`; reviewed by a separate AI agent, z33; above 124 open, and so is the
  seven-square case; `LEDGER.md`, tier C)."
  (Then CHANGES.md:5 "`README.md` (one row among the other results, …)" → "`README.md` (a paragraph after the other
  results, a necessary condition with its tier and bound)".)
- **F2 [fix] "The first open case is `e = p²q`" is now false as read for nine squares, outside the LEDGER.** LEDGER:105
  was qualified; the same qualifier is missing in:
  - `experiments/research-pairing/sunit_r2/SUNIT_R2.md:10`: "The first open case is `e = p²q`, where exactly one support
    survives." → "The first open case is `e = p²q`, where exactly one support survives (for seven-square configurations;
    for magic squares of nine distinct squares `e = p^k q^l` with `k, l ≤ 124` is excluded by Theorem 124 of run 14,
    `../nine_two_primes/`, tier C)."
  - `SUNIT_R2.md:264`: "the first open centre root shape is `p²q`." → "the first open centre root shape is `p²q` (seven
    squares; for nine squares see Theorem 124, `../nine_two_primes/`)."
  - `CHANGES.md:8`: "The first open case `e = p²q` is reduced" → "The first open case for seven-square configurations,
    `e = p²q` (for nine squares excluded by Theorem 124 above), is reduced".
  - `experiments/README.md:34`: "`e = p²q` reduced and open (tier C;" → "`e = p²q` reduced and open for seven-square
    configurations (for nine squares excluded by Theorem 124, `nine_two_primes/`) (tier C;".
  - `ROUND8_NOTES_2026-11-27.md:59-60`: after "Necessary conditions only; nothing open is decided." add "(Since run 14,
    for nine squares also Theorem 124: the centre root is not `p^k q^l` with `k, l ≤ 124`; `nine_two_primes/`, tier C,
    a written proof read only by AI agents.)"
- **F3 [fix, only if this report is committed] CHANGES.md:4 and :18 will be stale.** CHANGES:4 "reviewed before
  publication up to `e4f04be`, so without N9's part, by a separate hostile AI agent, `reviews/referee_run14.md`, whose
  fixes were applied by I14c" → "reviewed before publication by separate hostile AI agents, up to `e4f04be` by
  `reviews/referee_run14.md` (fixes applied by I14c) and N9's part at `4e9b6d8` by `reviews/referee_run14b.md`";
  CHANGES:18 delete "a pre-publication review of N9's part (`reviews/referee_run14.md` read the run up to `e4f04be`); ";
  add a reviews/README.md row for referee_run14b.md.
- **N1 [nit] kmath417 "covers" without "in outline".** REFERENCES:169 (z27) says "Covers `pq` and `p^k`, `k ≤ 4`, for
  nine squares, in outline", REFERENCES:176 (z33) "Covers at most". LEDGER.md:106 "and its Proposition 1 covers `e = pq`
  (and `p^k`, `k ≤ 4`)" → "and its Proposition 1 covers at most `e = pq` (and `p^k`, `k ≤ 4`), in outline";
  CHANGES.md:5 "and its Proposition 1 covers `e = pq`)" → "and its Proposition 1 covers at most `e = pq`, in outline)".
- **N2 [nit] CHANGES.md:5** "15 runs, each under a minute here" → "15 runs, each about a minute or less here"
  (crosscheck_probe9b.py: 60 s in ci.yml, 63 s in NOTES.md).
- **N3 [nit] LEDGER.md:106** "`direct90.py 124` (168 s;" → "`direct90.py 124` (193 s with the control;" (168 s is z33's
  run before the positive control; OUTPUTS.md:380 and ci.yml:881 say 193 s).
- **N4 [nit] nine_two_primes/NOTES.md:42-43** "each is by itself a proof for its range" → "each, with the written
  reduction of `NINE_TWO_PRIMES.md` §1–§2 (read only by AI agents), is by itself a proof for its range".
- **N5 [nit] NINE_TWO_PRIMES.md:211-212** "for `k, l ≤ 12` pattern BB is already closed by `p = q = 5`" → "for `k, l ≤ 12`
  pattern BB is already closed: FS2 admits only `p = q = 5`, and `p ≠ q`".
- Not a finding: the int14 working tree has ignored, untracked `__pycache__/` in l2-exceptional, l4-few-primes,
  sunit_r2 (from runs without `-B`); they show up in `diff -ru` against pub1314/tree but are not in the commit.

## Own recomputation of the BB step (18:10 UTC)

`referee14b/bin/bb_int.py` (mine, from the prose of §1.2, §1.5, §4 only; integers only): x_v = Im(G_v²) with
G_v = π^{k+α}π̄^{k−α}σ^{l+β}σ̄^{l−β}; a square needs s_c x_c − x_a − s_b x_b = 0 = s_d x_d − x_a + s_b x_b. Pattern BB
with g = h = 1, both role orders, all signs, all 12 ordered pairs from {5, 13, 17, 1093}, no FS2 filter, k, l ≤ 124:
**23,427,456 case×pair (= 384·247²), none satisfies both relations** (32 s; `bb_int_124.txt`). A third implementation
after direct90.py and z33_bb.py (z33's 23,522,304 = 384·247·248 also counts the redundant `(0, −l)`). Controls: e² ± x_v
are squares (k + l ≤ 6), x(−v) = −x(v); weak, the relation test itself has no planted positive case.

## Final (18:06 UTC)

Written by an AI model (referee_run14b), not read by a person.

**Verdict: ready after fixes.** No blocker. Nothing wrong found in the mathematics, the counts, the outputs or CI.
- Mathematics: Proposition A, FS2, Lemma S and the AB step re-derived (hold); FS2 table: 5² | 2^10+1, 13² | 2^78+1,
  17² | 2^68+1, 1093² | 2^182+1 (all "+1", v = 2), exact; for p < 500 the table recomputed without PARI, equal; my own
  integer BB check to k, l ≤ 124 (23,427,456 case×pair, no FS2 filter): none.
- Claims: every count checked against the committed outputs (187,392; 77,824; 17,408; 645,888; 3,981,312; 255,776;
  80,336/10,204; 120,000; 3,072; 15,552; 248,832; 96; 23,522,304; 49,152; 171): match. F1-F4 and N1-N10 of
  referee_run14 and z33's seven replacement texts landed.
- Reproducibility: 14 OUTPUTS rows cover all 25 new outputs; 15 CI lines all compare; five run by me in a clean archive
  (pass, tree unchanged); three forged outputs refused, a time-only change accepted by design; two mutations of
  direct90.py caught by the positive control.
- Fixes: F1 README:66 (tier-C row inside the Lean table), F2 "first open case p²q" unqualified for nine squares
  (SUNIT_R2:10, :264, CHANGES:8, experiments/README:34, ROUND8:59-60), F3 CHANGES:4/:18 once this report is committed;
  nits N1-N5.
- Not checked: the Wieferich part of the table beyond PARI; Weisenberg and kmath417 (not read by me); the full research
  job on GitHub's runner.
