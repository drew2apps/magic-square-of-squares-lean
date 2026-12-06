> Integrator's note (DOCS, release 0.9.0; written with Claude, an AI model): the report of REV09-N, the separate newcomer review of release 0.9.0 (could a mathematician who has never seen the repository find, read and check its claims?), of the candidate `0a7734b`. Its findings were applied in the 0.9.0 fix batch (`CHANGES.md`, 0.9.0), with the exceptions `CHANGES.md` names. Its programs and its proposed patch are in the conductor's scratch folder, not in this repository. Copied from the conductor's reports folder (`reports/rev09n.md`; sha256 157a3b05a58ceaa6…) with the machine paths of the workspace written `<workspace>/`; file:line citations in it are of `0a7734b`; its closing line to the conductor about memory is left out.

Written by an AI model (REV09-N), not read by a person.

# REV09-N: the newcomer test of release 0.9.0 candidate (commit 0a7734b)

Reviewer: REV09-N, an AI model acting as a first-time visitor. Clone: `<workspace>/rev09n/tree`
(`git clone <workspace>/int26`, `git checkout 0a7734b`). Scratch: `<workspace>/rev09n/` (git).
Hard stop 04:00 UTC Sun 6 Dec 2026. Nothing pushed, posted or sent. No edits in the tree.

## Log

- 17:40 UTC start. Read the launch message and brief_rev09.md (top section and REV09-N only).
- Decision: the brief's top section says to read `BRIEF_COMMON25.md` (Rule 0); the launch message forbids reading
  anything else under `<workspace>/`. I follow the launch message (visitor's view) and do not read it;
  the rules I apply are those in the launch message (AI-written header on every file, nothing sent, no edits in the
  tree, nice -n 10, ulimit -v <= 4 GB).
- 17:41 clone done (240 MB working tree). Disk note: host has 2.7 GB free.

## Task 1: what is proved, how sure, what is open (17:41 to 17:42 by the clock, README only plus LEDGER's tier table)

Answer, in five lines, from README.md (lines 1-30) and LEDGER.md's "Tiers" table:

1. Open, and not solved here: whether a 3x3 magic square of nine distinct perfect squares exists.
2. Kernel-checked (tier A, 5148 Lean theorems): necessary conditions; the edge ratio m:n with m <= 1000 is one of 425
   pairs; 233 of them excluded by Lean proofs; the census reduced in Lean to 192 named pairs (`census_capstone`).
3. Computer algebra (tier B): the other 192 pairs excluded by PARI/Sage/Magma (rank-0 curves, Demjanenko-Manin, ...),
   so 425 of 425 ratios with m <= 1000 closed; trust = the CAS programs plus derivations no person has read.
4. Written proofs (tier C, AI-written, AI-reviewed, read by no person): the curves of geometric genus <= 1 on the
   resolved surface are 256 exceptional curves, 128 conics, 16 genus-1 curves (G1E), so by Faltings no curve carries
   infinitely many solutions; seven further items in tier C only conditionally (on this very review).
5. Open: existence; finiteness (would follow from Bombieri-Lang); anything beyond m <= 1000; curves of genus 2-4; the
   seven-squares centre for general exponents. Nothing at all has been read by a person, and the page says so.

Verdict: holds. The first screen (lines 5-30) is good: it says "it is not solved here" in line 7, has three bullets, a
tier key and an honest disclaimer. A newcomer reading at human speed would get task 1 in about ten minutes.

Friction met (numbered F-n; ranked at the end):
- F1 (README:12-15 vs 167): first screen says the 233 are "tier A" and the 192 "tier B"; the census heading at line
  167 says "(tier B, and nine ratios counted on tier-A rows)" and LEDGER's tier B row says 224 tier-B closures also
  have a Lean exclusion. Two framings of the same 425 on one page; a newcomer cannot tell whether 233 or 9 is tier A.
- F2 (LEDGER.md:3): "One page for a reader" -- LEDGER.md is 300 KB with table cells of several thousand characters
  (the "Start here" row alone is about 4 KB). Not a page; it is a database.
- F3 (README:115): "C1 now needs only Bombieri-Lang" uses C1 before it is defined (line 150).
- F4 (README:106): "re-implemented independently by the long-running session" and README:90 "R17L; R17M, R17N, R17O;
  REFK12, REFK13; REFK14" -- internal process names on the front page; meaningless to a visitor.
- F5 (README:155-165): "Tier C since release 0.9.0 (conditional on that release's review)" -- a visitor cannot tell
  whether that review has happened or what it found; the README does not link to it.
- F6 (README:34-36): no word on how to install Lean (elan) or that `lake exe cache get` downloads several GB; a
  programmer who has never used Lean is stuck at line 35.
- F7 (README:181): "Which of `global.py`'s curves closes each of the 60 rank-0 rows" -- `global.py` is not
  introduced, and "60 rank-0 rows" collides with "78 rank-0 computation-only closures" (README:86). Two numbers, no
  key.
- F8 (README:104-105): the G1E proof sketch ("Newton-polygon lower bounds at 544 specialisations against one gcd
  modulo a prime, used only as an upper bound; both sides are 27184") cannot be parsed without the folder.
- F9 (README:87, 133): the M3-12 paper is on "aiXiv" (aixiv.online), easily misread as arXiv; one clause saying what
  aiXiv is would help.

## Task 2: run the quick check (17:42 to 17:48)

- `bash scripts/checks/quick.sh` in the clone: 14 steps, `quick: ALL OK`, exit 0, 8.1 s wall (README promises "under a
  minute"). Python 3.13.18, no packages, no network. Same result (8.7 s) on a `git archive` export with no `.git`
  (what a ZIP or Zenodo download gives): `verify_manifest` says "git not available" and still passes.
- Verdict: holds. It runs first time, from a plain copy, and each line says what it checked.
- What it does not do, tested by planting one-number changes in README.md of the export
  (`<workspace>/rev09n/plant_readme.sh`, output `plant_readme.out`): every change is refused by
  `verify_manifest` (hash), but only 6 of 12 are refused by a check of the number against its source:
  caught by a content check: "425 listed, 424 closed" (check_counts, census_table), 5148 -> 5149 (lean_theorems),
  268 -> 267, 122 -> 121, 6 -> 7 (census_table), tier C -> A for G1E (check_tiers);
  not caught (manifest hash only): first-screen "233 by proofs" -> 232 and "192 by computer algebra" -> 191, "256
  singular points" -> 255, "128 conics" -> 126, "For 8 of the 192" -> 7, "3,212 of 3,234" -> 3,211.
  So README:39-40 ("The numbers on this page are checked against their sources by the quick check") over-claims: a
  contributor who edits README and regenerates MANIFEST.sha256 (as CONTRIBUTING presumably asks) would pass with a
  wrong first-screen 233/192.

Friction met:
- F10 (README:39-42) over-claim above. Fix (README.md:39-40), old: "The numbers on this page are checked against
  their sources by the quick check: the census counts by `check_counts.py` (against the Lean lists and data files), the
  methods by `census_table.py`," new: "The census line, the methods line, the tiers and the theorem count on this page
  are checked against their sources by the quick check (the other numbers, such as 233/192 in the first bullet, 256,
  128 and 16, only by the file hashes of `MANIFEST.sha256`): the census counts by `check_counts.py` (against the Lean
  lists and data files), the methods by `census_table.py`,". Better: add the first-screen sentence "233 by proofs ...
  192 by computer algebra" to check_counts' list of checked sentences.
- F11 (quick.sh output): the step names (`certs_1977`, `check_tiers_ctl`, `lean_thm_ctl`) and the truncated last
  column (`check_links ... MAP.`) mean little to a newcomer; the script header explains them, the output does not.
  Nit.
- F12: when a planted tier flip made `check_tiers` fail, `check_tiers_ctl` (the self-test) failed too, so one error
  shows as two failures. Nit.

## Task 3: find the proof of the genus-1 classification; what to read; where each step is checked (17:48 to 17:51)

Path a newcomer takes: README:16-19 (statement) -> README:98-113 (G1E paragraph) -> the reader packet
`docs/reading/G1E_READER.md` -> the folder `experiments/curves_on_the_surface/genus1_classification/` (README, `G1E.md`,
`h1/H1.md`). Found in under two minutes; the reader packet is the right door and is good.

What a reader must read (about 7 pages; the packet §5, the folder README and H1.md §5 agree):
1. `h1/H1.md` §1.1 and §2.1: the surface `V` (Lemma 2.0), its resolution (Lemma 1.1), the regularity criterion
   (Prop. 1.2).
2. `G1E.md` §6: G1Z-1 (a curve of genus <= 1 has its tangent lift in the rank locus Z). I read it: short, complete,
   uses only P1 and characteristic 0.
3. `G1E.md` §3 (Lemmas R, E, S) with `h1/H1.md` §3 ((R'), (E'), (S')).
4. `G1E.md` §5.1-5.2 (Lemma GL, Lemma D) and §17 (steps G-a to G-e).
5. `G1E.md` §5.4 (G1E-V: generic line to curves). I read it: the transcendence-of-the-slope argument is clear.
6. `h1/H1.md` §2.2-2.4 (P5: genera over the 13 special lines; the 128 conics).
7. About 300 lines of code: `h1/p4/simple_check.py` (exact supports), `g1e_lib.py`/`line_cert.py` (upper bound,
   region test), `generic_cert.py`, `h1/p1/p1lib.py` (P1 charts).

Where each step is checked (from the packet §4 and the folder README, confirmed by listing the files; every file the
packet names exists):

| step | written in | checked by program | independent programs in the tree | rerun by me |
|---|---|---|---|---|
| V, V~ | H1 Lemma 2.0, 1.1 | none (reading only) | none | - |
| P1 regularity of 9 tensors | H1 §1.1 Prop 1.2 | round17 `ts_new24_exact.py` | `genus1_bound/r17check/check_more.py`, `h1/p1/p1_run.py`, `independent/rv_p1.py` | not rerun (2 min per tensor and chart set) |
| P2 = G1Z-1 | G1E §6 | none (reading only) | none (REF17 read it) | read |
| Lemmas R, E, S | G1E §3, H1 §3 | none (Singular vdim spot checks of E) | none | - |
| Lemma D (degrees in c) | G1E §5.2, §17 | `h1/p4/simple_check.py` part D (arithmetic only) | symbolic check mod q (`G1E_EVIDENCE.md`, evidence) | - |
| Lemma GL lower side (544 slopes) | G1E §5.1-5.3 | `generic_cert.py spec`/`check` | `h1/p4/simple_check.py`, `independent/rv_batch.py`, `p6_sage.py` (one slope) | `check` on the 544 stored files: diff empty, 0.3 s, "sum of generic lower bounds: 27184" |
| Lemma GL upper side | G1E §5.1, Lemma S | `generic_cert.py modp -2` | `independent/rv_modp.py`, `p6_sage.py` | yes: diff empty vs `gen_modp.txt`, 15 s |
| G1E-V | G1E §5.4 | none (reading only) | none | read |
| P5 genera | H1 §2.2-2.4 | `special_lines.py` | `h1/p5/p5_genera.py`, `p5_singular.py`, `independent/rv_p5.py` | yes: diff empty vs `special_lines.txt`, 0.1 s |
| one-line certificate | G1E §4.1 | `line_cert.py 7 3` | L3 in `run_1977/l3/` | yes: VERDICT: CERTIFIED, 19 s |

Also rerun: `g1e_run.py --check` (tensor sha256 OK). venv with the pinned python-flint 0.9.0, numpy, sympy, cypari2
from `requirements.txt` (installed in about 15 s).

Verdict: holds. The packet tells a mathematician exactly what to read and what the computer did, and says honestly
that the proof is spread over two files with change sections and that no clean single-file proof exists.

Friction met:
- F13 (packet §5, folder README): the proof is spread over `G1E.md` (with its change sections §14-§17, which amend
  earlier sections) and `h1/H1.md` (which amends G1E's lemmas); a reader must hold both and the amendments in mind.
  The packet says so (§6 last bullet). This is the single biggest obstacle for a mathematician: a clean
  single-file proof (`G1E_PROOF.md`, about 10 pages, sections in the order of the packet's §5) is the fix.
- F14 (`docs/reading/G1E_READER.md`:§4 note "Paths are relative to experiments/curves_on_the_surface/genus1_classification/"):
  two paths in its table are not under that folder: "round 17's `ts_new24_exact.py`" (it is
  `experiments/curves_on_the_surface/round17/round17_tensor_scan/ts_new24_exact.py`) and "G1C's
  `r17check/check_more.py`" (it is `experiments/curves_on_the_surface/genus1_bound/r17check/check_more.py`). Fix:
  old "round 17's `ts_new24_exact.py`" -> new "round 17's `../round17/round17_tensor_scan/ts_new24_exact.py`"; old
  "G1C's `r17check/check_more.py`" -> new "G1C's `../genus1_bound/r17check/check_more.py`".
- F15 (packet §3, §5 item 3): the packet writes (R′), (E′), (S′) with U+2032 primes; `H1.md` writes (R'), (E'), (S')
  with ASCII apostrophes, so a text search for the packet's label finds nothing. Fix: use ASCII `(R')` etc. in the
  packet.
- F16 (`G1E.md` §5.6, lines 361-372, and §13 "Files (`<workspace>/g1e/`)"): the commands there are the author's
  (`<workspace>/g1e`, `PY=<workspace>/flintenv/bin/python3`, no `g1e_run.py`), and differ from the folder README's
  "How to rerun". Since G1E.md is frozen, add one line under the §5.6 heading: "In this repository use the commands of
  this folder's README.md, 'How to rerun' (through `g1e_run.py`); the commands below are the author's, as run."
- F17 (`g1e_lib.py`:22): `TENSORS = '<workspace>/ref082/experiments/research-pairing/round17/...'` -- a
  machine path inside a frozen script. Explained in the README (why `g1e_run.py` exists). Side effect found: on the
  machine where the repository was made, running `line_cert.py 7 3` directly (without `g1e_run.py`) silently reads
  that outside file and prints CERTIFIED, so a reviewer on that machine can bypass the sha256 check without noticing.
  For a visitor it simply fails. Should: make `g1e_lib.py` read the path from an environment variable when set
  (breaks the pinned hash, so probably leave as is and keep the README warning).
- F18 (folder README, G1E.md §0.1): labels in quick succession (P1, P2, P5, G1Z-1, G1E-V, G1E-GL, G1E-LC, G1E-12,
  Lemma GL, LC, REFG1E, REF17, REV25-A, H1, G1C, L3, I25, "route (a) of the brief", "deliverable 1"). The glossary helps;
  "the brief" and "deliverable 1" are an agent's task language with no referent for a visitor.

## Task 4: reproduce one census closure (17:51 to 17:56): the pair (40, 9)

Choice: (40, 9), row 11 of `docs/CENSUS_TABLE.md`: "rank 0 (an elliptic quotient)", computation only (no Lean proof),
closing curve row 4 of `scripts/census/g1_full/closing_curves_192.tsv`: `w*K`, model `[0,3577922,0,7984925229121,0]`,
"rank 0: PARI ellrank [0, 2] on this curve, [0, 0] on an isogenous curve (ellisomat)".

Path a newcomer takes: README:167-185 -> `docs/CENSUS_TABLE.md` ("How to read a row") -> `closing_curves_192.tsv`
-> `scripts/census/g1_full/global.py` (its docstring is the only statement of the method next to the code) ->
`docs/G1_FULL_SYSTEM.md` "The system" (why a square of ratio m:n gives t with F0, F8, F4, L, U all squares) and
"Result 3" (the rank-0 method) and "Reproduce" (the commands). About 5 documents; no README in the folder.

1. The repository's program: `global.py` on `{"open": [[40, 9]]}` (venv with the pinned cypari2 2.2.9), 1.8 s, exit 0:
   `40 9 CLOSED by ['w*K']`; 11 other curves rank >= 1. Under `ulimit -v 4000000` it prints 1224 lines
   "Warning: not enough memory, new thread stack" before the answer (REPRODUCE.md warns about PARI under 4 GB;
   `global.py` is not in its list, and here it still finished).
2. My own derivation and code, no program of the repository imported or read
   (`<workspace>/rev09n/task4/closure_40_9.py`, `lvalue_40_9.py`):
   - from the five forms: K(w) = S^2 (w+1)^2 - 16 m^2 n^2 w = 4LU/b^4 and w = t^2, so (w, y) on y^2 = w K(w); scaled
     X = S^2 w: `[0, 3577922, 0, 7984925229121, 0]`, equal to the tsv's model.
   - rank: eclib's mwrank (via passagemath 10.8.14) cannot decide it on any of the 8 curves of the isogeny class
     (rank bound 2, Sha[2] in the way; consistent with the tsv's "ellrank [0, 2] on this curve"). So I computed
     L(E,1) myself in pure Python: a_p from point counts on the minimal model (p < 16000), the root number +1 by the
     theta (functional-equation) test at t = 1.1 and 1.25 (ratio 1.000000000000), L(E,1) = 2.011909408121 (tail
     < 1e-27), inside the repository's certified interval [2.011909407984, 2.011909408257]
     (`experiments/census/second_programs/rank0_lvalue.txt` line 3, which I read only afterwards). Rank 0 follows by
     Kolyvagin given modularity, the same assumption as the repository's second program. N = 2135280 was taken
     from Sage; a wrong N fails the theta test.
   - torsion: x^2 + A2 x + A4 has negative discriminant, so one rational 2-torsion point and cyclic torsion; gcd of
     #E(F_p) is 8; the order-4 point P = (2825761, 8584661918) is not a double modulo 17, so E(Q)_tors = Z/4.
   - the four torsion points give w = infinity, 1, 0, 1, i.e. t = infinity, +-1, 0: all degenerate (t = 0 fails F4).
   Result: CLOSED, agreeing with the repository. Wall time of my check 10 s.

Verdict: holds (the closure reproduces, by a second route). For a newcomer: holds with gaps (the method is findable,
but only by reading five documents, and the derivation of the system lives in a 110 KB note).

Friction met:
- F19 (`scripts/census/g1_full/`, 203 files, and `scripts/census/`): no README. The task says "from its folder", and
  the census rows have no folder of their own; the one folder they point to is a flat directory of 203 programs and
  outputs from several runs. Fix: add `scripts/census/g1_full/README.md` (AI line; one paragraph saying what the five
  forms are and linking `docs/G1_FULL_SYSTEM.md` "The system"; a table: method -> program -> output -> census rows;
  "to check one rank-0 row: `echo '{"open": [[40, 9]]}' > p.json && python3 -I -B global.py p.json out.json`").
- F20 (`docs/G1_FULL_SYSTEM.md`:450, "Reproduce"): `cd ../.. && lake build` after `cd scripts/census/g1_full` lands
  in `scripts/`, not the root (the block was written for `scripts/g1_full`, v0.8.4 line 446; the restructure added a
  level). Fix: old `cd ../.. && lake build          # the Lean theorems;` -> new
  `cd ../../.. && lake build       # the Lean theorems;`. (Worth a mechanical search for other relative `cd ..` lines
  in moved folders' READMEs; I met only this one.)
- F21 (`global.py` usage): its input format (`{"open": [[m, n], ...]}`) and its 4 GB behaviour (a page of PARI
  warnings) are only in G1_FULL_SYSTEM.md's Reproduce block. A one-line usage in the docstring would do.
- F22 (`REPRODUCE.md`:76-77): "the executor's report" cites a document that is not in the repository. Fix: old
  "(the executor's report; each failure was reproduced on the tree before the restructure)" -> new "(each failure was
  reproduced on the tree before the restructure)".
- F23 (`CONTRIBUTING.md` "Check one census row", step 3): the worked example (15, 8) is a Demjanenko-Manin row, for
  which `ellrank = [1, 1]` is only the input; a newcomer who runs it has not checked a closure. A rank-0 example
  (e.g. (40, 9): `global.py` on one pair, closing curve row 4) would close a row end to end in two seconds.
- F24 (README:181 vs README:86): "the 60 rank-0 rows" vs "78 rank-0 computation-only closures". Counted from
  `closing_curves_192.tsv` and `docs/CENSUS_TABLE.md`: 78 = 60 closed by `ellrank` + 18 by `L(E,1) != 0`; the split is
  explained only in MAP.md:100 and OUTPUTS.md:439. Fix (README.md:181): old "Which of `global.py`'s curves closes each
  of the 60 rank-0 rows is PARI's answer" -> new "Which of `global.py`'s curves closes each of the 60 rank-0 rows
  closed by `ellrank` (the other 18 of the 78 computation-only rank-0 rows are closed by `L(E,1) ≠ 0`) is PARI's
  answer".

## Task 5: trace two numbers on the README to their source (17:56 to 17:58)

Number 1: README:13-15 (first screen) "425 ratios ... 233 by proofs checked by the Lean kernel (tier A), 192 by
computer algebra (tier B)" -- chosen because task 2 showed the quick check does not test it.
- Source: `MagicSquareOfSquares/G1Census1000.lean` `exceptions1000` (with `exceptions1000_length : ... = 425`, by
  `decide +kernel`); `MagicSquareOfSquares/CoverDescentTable.lean` `ratios` (119); `lean_rank/LeanRank/HeadlineCensus.lean`
  `nineRatios`, `leanClosed`, `computationOnly192` (`computationOnly192_length = 192`, `exceptions_leanClosed_length`
  = 114); `CensusClosureMSS.censusClosureRatios` (6); `CensusRowsB*.ratios` (144, of which 125 census pairs).
- My own parse of those Lean lists (`<workspace>/rev09n/task5/trace_233_192.py`, no repository program):
  425 census pairs; 233 with a Lean exclusion, 192 without; `computationOnly192` (192, distinct) equals the census
  minus the Lean lists exactly; `docs/CENSUS_TABLE.md` has 425 rows, tier "Lean" 233, "computation only" 192, and
  its computation-only set equals `computationOnly192`. Holds. (That the Lean theorems over these lists build is
  CI's claim; I did not build Lean: the 13 GB `lean_rank` build does not fit this 7 GB machine.)
- Path to find it: README -> LEDGER "Start here" row (4 KB cell) -> `HeadlineCensus.lean` docstring, which states the
  119 + 114 = 233 split in one paragraph (lines 21-30). The Lean docstring is clearer than LEDGER.

Number 2: README:199-200 "rank 0 on 3,212 of 3,234 curves, rank 1 with saturation at primes <= 2000 on 176 of 182"
-- chosen because it is deep in the page and not in any check.
- Source: `experiments/census_extended/extended_table/README.md`:32-46 -> `census_extended.txt` (tally by range,
  claim, verdict) -> `curves.tsv` (one line per curve with Magma's verdict and the request id in
  `magma_x9k_raw.txt`).
- My recount from `curves.tsv`: 3,234 curves claimed rank 0, 3,212 with a Magma verdict "rank 0", 22 "not
  confirmed"; 243 rank-1 generator curves = 61 "not used (inventory error)" + 182 active, of which 174 with
  `TwoPowerIsogenyDescentRankBound 1` and 2 by `MordellWeilShaInformation` = 176, and 6 with bound 3. Equal to
  `census_extended.txt` (495 + 750 + 1967 = 3212; 27 + 30 + 119 = 176) and to the README. Holds.
- I did not re-ask Magma (public calculator; nothing sent).

Also checked in passing: "5148 Lean theorems (1549 + 3599)": a naive grep of `theorem`/`lemma` lines gives 1550 and
3601; the difference is declarations inside comments (e.g. `MagicSquareOfSquares/G1Centre.lean`:27, a docstring
line beginning "theorem that ..."), which `lean_theorems.py`'s parser skips. Holds.

Verdict: holds for both. Tracing takes a newcomer 5-10 minutes per number, because the route goes through
LEDGER's long cells or a folder README; the sources themselves are clean.

Friction met:
- F25 (README:198-201): the extended-table sentence gives no link to the file that tallies it. Fix: old
  "rank 1 with saturation at primes ≤ 2000 on 176 of 182 (tier D;" -> new "rank 1 with saturation at primes ≤ 2000
  on 176 of 182 (tier D; tallied in `experiments/census_extended/extended_table/census_extended.txt`;". Nit.
- F26 (`experiments/census_extended/extended_table/README.md`:14-15): "The brief's scope is `m ≤ 9000`" -- "the
  brief" is an agent's task statement, not in the repository. Same pattern as F18. Fix: old "The brief's scope is
  `m ≤ 9000` and the degenerate types to 14000;" -> new "The run's scope was `m ≤ 9000` and the degenerate types to
  14000;".

## Task 6: how I would add a check for a new census row (17:58 to 17:59)

Where a newcomer looks: CONTRIBUTING.md has "Check one census row" (reading and recomputing) and "Add a computation"
(where files go, README order, CI step, pins, OUTPUTS.md); it has no section "add or change a census row". The list of
files that hold the census is in the docstring of `scripts/tools/census_table.py` (lines 5-29) and in
`scripts/checks/check_counts.py`'s header, not in CONTRIBUTING.

What I would do (tested as a dry run in a scratch export `/tmp/rev09n_t6`, never in the clone; artefacts in
`<workspace>/rev09n/task6/`):
1. Write the check as a program that rebuilds the row from `(m, n)` and prints one line per pair: I wrote
   `scripts/census/g1_full/check_rank0_rows.py` (reruns `global.py`'s rank-0 analysis on the "rank 0 (ellrank)" rows of
   `closing_curves_192.tsv`; 3 rows in 2.9 s; output `40 9 CLOSED by ['w*K']`, `49 31 CLOSED by ['w*f0*f8']`,
   `55 48 CLOSED by ['w*f0*f8', 'w*K']`), with the AI line first, and committed its output next to it.
2. Add a step to `.github/workflows/ci.yml`, job `quick` (tier B goes in `ci.yml`, CONTRIBUTING "Add a computation"):
   `pip install -q -c "$GITHUB_WORKSPACE/requirements.txt" cypari2 && python3 -I -B <program> | diff - <output>`.
3. Run `bash scripts/checks/quick.sh`: only `verify_manifest` failed ("hash differs: .github/workflows/ci.yml",
   "present but not listed" for the two new files). `python3 -I -B scripts/checks/verify_manifest.py --write`
   ("wrote MANIFEST.sha256: 7263 files"), then `quick: ALL OK`.
4. Guard test: with the pip line written without `-c requirements.txt`, `check_pins.py` refused it at the exact line
   ("ci.yml:310: pip install without -c ..."). Good.
5. Then, by hand (no check reminds you): a row in `docs/OUTPUTS.md` if no job reran the output (here one does), the
   folder's README (there is none: F19), a line in CHANGES.md, and, only if the row's method or tier changes, the
   LEDGER row first and the owner's decision (CONTRIBUTING rules 2 and 5); a changed count also needs
   `check_counts_data.json`, `census_table.py`'s totals, README's census line and `docs/CENSUS_TABLE.md` regenerated.
6. For a genuinely new census pair (a census beyond m <= 1000), the files are: the Lean list `exceptions1000`
   (`G1Census1000.lean`, generated by `scripts/census/g1_full/gen_census1000.py`), `open_pairs_1000.txt`,
   `dm_closures.txt`, `closing_curves_192.tsv` (+ `closing_curves_192.py`), `computationOnly192` in
   `HeadlineCensus.lean`, `check_counts_data.json`, `census_table.py`; that is a release-sized change behind an owner's
   decision, and nothing in CONTRIBUTING walks a newcomer through it.

Verdict: holds with gaps. The guard rails (manifest, pins, counts, census table) work and catch the mistakes I planted;
a newcomer can add a check in about 20 minutes. Gap: no single place lists the files a census row lives in.

Friction met:
- F27 (CONTRIBUTING.md, after "Check one census row"): add a section. Proposed text (new):
  "## Add a check to a census row
  A census row lives in these files: the pair in `MagicSquareOfSquares/G1Census1000.lean` (`exceptions1000`); its
  method in `scripts/census/g1_full/open_pairs_1000.txt`, `dm_closures.txt` or `scripts/checks/check_counts_data.json`;
  for the 192 computation-only rows, its closing curve in `scripts/census/g1_full/closing_curves_192.tsv`; its Lean
  theorem, if any, in the files named in `docs/CENSUS_TABLE.md`. A check is a program that rebuilds the row from
  `(m, n)` and prints one line per pair, with its output committed beside it and a step in `ci.yml`, job `quick`:
  `python3 -I -B <program> | diff - <output>`. Then `python3 scripts/checks/verify_manifest.py --write` and
  `bash scripts/checks/quick.sh`. A check never changes a count; a change of method or tier starts with the LEDGER row
  and needs the owner's decision (rules 2 and 5)."
- F28: `global.py` prints "PARI stack size set to 2000000000 bytes, ..." on stdout, so any `| diff` check built on it
  carries that line. Nit (it is in the committed outputs that use it, presumably).

## Validation of the proposed fixes (18:00 to 18:02)

All 16 text fixes below that are given as old -> new were applied to a fresh `git archive` export by
`<workspace>/rev09n/apply_fixes.py` (each old text occurs exactly once; the exact strings with their line
breaks are in that script, and the result as a diff in `<workspace>/rev09n/fixes.diff`). After
`verify_manifest.py --write`, `bash scripts/checks/quick.sh` gives `quick: ALL OK` (14 of 14). So none of them trips
`check_counts`, `check_tiers`, `census_table` or `check_links`. The clone and `<workspace>/int26` are
unchanged (`git status` empty).

## Friction list, ranked by how much it would stop a newcomer

| rank | id | where | what stops the newcomer | grade | fix |
|---|---|---|---|---|---|
| 1 | F5 | README.md:155-165; GLOSSARY rows 118-121; LEDGER header | Seven items are "tier C ... conditional on that release's review"; the page names no outcome and no report, so a visitor cannot tell what is proved | must (before release) | after REV09-T: heading old "## Tier C since release 0.9.0 (conditional on that release's review)" -> new "## Tier C since release 0.9.0"; README:161-163 old "The owner put them in tier C on 5 December 2026 on condition that the hostile review of release 0.9.0 passes them; an item it fails goes back to tier D." -> new "The owner put them in tier C on 5 December 2026; the separate review REV09-T ([reviews/review_rev09t.md](reviews/review_rev09t.md)) passed <k> of them (<list>); <the others> went back to tier D." and the same in GLOSSARY ("C since 0.9.0 (conditional on REV09-T)" -> "C since 0.9.0 (review REV09-T)") |
| 2 | F10 | README.md:39-40 | "The numbers on this page are checked against their sources by the quick check" is false for the first-screen 233/192, 256, 128 and for "8 of the 192", "3,212 of 3,234" (planted changes pass every content check; only the manifest hash catches them) | must | old "The numbers on this page are checked against their sources by the quick check: the census counts by" -> new "The census line, the methods line, the tiers and the theorem count on this page are checked against their sources by the quick check (the other numbers, such as 233 and 192 in the first bullet or 256, 128 and 16, only by the file hashes of `MANIFEST.sha256`): the census counts by"; better still, add the first-screen sentence to `check_counts.py`'s checked sentences |
| 3 | F20 | docs/G1_FULL_SYSTEM.md:450 | a documented command fails after the restructure (`cd ../..` from `scripts/census/g1_full` lands in `scripts/`) | must | old "cd ../.. && lake build          # the Lean theorems;" -> new "cd ../../.. && lake build       # the Lean theorems;" |
| 4 | F13 | genus1_classification/ (G1E.md + h1/H1.md) | the main tier-C proof is spread over two files whose later sections (G1E §14-17, H1 §3) amend earlier ones; a mathematician must assemble it | should (large) | write `experiments/curves_on_the_surface/genus1_classification/G1E_PROOF.md`: the proof in the order of the packet's §5, each lemma stated and proved once with the amendments folded in, each computational step naming its program and output; keep G1E.md and H1.md as the record |
| 5 | F6 | README.md:34-36 | no word on installing Lean or on memory for the main library; a programmer new to Lean is stuck at `lake` | should | add after line 36: "Lean comes from elan (<https://github.com/leanprover/elan>); `lake` then installs the version named in `lean-toolchain`. `lake exe cache get` downloads Mathlib's compiled files (several GB), and the main library needs about 10 GB of memory ([REPRODUCE.md](REPRODUCE.md), "Lean")." |
| 6 | F2 | LEDGER.md:3 | "One page for a reader": the authority document is 300 KB with multi-KB table cells; a newcomer told to read it first gives up | should | old "One page for a reader who wants to know, for any sentence in this repository, which kind of sentence it is." -> new "The register of every claim, for a reader who wants to know, for any sentence in this repository, which kind of sentence it is (long: start with the section "Tiers" and use your browser's search)."; longer term, a one-screen summary table (claim, tier, file) at the top |
| 7 | F29 | REPRODUCE.md §4 (lines 122-152) | the job table's cells (the `rank` cell about 5 KB) are a history of runs, agents and counts; a newcomer cannot find "what does this job run and how long" | should (large) | keep per job: workflow and tier, what it runs, time; move the history to CHANGES.md. Example row: "\| `rank` \| `ci.yml`, every push; tier A (`lean_rank/`) \| builds `lean_rank/`, checks that every `#print axioms` line answers with the three standard axioms, compiles the checks files and requires every forge file to fail at its listed lines (the list: the job's `run:` block) \| about 6 minutes with the cache, 18-23 without \|" |
| 8 | F19 | scripts/census/g1_full/ (203 files), scripts/census/ | no README where the census closures live; "from its folder" has no folder | should | new `scripts/census/g1_full/README.md`: AI line; one paragraph on the five forms with a link to `docs/G1_FULL_SYSTEM.md` "The system"; a table method -> program -> output -> census rows; "to check one rank-0 row: `echo '{"open": [[40, 9]]}' > p.json && python3 -I -B global.py p.json out.json`" |
| 9 | F27 | CONTRIBUTING.md | no section on adding or checking a census row's files | should | new section "## Add a check to a census row" (full text in Task 6, F27) |
| 10 | F1 | README.md:167 vs 12-15 | the 233 are "tier A" on the first screen and "tier B, and nine ... tier-A rows" in the census heading | should | old "## The census of edge ratios `m ≤ 1000` (tier B, and nine ratios counted on tier-A rows)" -> new "## The census of edge ratios `m ≤ 1000` (233 closures with a Lean proof, tier A; 192 by computation only, tier B)" |
| 11 | F23 | CONTRIBUTING.md "Check one census row" | the worked example (15, 8) is a Demjanenko-Manin row: `ellrank [1, 1]` is only an input, so the newcomer has not checked a closure | should | add a rank-0 example: "For a rank-0 row such as (40, 9): `cd scripts/census/g1_full && echo '{"open": [[40, 9]]}' > /tmp/p.json && python3 -I -B global.py /tmp/p.json /tmp/out.json` prints `40 9 CLOSED by ['w*K']` (two seconds)." |
| 12 | F24 | README.md:181 vs 86 | "60 rank-0 rows" vs "78 rank-0 computation-only closures", no key | should | old "of the 60 rank-0 rows is PARI's answer" -> new "of the 60 rank-0 rows closed by `ellrank` (the other 18 of the 78 computation-only rank-0 rows are closed by `L(E,1) ≠ 0`) is PARI's answer" |
| 13 | F16 | G1E.md §5.6 | the author's commands (`<workspace>/g1e`, no wrapper) differ from the folder README's | should | add under the §5.6 heading: "In this repository use the commands of this folder's README.md, "How to rerun" (through `g1e_run.py`); the commands below are the author's, as run." |
| 14 | F4 | README.md:90, 106 | internal agent ids on the front page | should | old "(R17L; R17M, R17N, R17O; REFK12, REFK13; REFK14; their reports are listed in [reviews/README.md](reviews/README.md))" -> new "(their reports are listed in [reviews/README.md](reviews/README.md))"; old "re-implemented independently by the long-running session." -> new "re-implemented independently by another AI session." |
| 15 | F14 | docs/reading/G1E_READER.md §4 | two paths not under the stated base folder | nit | old "round 17's `ts_new24_exact.py`" -> new "round 17's `../round17/round17_tensor_scan/ts_new24_exact.py`"; old "G1C's `r17check/check_more.py`" -> new "G1C's `../genus1_bound/r17check/check_more.py`" |
| 16 | F3 | README.md:115 | C1 used before it is defined (line 150) | nit | old "C1 now needs only Bombieri–Lang:" -> new "C1 (the conditional finiteness statement, last bullet of "Earlier work on genus 1" below) now needs only Bombieri–Lang:" |
| 17 | F15 | G1E_READER.md | (R′), (E′), (S′) with U+2032; files use ASCII (R') etc.; search fails | nit | replace the 6 primes by ASCII apostrophes |
| 18 | F22 | REPRODUCE.md:74-75 | cites "the executor's report", not in the repository | nit | old "on two cores (the executor's report; each failure was reproduced on the tree before the restructure)." -> new "on two cores (each failure was reproduced on the tree before the restructure)." |
| 19 | F26 | extended_table/README.md:14 | "the brief" | nit | old "The brief's scope is `m ≤ 9000`" -> new "The run's scope was `m ≤ 9000`" |
| 20 | F25 | README.md:199-200 | no pointer to the tally | nit | old "on 176 of 182 (tier D;" -> new "on 176 of 182 (tier D; tallied in `experiments/census_extended/extended_table/census_extended.txt`;" |
| 21 | F17 | genus1_classification/g1e_lib.py:22, p6_sage.py:27, sym_driver.sh:4-5 | machine paths in pinned scripts; on the machine that made the repo a direct run silently reads an outside file | nit | keep (pinned); the README explains `g1e_run.py`; optionally add to the README: "Run the scripts only through `g1e_run.py`; run directly, they read the author's path." |
| 22 | F9 | README.md:87, 133 | "aiXiv" easily read as arXiv | nit | old "posted on aiXiv as aiXiv:2612.00004v1" -> new "posted on aiXiv (aixiv.online, not arXiv) as aiXiv:2612.00004v1" |
| 23 | F21, F28 | global.py | usage and 4 GB behaviour only in G1_FULL_SYSTEM.md; PARI's "stack size" line on stdout | nit | docstring line: "Usage: python3 -I -B global.py PAIRS.json OUT.json, PAIRS.json = {"open": [[m, n], ...]}; needs cypari2; under 4 GB PARI prints thread-stack warnings and still finishes." (global.py is not pinned as far as I saw; if it is, put the line in the new folder README) |
| 24 | F8, F18 | README.md:104-105; folder README | dense sketch; agent task words ("route (a) of the brief", "deliverable 1") | nit | leave the sketch to the packet; in G1E.md the words are history |
| 25 | F11, F12 | quick.sh output | step names unexplained in output; one planted error fails two steps | nit | none needed |

## Overall verdict

Task verdicts: holds 5 (tasks 1, 2, 3, 4, 5), holds with gaps 1 (task 6), fails 0. Friction: 3 must, 11 should,
11 nit lines above (25 rows, some merging two items).

Could a programmer pick this up? Yes. The quick check runs in 8 s from a plain copy (no `.git`, no packages), every
step says what it checked, the pinned `requirements.txt` installs in seconds, the folder READMEs give commands that
work (G1E's five reruns and `global.py` reproduced their committed outputs exactly), and the guard rails (manifest,
pins, counts, tiers, census table) caught every mistake I planted while adding a CI step. What slows a programmer:
no Lean install line, folders of 200 files with no README, and long documents written as run histories.

Could a mathematician pick this up? Yes, with effort. The front page says in seven lines what is and is not proved
and that no person has read anything; the census is one generated table with one row per pair; the G1E reader packet
gives a 7-page reading list and, step by step, the written proof and the programs that check it, and is honest that
no single-file proof exists. I reproduced one closure, (40, 9), by a different route (my own L(E,1) and torsion, no
PARI), and it agrees to 10 digits with the repository's certified interval. What slows a mathematician: the proof of
the main tier-C theorem spread over two files with amendment sections, LEDGER as a 300 KB "page", and internal labels
(agent ids, "the brief", "the long-running session") that the glossary explains but the text should not need.

Not done: no Lean build (the main library needs about 10 GB and `lean_rank/` 13 GB; this machine has 7 GB); P1
(the 2-minute-per-tensor regularity run) and the 75-CPU-minute `generic_cert.py spec` not rerun; no Magma (nothing
sent); the Zenodo DOI and CI badge not opened (no network use); `BRIEF_COMMON25.md` not read (launch message).


Finished 18:03 UTC.
