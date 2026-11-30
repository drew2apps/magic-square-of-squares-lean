> Integrator's note (I16c, run 16): REF16's report (the pre-publication review of run 16's non-Lean part at `bb2ffa8`), unchanged. Its 25 fixes were applied by I16c (see `CHANGES.md`, *Sixteenth run*, *REF16's fixes*; the integrator's notes of fix 10 on X7's and X9's reports are signed I16c, not I16a). Paths under `/home/claude/conductor/` are the reviewer's working copies (not committed). Written by an AI model, not read by a person.

Written by an AI model (REF16), not read by a person.

# REF16 report: pre-publication referee of run 16 (non-Lean part)

Sun Nov 29 17:38:23 UTC 2026
Worktree: /home/claude/conductor/ref16 (detached at bb2ffa8). Status: started.

## Log
- 17:38 read briefs, skill (six lenses), I16a report. Worktree /home/claude/conductor/ref16 at bb2ffa8.
- 17:40 started a dry run of the whole `research16` run block (pip lines dropped; local env: Python 3.13.18, sympy 1.14.0,
  cypari2 2.4.0a1 with PARI 2.17.4, no passagemath) in the worktree, nice 10, log /home/claude/conductor/ref16_work/job16.log.
- 17:41 residual files recounted with own parser: round 12 list 86 supports open (47 of family 2a, 39 of 2b; 236 open
  patterns; open with k+l<=6 only (1,5),(5,1), both side); round 13 list 86 (216 patterns); round 13b list 54 (29 2a =
  20 side + 9 interior, 25 2b; 132 patterns); X7 list 66 open (27 2a, 39 2b); z49 combined 34 (112 patterns).
  Matches z49_bookkeeping.txt (86 -> 66 -> 34; 32 of the 86 absent from 13b's list). 86 - 32 = 54 and 84 - 30 = 54 are
  both consistent (z41's two F2 supports are among round 13b's 32).
- 17:42 FINDING (stale after bb2ffa8): three places still say the committed outputs of update_residual.py predate
  z41's R14 fix: OUTPUTS.md line 427, reviews/review_z41.md integrator's note; CI comment and CHANGES CI item say
  "55 min" while CHANGES *Not applied* and the script docstring say "about 75 min".
- 17:43 per-(k+l) and per-family recounts of the 86 / 54 / 66 / 34 lists agree with LEDGER rows 193, 201, README,
  ROUND12_NOTES ("2, 6, 10, 20, 21, 16, 11"; k+l=7: four side + two 2b), SEV-14/16/19, z49_bookkeeping.txt.
- 17:44 untrusted-content scan of the 253 new/changed scripts: no network, no subprocess/os.system; absolute paths only
  in reviewers' shell drivers (`referee_z47/run_ci.sh`, `run_stage2_*.sh`, `referee_z45/ci_times.sh`, all
  /home/claude/conductor/...; not in CI); no binaries except the gzip TSV atlas (text inside, checked). z46's
  classes991.py, curves.py, rank0.py, step8.py write classes991.jsonl / curves_out.json / rank0_out.json /
  step8_out.json into their own folder (committed files) when CI runs them (line 1042): rewrites in place, caught
  only by the final git diff.
- 17:44 dangling references (own checker over all changed .md): in-tree misses are ELIM.md §2 heading
  `elim_checkpoint.json` (file is elim_checkpoint.txt), referee_z43/LEAN_TARGETS_LOCAL_STEP.md `degen_check.txt`
  (not committed; degen_check.py is). The rest are other repositories' files or reviewers' working paths.
- 17:48 own checks: LL-2/LL-5 applied by my own code to `data/survivors_3e7.txt` (365 coprime: 70 pass at 2, 3 pass
  both = `pass25_3e7.txt`), `survivors_1e7.txt` (47; 1 passes both, (4,3)), `survivors_1e8_rule.txt` (45, all pass
  both, as the rule in the wheel implies). PARI `ellrank` on X9's (991,263) curve `[0,b-a,0,-ab,0]`: [0,0,0], torsion
  [2,2]; on (719,161)'s curve `[0,-179676,0,408405464644,0]`: [0,0,0], torsion [2]. Hypothesis-H line: the 9 members
  of hyp_h_2e7_full.txt fit r = 20(24w+5), s = 21(16w+3) (w = 228766 checked by hand).
- 17:48 FINDINGS (claims editor): NOVELTY ids CEN-30, CEN-31, LOC-20 used twice (I16a's new rows collide with N1's);
  LEDGER tier-C/D headings (l. 68, 131) and CHANGES l. 3 still say "run 13, run 14 or run 15" / "runs 13, 14 and 15";
  run-16 LEDGER rows name reviews z41-z49 without "AI" (rows 116-129, 193-200; the run-15 rows say "AI agent");
  "a theorem (z48)" for a tier-C argument (CHANGES, NOVELTY LOC-24); NOVELTY tiers D for 7C-T/7C-A (SEV-11, SEV-12)
  and LL-2/LL-5 (LOC-10) vs LEDGER's C; "tier C/D" for the nine-ratio routes (README, LEDGER 198, NOVELTY CEN-30, X9
  README) vs the brief's "tier D" and NOVELTY CEN-31's D. research16 does not pin numpy (other jobs pin 2.5.5).
- 17:49 FINDINGS (stale sentences): the authors' notes of rounds 12-13b still say "Tier D: not reviewed" / "No
  reviewer" while LEDGER cites z41-z48 verdicts (seven_cyclotomic/NOTES.md l. 5, 51, 60; seven_goal_*/NOTES.md;
  CONES.md l. 234; BAKER.md l. 293; MODULAR.md l. 256; ELIM.md l. 7-9, 164-165 "under review"; LG.md l. 4, 217;
  weak_form_tau/NOTES.md l. 3, 19; local_law_2_5/NOTES.md l. 4; ROUND12_NOTES l. 83); ELIM.md/CONES.md use the
  pre-z37 names FC, (C2). ROUND12_NOTES says "**New, 7C-A**" and "**New, 7C-P**" although 7C-A over Q is classical
  (z44). LG.md §8 lacks the Kepler71 MIXED_GENUS2 overlap that NOVELTY LOC-22 records. NOTES_L9 l. 65 and CHANGES
  say "is a theorem" (tier C argument of z48).
- 17:52 CI dry run of the whole `research16` block in my worktree: **EXIT 0, 795 s**, `git diff --exit-code` and
  `git status --porcelain` clean. Slowest lines match the comments (elim_control 108 s vs 104; landscape 71 vs 73;
  run_pinch_0_5 68 vs 67; pinch_control 52 vs 51; planted 52 vs 53; l6 NW loop 52 vs 53; z42_run_odd 39 vs 39;
  infinity 39 vs 35). Line-by-line reading: no vacuous check found; `hm` scripts compare with their committed file
  (spec scripts) or with internal expectations (z48's); `dq`'s sed strips only "(3 s)"-style times in the 36 files it
  touches (checked by grep); the awk of the z49 controls reads columns R ($12), s ($15), dim ($NF) of the committed
  format and needs n == 7; z42's `neg` control fails for the right reason (25 mismatches, "# DIFFERS", exit 1), though
  `neg` would also pass on a crash.
- 17:53 `python3 -I scripts/verify_manifest.py` at bb2ffa8: **MANIFEST FAILED** (3 hashes differ: CHANGES.md,
  seven_cyclotomic/closed_round12.txt, update_residual.py: the conductor's commit bb2ffa8 came after c85f173's
  manifest). To be regenerated last, as the brief says.
- 17:53 started my own rerun of `update_residual.py` on a scratch copy (/home/claude/conductor/ref16_work/ur; the
  three folders it reads), nice 10, to check bb2ffa8's "byte-identical (86)" claim (about 75 min; the one residual
  output no CI job regenerates).
- 17:56 FINDING (prior art wording, Kantharr): README l. 66 says Kantharr's proof has "a weaker hypothesis and
  conclusion than R1"; LEDGER rows 45-46, REFERENCES and NOVELTY C3/NSQ-01 say "R1's hypothesis ... and conclusion
  ... are stronger". Backwards for the hypothesis (R1's hypothesis is the more general, i.e. weaker, one), and all omit
  z44's point that Kantharr's `ThreePair.lean` also covers the two "211" three-pair shapes, which R1 lacks
  (experiments/referee_z44/PRIOR_ART_TABLE.md l. 53).
- 17:57 FINDINGS: (a) LEDGER row 193 / NOVELTY SEV-16 "conditional on (HC2) for 17 supports": 17 is round 13b's count
  (z47 l. 138); by the method labels, 21 of round 12's 45 closures also use the sweep (`closed_round12.txt`, any
  pattern with C2), so the 54 rests on (HC2) for 38 supports. (b) After bb2ffa8 the F1 patterns are eliminated by the
  fixed `update_residual.py` too (bb2ffa8's diff of closed_round12.txt: the (1,1,-1) lines replace duplicated (1,1,1)
  lines), so "never eliminated by update_residual.py" (LEDGER 193), "rest on z41's elimination, not on
  update_residual.py" (NOVELTY C5, SEV-13) and "supplied by review z41" (ROUND12_NOTES l. 31, seven_cyclotomic/NOTES
  l. 38) are now history and need "as delivered". (c) CHANGES l. 4 says "conductor agents X8 and X9" (X7 missing) and
  "reviews z41–z48" (z49 missing), with no "AI" for the reviews. (d) OUTPUTS.md's run-16 list of outputs that no job
  regenerates omits last_pair_ranks/*.txt (15 files), weak_form_tau/lg_*.txt (9), seven_goal_baker (3),
  seven_goal_cones (3: cone_classify 11 s, cone_landscape_12, cone_experiment), seven_goal_modular (frey_levels,
  unit_relation), seven_goal_eliminations/residual_k6_l6_round13b.txt, closed_round13b.txt, elim_checkpoint.txt,
  x9 c440/cand_curves/left45/variants_991, l9 atlas_m1000.tsv.gz, l6 pass25_3e7.txt. In particular round 13b's list,
  which the 54 and 34 rest on, is read by CI but regenerated by no job (run_elim.py with the delivered checkpoint takes
  1-1.5 min by its NOTES; it writes next to itself, so it needs a copy). (e) X7_REPORT.md and X9_REPORT.md have no
  integrator's note; X7_REPORT's Final says "nothing reviewed" and "all exponents" without z49's round-10 caveat.
- 18:00 recounts, own parser: 13b's list is a subset of round 12's (supports and patterns); the two F2 supports
  ((3,-5),(3,5),(2,-4); (5,-3),(5,3),(4,-2)) are absent from 13b's list; per k+l the 32 closures are 4, 8, 9, 6, 5
  (k+l = 8..12) and the 54 are 2, 6, 6, 12, 12, 10, 6, as ROUND13B_NOTES says; 86 - 20 side = 66 (X7); the
  intersection of 13b's and X7's open patterns is 34 supports, 112 patterns = z49's combined list. LL-5's 250 of
  3,750 classes of P^1(Z/5^5) = 2·5^3 (t^2 = -1 mod 25 lifted) checks by hand. Theorem U counts 5356 / 1162 / 1695 =
  recount_30000.txt (rerun by CI).
- 18:03 FINDINGS: GOOD_PRIME.md l. 161 says the Kepler71 principle "is proved" there (a third party's unrefereed note:
  tier E at most). CI l. 1059: z48_local.py's "self-check ok" tests only tau+ = tau- on 150 random ratios (a
  constant function passes); the z48 "hm" lines compare with internal expectations, not with
  experiments/referee_z48/outputs/ (to be rerun after update_residual: queued script after_ur.sh).
  Untrusted bundle: no symlinks, no mode changes (all 100644), no hidden files; three data files of 2.5-2.9 MB.
  NOVELTY §6 claims rechecked: 40 commit hashes all resolve and are ancestors of 705a0a9; of 75 Lean-like names, the
  15 not found as declarations are maths symbols, Python names or other repositories' (Kantharr) names.
- 19:11 my rerun of `update_residual.py` (fixed code, scratch copy, nice 10, shared cores): exit 0 after 4,496 s;
  `residual_k6_l6_round12.txt` and `closed_round12.txt` byte-identical to bb2ffa8's, stdout identical to the committed
  `update_residual.txt`. So bb2ffa8's claim holds (86 in this script; F1's true patterns all closed); the "about 75
  minutes" holds too. Starting the queued checks (after_ur.sh).
- 19:16 queued checks (after_ur.sh, one process at a time): run_elim.py with the delivered checkpoint on a copy: 81 s,
  stdout byte-identical to run_elim.txt, residual_k6_l6_round13b.txt, closed_round13b.txt, elim_checkpoint.txt
  identical; z43's degen_check.py: 8 lines, all True (<1 s), reproducible; z48's nine "hm" scripts: stdout equal to
  outputs/ up to times, except z48_lp_ranks.txt (committed file lacks the final "# matches" line) and z48_l9 (CI runs
  1000, the committed output is the full run); **own Hypothesis-H recount** (own code from the prose: the seven values
  24w+5, 16w+3, r-s, r+s, a, |b|, k; sieve to 30000, gmpy2 BPSW): 158 sieve survivors and the same 9 members for
  w <= 2·10^7. Proposed new CI lines (run_elim bookkeeping, degen_check, the neg variant) dry-run in the worktree:
  pass, tree clean. One web search for Chabauty on these genus-5/6 curves: nothing beyond Auel–Singer (already cited).

## Final

Written by an AI model (REF16), not read by a person. 19:17 UTC. Nothing in pub16 or int16 edited; nothing pushed,
posted or sent; no census count touched. My working copy: /home/claude/conductor/ref16 (git worktree, detached at
bb2ffa8; tree clean); scratch: /home/claude/conductor/ref16_work/.

**Verdict: ready after fixes.** No mathematical error and no wrong count found. Census 425 / 416 / 9 everywhere. The
residual story 131 → 86 → 84 (z41) → 54 (13b, z47) → 34 (X7, z49) is consistent in README, LEDGER, CHANGES, NOVELTY,
the folders and the lists (recounted with my own parser: per family, per k + l, per sign pattern; 34 supports and
112 patterns recomputed as the intersection of 13b's and X7's lists). The research16 job passes here (795 s, tree
clean); my own 75-minute rerun of update_residual.py reproduces bb2ffa8's outputs byte for byte; my own
Hypothesis-H recount gives the same nine members. Prior-art credits (Wang/Wang–Zhang for Theorem B; Lucas for 7C-A over
Q; Igkerdouki's p²q; Kantharr; uwe-schwarz eq. (23); Kepler71) are present in NOVELTY, LEDGER, README, REFERENCES and
the folders, with the gaps listed below. The blocking items are 1 (manifest) and 2–12 (stale or wrong sentences);
13–17 are CI hygiene; 18–25 are small.

## Fixes (numbered; exact replacement text; the conductor applies them)

Paths are relative to the repository root. "→" separates the current text (exact) from the replacement.

**A. Must fix before publishing**

1. MANIFEST. `python3 -I scripts/verify_manifest.py` fails at bb2ffa8 (hash differs: `CHANGES.md`,
   `experiments/research-pairing/seven_cyclotomic/closed_round12.txt`, `.../update_residual.py`; bb2ffa8 came after
   c85f173's manifest). Regenerate with `--write` on the final tree, after every fix below and the Lean merge; then
   rerun the verifier.

2. Stale after bb2ffa8 (the rerun of `update_residual.py` after z41's R14):
   a. `OUTPUTS.md` l. 427: "(55 minutes; written before review z41's fix R14 of the code)" → "(about 75 minutes;
      rerun by the conductor after review z41's fix R14: `residual_k6_l6_round12.txt` byte-identical, 86 supports;
      `closed_round12.txt` with the true sign patterns)".
   b. `reviews/review_z41.md` l. 1 (integrator's note): "R14 was applied to the code, whose committed outputs predate
      the fix (see `update_residual.py`)." → "R14 was applied to the code, and the conductor reran
      `update_residual.py` after the fix: `residual_k6_l6_round12.txt` is byte-identical (86) and `closed_round12.txt`
      has the true sign patterns (see `update_residual.py`)."
   c. `ci_new.yml` l. 1006: "update_residual.py (55 min)" → "update_residual.py (about 75 min)"; `CHANGES.md` l. 13:
      "In no job: `update_residual.py` (55 min)" → "In no job: `update_residual.py` (about 75 min)".
   d. `LEDGER.md` row "Seven squares, two primes, `k, l ≤ 6`: the residual after rounds 12, 13 and 13b": "(F1: 10 sign
      patterns in 8 supports never eliminated by `update_residual.py`, closed by z41's own elimination;" → "(F1: 10
      sign patterns in 8 supports never eliminated by `update_residual.py` as delivered, closed by z41's own
      elimination and, after z41's fix R14, by the conductor's rerun of the script;".
   e. `NOVELTY.md` §5, intro: "and C5's `closed_round12.txt` and `residual_k6_l6_round12.txt` (rounds 13/13b read the
      86-line file; the correction is stated in `SEVEN_CYCLO.md` and `update_residual.py`)" → "and C5's
      `residual_k6_l6_round12.txt` (rounds 13/13b read the 86-line file; the correction is stated in `SEVEN_CYCLO.md`
      and `update_residual.py`); `closed_round12.txt` was regenerated by the conductor's rerun after z41's fix R14 (the
      true sign patterns, all closed)". C5: "not on `update_residual.py` as delivered" → "not on
      `update_residual.py` as delivered (since the conductor's rerun after the fix R14, also on the corrected
      script)". SEV-13: "(5,3) only by round 12's run)" → "(5,3) only by round 12's run; the corrected script, rerun
      by the conductor in run 16, eliminates the true patterns too)".
   f. `experiments/research-pairing/ROUND12_NOTES_2026-11-28.md` l. 31: "the 2a pinch cases with third sign −1 were
      supplied by review z41, which also closed" → "the 2a pinch cases with third sign −1 were supplied by review z41
      (and, after its fix R14, by the conductor's rerun of `update_residual.py`, run 16), which also closed";
      `experiments/research-pairing/seven_cyclotomic/NOTES.md` l. 38: "third sign −1 were supplied by review z41);" →
      "third sign −1 were supplied by review z41 and, after its fix R14, by the conductor's rerun of
      `update_residual.py`, run 16);".

3. The (HC2) dependence of the 54 is understated. `LEDGER.md` row 193: "conditional on (HC2) for 17 supports (sweeps
   not rerun by any reviewer above `10⁶`)" → "conditional on (HC2) for 38 supports (21 of round 12's 45 closures and
   17 of round 13b's 32 use it in at least one sign pattern, by the method labels of `closed_round12.txt` and
   `closed_round13b.txt`; sweeps not rerun by any reviewer above `10⁶`)". `NOVELTY.md` SEV-16: "conditional on (HC2)
   for 17 supports and the round-10 list" → "conditional on (HC2) for 17 of its 32 closures (and 21 of round 12's 45)
   and the round-10 list".

4. Kantharr comparison is worded backwards (R1's hypothesis is the more general one) and omits what Kantharr has and
   R1 lacks (z44, `experiments/referee_z44/PRIOR_ART_TABLE.md` l. 53).
   a. `README.md` l. 66: "with a weaker hypothesis and conclusion than R1 (`NOVELTY.md`, C3)" → "for prime-power
      centres (R1 assumes only that at most one prime `≡ 1 (mod 4)` divides `c`, with no primitivity or
      distinctness, and concludes two distinct such primes; Kantharr's `ThreePair.lean` also covers the two "211"
      three-pair shapes, which R1 does not; `NOVELTY.md`, C3)".
   b. `LEDGER.md` rows `FewSplitPrimes` and `NineTwoPrimes` (both): "R1's hypothesis (at most one prime `≡ 1 (mod
      4)`) and conclusion (two distinct such primes, no primitivity) are stronger (NOVELTY.md, C3)" → "R1 is more
      general in its hypothesis (at most one prime `≡ 1 (mod 4)`, no primitivity or distinctness) and stronger in its
      conclusion (two distinct such primes, also for non-primitive squares); Kantharr's `ThreePair.lean` also covers
      the two "211" three-pair shapes, which R1 does not (NOVELTY.md, C3; review z44)".
   c. `REFERENCES.md` (Kantharr row): "R1's hypothesis and conclusion are stronger (NOVELTY.md C3)" → "R1 is more
      general in its hypothesis and stronger in its conclusion; Kantharr also covers the two "211" three-pair shapes
      (NOVELTY.md C3)".
   d. `NOVELTY.md` NSQ-01: "R1 is stronger in hypothesis and in conclusion" → "R1 is more general in hypothesis and
      stronger in conclusion; Kantharr's `ThreePair.lean` also covers the two "211" three-pair shapes, which R1 does
      not"; C3 (l. 379–380, wrapped): "R1's hypothesis (at most one prime `≡ 1 (mod 4)`) and conclusion (two distinct such primes, no
      primitivity) are stronger" → "R1 is more general in its hypothesis (at most one prime `≡ 1 (mod 4)`) and
      stronger in its conclusion (two distinct such primes, no primitivity); Kantharr also covers the "211" shapes".

5. NOVELTY ids used twice (I16a's rows collide with N1's): `| CEN-30 | Run 16, X9:` → `| CEN-33 | Run 16, X9:`;
   `| CEN-31 | Run 16: each of the nine` → `| CEN-34 | Run 16: each of the nine`, and in that row every "CEN-30" →
   "CEN-33" (five); DES-34 "narrowed (CEN-30)" → "narrowed (CEN-33)"; LEAN-16-2 "CEN-30" → "CEN-33";
   `| LOC-20 | Round 13, LG-C:` → `| LOC-25 | Round 13, LG-C:`; §4: "(CEN-30, CEN-31, SEV-16 to SEV-19, LOC-20 to
   LOC-24, DES-31 to DES-34, section 2.9)" → "(CEN-33, CEN-34, SEV-16 to SEV-19, LOC-21 to LOC-25, DES-31 to DES-34,
   section 2.9)". (N1's own CEN-30, CEN-31 (searches; L2′) and LOC-20 (the dead end) keep their ids.)

6. Run 16 not added to three "after 0.7.0" sentences. `LEDGER.md` l. 68 and l. 131: "those marked run 13, run 14 or
   run 15 are after it)" → "those marked run 13, run 14, run 15 or run 16 are after it)"; `CHANGES.md` l. 3:
   "nothing of runs 13, 14 and 15 is counted" → "nothing of runs 13 to 16 is counted".

7. `CHANGES.md` l. 4: "conductor agents X8 and X9, the novelty register of agent N1, reviews z41–z48;" → "conductor
   agents X7, X8 and X9, the novelty register of agent N1, reviews z41–z49 (separate hostile AI agents);".

8. AI label for the reviews in the run-16 LEDGER rows (rows 116–129, 193–200 say "review z41" … "z49" without "AI";
   the run-15 rows say "AI agent"). Insert after the paragraph that ends "the first column says what a reader would
   have to trust." (`LEDGER.md` l. 3): "Every review named in this file by an id (z1–z49, y…, x…, w…, v…, t…, s…,
   `referee_*`, `panel_*`) is by a separate AI agent (`reviews/README.md`), never a reading by a person."

9. Tier words.
   a. "is a theorem" for a tier-C argument: `CHANGES.md` l. 7: "\"every failing prime is `≡ 1 (4)` or `≡ 7 (8)`\"
      is a theorem (z48)." → "\"every failing prime is `≡ 1 (4)` or `≡ 7 (8)`\" has a written proof (review z48, an
      AI agent; tier C, from LG-2, LG-3)."; `experiments/l9-failure-atlas/NOTES_L9.md` l. 65–66: "is a theorem
      (review z48)" → "has a written proof (review z48, an AI agent; tier C)"; `NOVELTY.md` LOC-24: "(a theorem:
      review z48)" → "(a written proof by review z48, tier C)".
   b. The nine-ratio routes are a tier-D row (`LEDGER.md` row 198 sits under "Tier D"), and the brief and NOVELTY
      CEN-31 say D: `README.md` l. 126 "tier C/D, review z46" → "tier D, review z46"; `LEDGER.md` row 198 "tier C/D,
      as the chain's closures" → "tier D (computed; the chain's written steps are tier C)"; `NOVELTY.md` CEN-30 (to
      be CEN-33) "| C/D (the chain's tier;" → "| D (computed; the chain's written steps tier C;"; `CHANGES.md` l. 8
      "(tier C/D; counts unchanged)" → "(tier D; counts unchanged)";
      `experiments/research-pairing/x9_plain_descent_routes/README.md` "**Tier.** C/D, the tier of the chain's
      closures" → "**Tier.** D (computed), with the chain's tier-C steps, as the chain's closures".
   c. NOVELTY tiers below LEDGER's: SEV-11, SEV-12 "| D (review z41: holds) |" → "| C (written proof; review z41:
      holds) |"; LOC-10 "| D, the tier at intake (review z42:" → "| C (written proofs) + D (enumerations) (review
      z42:".
   d. `experiments/research-pairing/ROUND12_NOTES_2026-11-28.md` l. 18 and 23: "**New, 7C-A (cyclotomic first step;
      written proof).**" → "**7C-A (cyclotomic first step; written proof; over `ℚ` classical Lucas-sequence theory,
      review z44).**"; "**New, 7C-P (pinched supports; method proved, each case an exact computation).**" → "**7C-P
      (pinched supports; a written reduction, each case an exact computation; nine-square counterparts by
      Samieinejad–Wolinski and uwe-schwarz, review z44).**"
   e. `CHANGES.md` l. 7 and `reviews/README.md` row z48: "every exclusion of the sieve proved by exact finite
      decisions" / "every sieve exclusion proved by exact finite decisions" → "every exclusion of the sieve decided by
      exact finite computations" / "every sieve exclusion decided by exact finite computations".

10. Authors' notes still say "not reviewed" while the LEDGER cites the reviews. Put one line under the first line of
    each file named (the files stay records):
    - `seven_cyclotomic/NOTES.md`, `ROUND12_NOTES_2026-11-28.md`: "> Integrator's note (run 16): reviewed by
      separate hostile AI agents: z41 (`reviews/review_z41.md`: 7C-T, 7C-A, 7C-B, the reduction of 7C-P and 7C-Q2
      hold, tier C; the residual is 84, not 86), z42 (`local_law_2_5/`), z43 (`nine_ratios_specs/`), prior art z44;
      sentences below that say "not reviewed" or "no reviewer" describe the delivery. Written by an AI model, not
      read by a person."
    - `local_law_2_5/NOTES.md`: the same with "z42 (`reviews/review_z42.md`: LL-2, LL-5 hold, the last existence
      case of LL-5 written out by z42; LL-S, LL-3, LL-7, LL-T hold; LL-U a conjecture), prior art z44".
    - `nine_ratios_specs/NOTES.md`: "z43 (`reviews/review_z43.md`: holds with gaps)".
    - `seven_goal_eliminations/NOTES.md`, `ELIM.md`, `seven_goal_modular/NOTES.md`, `MODULAR.md`,
      `seven_goal_cones/NOTES.md`, `CONES.md`, `seven_goal_baker/NOTES.md`, `BAKER.md`, `seven_goal_residual/NOTES.md`,
      `ROUND13_NOTES_2026-11-28.md`, `ROUND13B_NOTES_2026-11-28.md`: "z47 (`reviews/review_z47.md`: 7G-E-1, 7G-E-2,
      7G-M-1, 7G-F, 7G-W, 7G-B1–B3 hold; 7G-B5 conditional on a tier-E input; 7G-N are argued remarks; 86 → 54
      reproduced one-to-one, 84 − 30 with z41's F2). Old names: Theorem FC = Theorem HC, (C2) = (HC2) (renamed after
      review z37)".
    - `weak_form_tau/NOTES.md`, `LG.md`, `last_pair_ranks/NOTES.md`: "z48 (`reviews/review_z48.md`: LG-1–LG-6 hold,
      LG-H conditionally; the sieve to `3·10⁸` holds conditional on LL-2, LL-5, LL-7; LP's ranks hold)". And `LG.md`
      l. 217: "No reviewer read the proofs." → "No person read the proofs; review z48 (an AI agent, run 16) did."
    - `x7_side_chabauty/X7_REPORT.md`: "> Integrator's note (I16a, run 16): X7's log, unchanged. Review z49 (an AI
      agent): holds, tier D; Lemma X7-M8 is round 13's 7G-M-1 (its 20 closures are not new in run 16); beyond the
      round-12 list the claim "all exponents" rests on round 10's sign-pattern assignment, not rechecked (see
      `X7_SIDE_MOD8.md` §0)."
    - `x9_plain_descent_routes/X9_REPORT.md`: "> Integrator's note (I16a, run 16): X9's log, unchanged. Review z46 (an
      AI agent): holds with stated gaps; (809,409)'s rank 0 now also by z46's own descent; corrections are in
      `LEANABLE_ROUTES.md`."

11. Prior art missing in a new folder: `experiments/research-pairing/weak_form_tau/LG.md` §8, append a bullet:
    "- Found later (`NOVELTY.md` LOC-22, from review z44's reading for Proposition N): the principle behind LG-H — near
    a rational point at which all forms are non-zero squares, any finite set of local conditions leaves infinite
    progressions of parameters — is in the Kepler71 notes (`bridge/qc40/MIXED_GENUS2_BRIDGE_2026-09-12.md` §1, 12
    September 2026) for another system."

12. `OUTPUTS.md` l. 427: the list of run-16 outputs no job regenerates is incomplete. After "`pinch_33.txt`;" insert
    "`seven_goal_eliminations/residual_k6_l6_round13b.txt`, `closed_round13b.txt`, `elim_checkpoint.txt` (written by
    `run_elim.py`; CI reads the list but does not rerun it); `seven_goal_cones/cone_classify.txt`,
    `cone_landscape_12.txt`, `cone_experiment.txt`; `seven_goal_baker/trinomial_lower.txt`, `yu_numbers.txt`,
    `fixed_pair_sweep_100.txt`; `seven_goal_modular/frey_levels.txt`, `unit_relation.txt`; `weak_form_tau/lg_*.txt`
    (the authors' scripts; z48's own programs are in CI); `last_pair_ranks/*.txt` (PARI and `Θ₄` runs; z48's
    `z48_lp_ranks.py` is in CI); `experiments/l9-failure-atlas/data/atlas_m1000.tsv.gz`;
    `experiments/l6-els-sieve/data/pass25_3e7.txt`; `x9_plain_descent_routes/c440.txt`, `cand_curves.txt`,
    `left45.txt`, `variants_991.txt`;".

**B. Should fix (CI hygiene; no result depends on them)**

13. `ci_new.yml` l. 1042: z46's `classes991.py`, `curves.py`, `rank0.py`, `step8.py` rewrite the committed
    `classes991.jsonl` (131,068 lines), `curves_out.json`, `rank0_out.json`, `step8_out.json` in place; only the final
    `git diff` sees a change. Append to l. 1043, after the `planted_case` call: `; git diff --exit-code -- $Z`
    (so a change is reported at the line that made it), and in the comment of l. 1042 add "(four of them rewrite
    their committed .json/.jsonl in place; checked by git diff)".

14. `ci_new.yml` l. 991: "pip install -q sympy==1.14.0" → "pip install -q sympy==1.14.0 numpy==2.5.5" (z47lib, z48's
    scripts and elim7 import numpy; the other jobs pin 2.5.5; here it came only through passagemath).

15. `ci_new.yml` l. 1029, the negative control passes also on a crash: "neg -I -B $Z/z42_partB.py --neg
    $L6/data/survivors_1e7.txt" → "{ python3 -I -B $Z/z42_partB.py --neg $L6/data/survivors_1e7.txt || true; } |
    tail -1 | grep -qx '# DIFFERS'".

16. Round 13b's residual list (the input of the 54 and the 34) is read by CI but regenerated by no job. Add after
    `ci_new.yml` l. 1050 (dry-run by REF16 in the worktree: 82 s, pass, tree clean):
    `mkdir "$T16/rp2"; cp -r $E $SR $C $RP/hourglass_fixed_prime_power "$T16/rp2/"; python3 -I -B "$T16/rp2/seven_goal_eliminations/run_elim.py" 2>/dev/null | diff - $E/run_elim.txt; for f in residual_k6_l6_round13b.txt closed_round13b.txt elim_checkpoint.txt; do cmp "$T16/rp2/seven_goal_eliminations/$f" $E/$f; done   # 81 s: round 13b's bookkeeping from the delivered checkpoint (the eliminations themselves: z47, not in CI)`
    Then drop those three files from fix 12's list.

17. `experiments/referee_z48/outputs/z48_lp_ranks.txt` lacks the last line "# matches" that the committed script prints
    (all else equal; the other eight z48 outputs equal their scripts' stdout up to times; `z48_l9.txt` is the full run,
    CI runs `1000`). Regenerate: `cd experiments/referee_z48 && python3 -I -B z48_lp_ranks.py > outputs/z48_lp_ranks.txt`.

**C. Small text fixes**

18. `experiments/research-pairing/seven_goal_eliminations/ELIM.md` l. 99: "`elim_checkpoint.json`" →
    "`elim_checkpoint.txt`".
19. `experiments/referee_z43/LEAN_TARGETS_LOCAL_STEP.md` l. 34 cites `degen_check.txt`, which is not committed.
    Commit it: `cd experiments/referee_z43 && python3 -I -B degen_check.py > degen_check.txt` (under 1 s; eight lines, all
    `True`; REF16 ran it twice, identical), and in `ci_new.yml` l. 1036 add `degen_check` to the loop ("for s in
    cert_data cps_exact fold4_min five_local height_627 degen_check; do dq ..."). (Else change "check
    (`degen_check.txt`)." → "check (`degen_check.py`; its output was not committed).")
20. `LAST_PAIR.md` l. 450: "of Silverman (1990, Theorem 1)" → "of Silverman (1990, Theorem 1.1)" (z43's R4 label fix
    missed this place).
21. `README.md` l. 126: "conditional on the sweep (HC2) and PARI; reviews z41, z47, each elimination done twice" →
    "conditional on the sweep (HC2), PARI and the tier-C statements HC, 7C-A/B/P and 7G-W (b); reviews z41, z47, each
    elimination done twice"; "(tier D: PARI and Sage must be trusted; review z49)" → "(tier D, conditional as the 54
    and on X7's descents and Chabauty runs: PARI and Sage must be trusted; review z49)".
22. `README.md` l. 18: "[NOVELTY.md](NOVELTY.md) is the novelty register:" → "[NOVELTY.md](NOVELTY.md) is the
    novelty register (AI agents N1 and I16a; not reviewed):".
23. `reviews/review_z45.md` l. 1 (integrator's note): append "`ci_times.sh` keeps its absolute paths (a record; not
    run by CI)." (z47's drivers are already noted).
24. `experiments/research-pairing/good_prime_mechanism/GOOD_PRIME.md` l. 161: "is proved in the Kepler71
    notes," → "is stated, with an argument, in the Kepler71 notes (unrefereed; described as AI-written),".
25. `ci_new.yml` l. 1059, a near-vacuous check: `z48_local.py`'s self-check only asserts that `τ⁺` and `τ⁻` agree on
    150 random cases (a constant `passes` would pass), and its comment claims "known rules at 13, 17", which it does
    not test. Comment "# 0.1 s" → "# 0.1 s (LL-S agreement only; z48_local is exercised by the z48 lines below)".

## What I could not check

- The Lean part (I16b's merge; NOVELTY §2.9 LEAN-16 rows; `FewSplitPrimes.lean`'s docstring, C3).
- The long runs outside CI: z41's pinch on all supports, z47's stage 1/stage 2 on all systems, `run_elim.py` from scratch
  (33 min; with the checkpoint only the bookkeeping is rerun), X7's and z49's descents and Chabauty (PARI/Sage,
  passagemath, 24 MB caches), the lg_sieve production blocks to 3·10⁸, the L6 sieve runs to 10⁸ (untrusted run
  outputs outside the tree), `l6_exact.py` on the survivor files, X8/X9's PARI runs, the Θ₄ finder.
- The outside sources themselves: I relied on z44/z45/z49's readings (Wang–Zhang, Kantharr, Igkerdouki, uwe-schwarz,
  Kepler71 not opened by me); one web search only.
- GitHub's runner: cypari2 2.2.9 there vs 2.4.0a1 here (both PARI 2.17.4); passagemath's install time; numpy unpinned.
- There is no STATUS file at the top level of the tree.

Nothing new learned about the user; no memory used.
