# Past the wall — push-through synthesis (PARTIAL)

**Written by an AI model (coordinator synthesis). Not read by a person. Tier D throughout.**
**PARTIAL:** this synthesis was written under Drew's wrap-up instruction of Dec 3, 2026, 20:22 PST
("stop starting new work and wrap up in the next 5 minutes"). Strands 2, 3, and 4 reported
completely. Strand 1's report file exists on disk but is INCOMPLETE: it contains
`[PLACEHOLDER]`s and references a §4 that was never written (see §3 below). Nothing in this
file upgrades any strand-1 number that the strand itself left as a placeholder. No new
computation, verification, or strand was started for this synthesis.

**Pin: `d477b59b11c12ac936e94116062c0e4964ad58eb`** (Release 0.8.4, origin/main HEAD).
All repo facts are at this pin unless stated otherwise. The local checkout
`~/workspace/mssq3-v6-claims` was left untouched at `44bf07b`. Nothing was pushed,
committed, tagged, emailed, or messaged. Drew authorised code and git work explicitly
Dec 3, 2026, 19:50 PST; that authorisation did not cover pushes/commits/tags/messages.

**Evidence discipline.** Every claim is sorted kernel-checked / computed / prose-only
in the strand reports; the sort is kept visible there and summarised here. A source is
labelled read-directly only when primary text was read. Sampled/observed rules are
never presented as proved. Everything AI-written is tier D.

**Notes bundle used.** `~/workspace/user/files/`: G1E.md, G2.md, MS.md, LEMMA_F_NOTE.md,
PRIOR.md, ROUND23_LR_NOTES.md, ROW3_NOTE_FOR_OTHER_SESSION.md, RUN_1977.md, README.md,
E08_SELMER_NOTE.md, NOTE_4DEC_PART2.md, selmer_matrix_e08.py — all AI-written tier D,
unread by a person. The scripts the notes reference (selm.py, atoms.py, line_cert.py,
q2/q5/q6 suites, ROUND23 l1–l4 code, xchk.py, lemf_j.gp, etc.) were NOT uploaded;
only prose notes. The uploaded `selmer_matrix_e08.py` is byte-identical (md5 match)
to this session's own descent script — the other agent's programs were not included,
so no code-to-code cross-check of the two Selmer matrices was possible anywhere in
this work. The workspace copy of E08_SELMER_NOTE.md is OLDER than the round23 copy
(a pointer line to §2 was added there); do not treat it as current.

## 0. Per-barrier verdicts (one line each)

| Barrier | Verdict | Evidence status |
|---|---|---|
| A. Uniform closure of an infinite family (E_08) | **STILL BLOCKED** as an unconditional theorem; conditional p:2 statement **UNADJUDICATED** | Two independent Selmer constructions agree A is dead unconditionally within tested scope; the p:2 formula's proofs (§3/§4 of Part 2) were hostile-read only in part — containment proved, equalities conditional on an unproved size lemma, torsion pull-back unproved; the 23-row discrepancy CONFIRMS our script overcounts by 2 on some rows, so all prior dim numbers from that script are provisional (strand 1 unfinished, placeholders unfilled). |
| B. Close the census (hardening) | **PARTIALLY PUSHED** (corrections confirmed; second proofs still blocked) | All six hard rows already tier-D closed (hardening only, established). Row-3 curve correction confirmed exactly; row-1/row-2 models confirmed; but every second proof needs Magma and/or PARI, both absent; row-3 descent must be redone on the correct model. |
| C. Paucity bound (projection to P³) | **STILL BLOCKED — DROP/RESHAPE** | Salberger invalid as a citation for V; projection image is singular, the M3-12 removal list does not transfer to it, no singular determinant theorem exists. No concrete next computation closes C. |
| D. Finish genus 2 | **PARTIALLY PUSHED** (conceded against the prior "drop" verdict) | A tier-D written programme now exists (conditional d≥8 theorem, numerically corroborated 8–292 bound, degree-8 campaign at 34/81 by its own accounting), but no degree is fully closed, the 292 certificate is missing, Lemma CB needs rewriting, degrees 9–292 untouched; finishing genus 2 can never change the arithmetic (Faltings). |
| E. Automated sweep past the census | **NOT YET CHECKED** (strand unfinished) | No mini-sweep results were delivered. Prior status stands unchanged: the general-rank program and batch certificate generator do not exist; heights are floating-point, not interval. |
| F. Genuinely new idea | **PARTIALLY PUSHED** (isotrivial leg closed at tier D; rank leg open) | Elliptic isotrivial leg closed: 16 classes, 15 distinct non-constant j-functions (two independent computations agree). Generic ranks / Shioda–Tate over Q(r) uncomputed; genus-2 non-isotriviality now proved EXACTLY at specialisations by strand 1 (two methods), superseding the numeric-only label. No fibration/cover/Brauer leg survives. |

## 1. Pin, tag, and CI facts established

- `origin/main` HEAD is `d477b59`; no newer commit on remote main. Local checkout HEAD
  `44bf07b` is 5 commits behind the pin (verified by coordinator and strand 4).
- Tag **`v0.8.4` EXISTS**, lightweight (object type `commit`, no `^{}` peeled line),
  local and remote, pointing at `d477b59`. This supersedes the earlier "tagging pending"
  premise in the Dec 3 Selmer report. Whether Drew's go-ahead covered the tag is not
  established by git state. `release_0_8_4.sh` does NOT exist in the repo tree at the pin.
- CI, read directly signed-out (strand 4): **CI #112 Status Success**, 37m 4s, annotation
  "AUDIT OK: 2835 theorems (including auxiliary ones), standard axioms only";
  **research #16 Status Success**, 1h 36m 46s (manual trigger). **Job-level conclusion
  UNKNOWN**: per-job results/logs are behind sign-in and were not read; do not infer job
  success from duration or run-level Success. `lean-ci` has no run on `d477b59` by design.
- Fisher "34 of 34": **documented in-tree**, correcting the prior report's "no such text"
  clause — `scripts/g1_full/rerun_0_8_4/README.md:9` records it (tier-D rerun record,
  five Fisher curves only, `pari_bounds.py` not rerun, 512s vs 564s inconsistency inside
  that README). It says nothing about E_08 or E_τ1, and its CI job-level rerun on
  `d477b59` is still unverified.

## 2. The Selmer discrepancy — what was determined, what was not

Part 2 §2 alleges: on 297 comparable ratios, the other agent's full-descent bound and
our script's bound (S = dim Sel^φ + dim Sel^φ̂ − 2) agree on 274 and differ on 23,
where ours is exactly 2 higher and PARI `ellrank` agrees with the other agent on all 23.

**Determined (strand 1, written in its report §§0–1, 3, 5–7):**

- The identity `dim Sel² = dim Sel^φ + dim Sel^φ̂` FAILS in general; only `≤` holds.
  Strand 1's report states this as CONFIRMED and redefines its reported quantity as S,
  carrying the discrepancy explicitly: S can exceed dim Sel² by exactly 2. Our script
  never undercounted; its bound remains a valid (weaker) upper bound.
- The p:2 thin family was tested on 16 of the claimed 418 members (p ≤ 2903): all give
  S = 2, matrix dim 2. The remaining 402 were NOT tested. The forced-increase rule was
  tested on only 4 ratios (all S ∈ {4, 6}, ≥ 3, no counterexample); the 200-ratio sample
  did NOT complete. Both claims are supported, not established, by strand 1's runs.
- Degeneration conclusion survives in substance: matrix dims still vary inside every
  fixed residue class tested, so no residue class forces dim Sel² below the barrier.
  The thin p:2 family is the only conditional structure found.
- Part 2 §3 hostile read: local-image CONTAINMENT proved in every case (∞, p|mn, q|b
  including the q≡1 mod 4 step, p|m±n both residue classes, both 2-adic cases
  including the s=1/s=3 impossibility arguments; one harmless overstatement, "x≡1 mod 16"
  for s≥4, where only mod 8 follows). EQUALITY (W_p = claimed set) is CONDITIONAL in
  every case on ONE unproved size lemma: the asserted |E(Q_v)/2E(Q_v)| = |E(Q_v)[2]|
  values (4/8/2) are stated without proof and as stated are false at ∞ (2≠4) and at 2
  (8≠4); the correct statement needs the Tate/formal-group computation plus v(Δ) even
  and component-group checks at bad primes. The key lemma's statement is imprecise
  (wording gap, not mathematical). Torsion inclusion in every W_p was checked by strand 1.
- Part 2 §4 hostile read: counting CORRECT given the §3 equalities; p=3 edge case fine;
  β correctly absent. What remains assumed: (i) the §3 size lemma, (ii) the torsion
  pull-back assumption (E_08(Q) torsion pulls back to t=0,∞,±1 only) — UNPROVED, no
  proof in the repo at the pin or in the notes; the E_08 identification itself rests on
  a tier-D PARI `ellfromeqn` identification. The publishable conditional theorem, if
  both gaps close, is: given (i)+(ii), if p and p²+4 are prime and p²−4 has exactly
  one prime factor ≡1 mod 4 which is ≡5 mod 8, then dim Sel²(E_08)=2 and rank 0;
  infinitude needs Schinzel/Bunyakovsky.
- j-invariants: strand 1 computed all 16 elliptic classes exactly — 15 distinct
  j-functions, only E_08=E_LU shared; degrees match Part 2 §1 with E_a/E_b
  interchanged (naming convention; the SET {48/44, 48/40} agrees). Strand 3's
  independent SymPy computation agrees class by class (14/16 degree pairs exact,
  same E_a/E_b swap). Count discrepancy resolved: the other agent's "10 pair curves /
  4 j-classes" are the |T|=2 pieces only; Lemma F has 20 classes (16 elliptic + 4
  genus-2), 39 atoms; the "other ten classes" phrase is arithmetically loose (15 remain:
  11 elliptic + 4 genus-2).
- Genus-2 non-isotriviality: strand 1 proved it EXACTLY at two specialisations by TWO
  independent exact methods (F_p point counts differing at a good prime; exact
  Igusa–Clebsch invariants from transvectants, validated against scaling/Möbius laws).
  This supersedes Part 2's "numeric, one program" label; an exact rational-function
  Igusa check over Q(r) was not attempted and is not needed for the conclusion.

**NOT determined (strand 1 unfinished — stated plainly):**

- The detailed discrepancy numbers are `[PLACEHOLDER]`s in strand 1's report §0
  ("xchk2 numbers — fill from §4.1", "verdicts moved in NUMBER, not in substance:
  [PLACEHOLDER]"). The §4 that should contain the reimplementation comparison, the
  mechanism of the identity failure, the reconstructed 23 disagreements, and the
  corrected dims was NEVER WRITTEN (no §4 heading exists in the file).
- The (947,459) convention question is UNRESOLVED in writing: §0 asserts "the 11/11
  validation survives only under the corrected convention (§4.3)" but §4.3 does not
  exist. Whether the validation row validates E_08 or E_LU of (703,244), and whether
  the 11/11 claim survives under the corrected convention, was NOT established in
  any delivered text. Treat the prior report's 11/11 validation and its printed
  (947,459) instance as PROVISIONAL until strand 1 (or a successor) writes §4.
- Consequences: the prior report's degeneration-test dims, hard-row dims
  ((11165,7548) dim 6, (13899,1180) dim 3 — both S-values from our script), and the
  11/11 validation are all PROVISIONAL in number (not in the "A is dead" substance,
  which strand 1 re-confirmed with corrected bounds). Do not quote those dims as
  dim Sel² until the corrected comparison is written.

## 3. Strand summaries

### Strand 1 — Selmer / A + E (INCOMPLETE, file on disk with placeholders)

File: `strand1-selmer-A-E-d477b59.md` (592 lines as delivered). Completed parts:
methods/generalised descent, all-20-classes j computation (§2), p:2/forced-rule
samples (§3, partial), §3 hostile read (§5), §4 hostile read (§6), torsion pull-back
status (§7). Missing: §4 (discrepancy mechanism, xchk2 numbers, convention §4.3,
corrected dims), §8–§10 (the §10 version note is referenced in the header but the
section is absent), and the E mini-sweep results (no distribution table was delivered;
§3.3 is barrier-A context only). New scripts are listed in its §1.2; their md5s were
not captured by the coordinator — read §1.2 of the strand file for names/paths.
Environment note from the strand: `/tmp` is a 512 MB tmpfs shared with sibling
strands and was 94% full, so the full-tree archive was abandoned in favour of
`git show`/`git grep` reads — a further reason to treat unfilled numbers as unfilled.

### Strand 2 — G1E / G2 / D (COMPLETE)

File: `strand2-G1E-G2-D-d477b59.md` (335 lines). G1E route (a) avoids the degree
bound honestly as written; Lemma D degree premises (78/64/233/191) independently
verified from the pin tensors (NEW script, md5 `6ad4c463c746a8f470be88068612053f`;
tensor-file SHA matches G1E's quoted hash exactly). G1E closes genus 1 at tier D
only, conditionally (P1 cited + two missing computations); tier C blocked by
person-read alone; tier B blocked by the complete absence of Lean formalisation or
archived computation. The 1977-line run adds nothing on the evidence supplied (no
scripts/logs/certificates in bundle or repo; zero grep hits for all G1E/G2 script
names at the pin). G2: 292's sole source is G2 §6 (missing `q2/` scripts), absent
from the repo; forms match G1-B at γ=0, S1=0 table reproduced exactly, full table
numerically corroborated (NEW script, md5 `29be5d8c47dae53ada0a60bbf15e74c2`).
Degree ≥8 theorem sound-conditional; Lemma CB has a garbled dominance paragraph
(claims a 7-dim image for a map into C⁴ — underlying rank argument recoverable,
must be rewritten); K2/PL have unproved inputs (F4; Klein-parametrisation identity);
degree-6 eliminations unrunnable prose; degree 8 is 34/81 by the bundle's own
accounting with 47 open; degrees 9–292 untouched. Remark G dependence is exact as
to the G1-B input, assumed as to the genus-g generalisation of the Z/Z′ genus terms.
D verdict: PARTIALLY PUSHED (conceded against the prior "drop" verdict); finishing
genus 2 can never change the arithmetic — geometric completeness only.

### Strand 3 — PRIOR / MS / C + F (COMPLETE)

File: `strand3-prior-MS-C-F-d477b59.md` (669 lines) + NEW script
`strand3-j-invariants.py` (md5 `c47e947d8797f3c34785d909ff9651ed`, exit 0, 16/16
non-constant). Auel–Singer confirmed read-directly (Thms 1–3, π degree 64, X→P²
degree 256, Props 3.1/3.3; §§4–5/App. A not read). Salberger invalid as a citation
for V (hypotheses fail; second formula term unverified). Harari primary unread;
Br(U) "dead" unverified here. Loughran–Smeets Thm 1.2 verified via two agreeing
extracts (not a full primary read). Stoll–Testa Question 7.5 numbering unverified.
DGH uniform Mordell is rank-dependent (#C(F) ≤ c₁+ρ) — rank-free citation would be
a misstatement. PRIOR B.3 ("two open census rows") is STALE (predates the six-rows
correction). MS L5 proved at tier D (algebra checked; distinct from repo LL5);
sieve bound proved-given the second-hand sieve citation; Theorem D proved-given-X
(X = Δ=1/2 fibre analysis + LS hypotheses, unverified; distinct from repo Theorem D);
pairing conjecture OPEN. F: elliptic isotrivial leg closed at tier D (exact j-table
in the strand report §3.4, full factored forms); Φ₂(j(E_04),j(E_L4))=0 computed
(isogeny not constructed); generic ranks/Shioda–Tate NOT computed (no PARI/Sage/
Magma); genus-2 non-isotriviality numeric-only in Part 2 (superseded by strand 1's
exact specialisation proof, §2 above). C: DROP/RESHAPE — projection image singular,
removal list does not transfer, no singular determinant theorem; no concrete next
computation closes C.

### Strand 4 — Rows / hardening + CI (COMPLETE)

File: `strand4-rows-CI-d477b59.md` (688 lines) + NEW scripts `strand4-row3-check.py`
(md5 `09b2e570b742c58d3b213fde09af99f2`, 44 checks, 0 failures) and
`strand4-row2-j.py` (md5 `e6cf478366aab8d5b3c8a3acfba4d755`). Row-3 factor-2
correction CONFIRMED exactly (F₀·F_L·F₄=(2h)²·G; ROUND23's f=2G is the twist by 2);
sharper: the printed point list (t=0,±1, two points at infinity) belongs to the
correct curve G, not to f (f has no rational point at infinity; t=m/n is a point
of f only); lift condition CONFIRMED (only class (2,1,2), t=±1, lifts); bad primes
CONFIRMED; ROUND23 row-3 descent must be redone on G. Row-1 E_08 model/bad primes
CONFIRMED, torsion Z/4×Z/2 UNVERIFIED, rank≤2 doc-only, rank 0-or-2 open (second
proof). Row-2 E_τ1 models CONFIRMED identical (shift PLUS scale, equal j);
4-descent bound 3 doc-only; rank≤1 MAGMA-ONLY/unverified-here; Q(i) "two covers"
claim absent from tree. Hard-rows reconciliation CONFIRMED with corrections:
prior report's `routes_open.jsonl:341–355` citation is partner (15079,12719) data,
not row 3; `verify_eq.py` lives in `x9_plain_descent_routes/`, not
`scripts/second_descent/`; coefficient 193182201 occurs in NO file at the pin.
CI/tag as in §1 above. Most consequential missing item: a non-Magma rank-≤1
certificate for E_τ1.

## 4. Concessions / overturns recorded in this work

1. Prior "no v0.8.4 tag" premise — SUPERSEDED: the tag exists (lightweight, at d477b59).
2. Prior "no '34 of 34' text in-tree" clause — WRONG: documented at
   `scripts/g1_full/rerun_0_8_4/README.md:9` (strand 4).
3. Prior D verdict ("drop", "no genus-2 classification in any degree") — PARTLY
   OVERTURNED: a tier-D written programme exists in the bundle (strand 2, conceded).
4. Prior Selmer report's identity `dim Sel² = dim Sel^φ + dim Sel^φ̂` — FAILS in
   general; only ≤ holds (strand 1, confirmed in direction; numbers pending §4).
5. Prior "Br(U) still open" leg in the form stated — already conceded in the Dec 3
   Selmer report (finite-subgroup support via Harari's formal lemma, secondary
   reading); strand 3 did NOT verify Harari and leaves the full "dead" claim open.
   Do not quote either side as settled beyond those labels.

## 5. What remains blocked / unfinished (complete list)

**Strand 1 (unfinished):** §4 discrepancy write-up (mechanism, xchk2 numbers on a
large sample, reconstructed 23 disagreements, corrected dims for the degeneration
test and hard rows, (947,459) convention analysis, 11/11 re-validation); completion
of the p:2 sample (402/418 untested) and forced-rule sample (196/200 untested);
the E mini-sweep (m≤1000 distribution — no results delivered); §§8–10 (including
the E08-note version note); proof of the §3 size lemma; proof of the torsion
pull-back assumption; Selmer degeneration tests for the other genus-1 classes
beyond E_08 (not delivered); exact Igusa check over Q(r) (attempted, not needed
per strand 1 — specialisation proof suffices).

**Strand 2:** all missing scripts/outputs (§0 master list: line_cert.py, generic_cert.py,
special_lines.py, p6_sage.py, certs/gen_spec outputs, REFG1E report; q1/q2/q3/q4/q5/q6
suites); Magma/Singular/Sage/PARI toolchains; person read of G1E §§3/5.2/5.4/6 and
G2 §§9–10 (rewrite Lemma CB, prove F4, derive §6 genus-term generalisation, read
Miyaoka Remark G on the printed page); 292 exact certificate; degree-8 finish
(exact-Q reruns, knet8 completion, config #34, audited configs2 enumeration);
degrees 9–292 (no elimination argument exists).

**Strand 3:** Harari primary text (paywalled/unread) + Br(U) finiteness/approximation
step; Stoll–Testa §7 primary read; Δ=1/2 fibre analysis + LS hypotheses + person
read of MS §8; primary reads of the sieve bound and Rabern/Woll; generic ranks /
Shioda–Tate (needs PARI/Sage/Magma + unuploaded atoms.py/jexc.py/twist04.py/lemf_j.gp);
E_a/E_b label convention (needs atoms.py); workspace E08-note version currency.

**Strand 4:** Magma (licence decision; calculator unreachable Dec 4) — row-1 decision,
row-2 rank≤1 (only certifier), row-3 rank bound/Chabauty; PARI/cypari2/Sage/Lean
toolchains absent here; ROUND23 l1–l4 code/outputs and ms_14.m never delivered;
row-3 redo on correct model G; row-2 second rank certificate (most consequential);
CI job-level detail (logged-in read of CI #112 needed).

**Cross-cutting:** every notes-bundle claim resting on unuploaded scripts/outputs
remains doc-only; no person has read any of the notes, the strand reports, or this
synthesis; the 11 dead routes from the wall doc were not re-proposed as fresh ideas
and remain dead on the evidence stated there and in the blockers report.

## 6. Files written and verified on disk

- This synthesis: `~/workspace/mssq3-v6-claims/reviews/past-the-wall-pushthrough-d477b59.md`
- Proposed wall-doc update: `~/workspace/mssq3-v6-claims/reviews/past-the-wall-doc-update-20261203.md`
- Strand 1: `~/workspace/mssq3-v6-claims/reviews/strand1-selmer-A-E-d477b59.md` (INCOMPLETE — placeholders, missing §4)
- Strand 2: `~/workspace/mssq3-v6-claims/reviews/strand2-G1E-G2-D-d477b59.md`, `strand2-lemmaD-check.py`, `strand2-genus2-bound-check.py`
- Strand 3: `~/workspace/mssq3-v6-claims/reviews/strand3-prior-MS-C-F-d477b59.md`, `strand3-j-invariants.py`
- Strand 4: `~/workspace/mssq3-v6-claims/reviews/strand4-rows-CI-d477b59.md`, `strand4-row3-check.py`, `strand4-row2-j.py`
- Prior: `~/workspace/mssq3-v6-claims/reviews/selmer-matrix-and-checks-d477b59.md`, `selmer_matrix_e08.py`
- Wall doc originals (NOT edited): `~/workspace/user/files/Magic_squares_of_squares_past_the_wall-d366f7ce.md`, `~/workspace/user/files/Magic_squares_of_squares_past_the_wall.md`

## SUPPLEMENT — Strand 1 completed after the wrap-up draft (read first)

Strand 1's report is now COMPLETE: 984 lines, §§0–11, no placeholders
(`strand1-selmer-A-E-d477b59.md`, finished Dec 4, 2026, 04:33 UTC, after this
synthesis was drafted under the wrap-up instruction). The PARTIAL label and the
§2 "NOT determined" block below are SUPERSEDED by this supplement wherever they
conflict. The strand-1 file as read at wrap-up time (592 lines, missing §4) is
not the current file.

### Discrepancy — DETERMINED

Yes, our script's identity dim Sel² = dim Sel^φ + dim Sel^φ̂ FAILS in general;
only ≤ holds. Mechanism (strand 1, §4): the script adds dimensions of two
independent descents while Sel² is cut out by JOINT local conditions; a pair of
φ/φ̂ classes need not lift to a Sel² class. The lifting obstruction is a dual
pair of ≤1-dimensional end terms, so observed drops are always exactly 2.
Independent reconstruction: 60 random rows, exactly one differs —
(1609,334): S=4, matrix bound=2, Sel^φ̂={±1}. S1 sample: 36/36 agree. Hard rows
are IDENTICAL under the corrected matrix bound: (11165,7548)=6,
(13899,1180)=3 — no hard-row verdict moves. The precise selector for which rows
drop was NOT determined (a −AC-generator guess was tested and refuted). S
remains a valid but weaker upper bound; the matrix bound is the one to quote.

### Convention / 11/11 — DETERMINED (relabelled)

The both-odd convention swap is VERIFIED numerically: our E_08(947,459) is the
other agent's E_LU(703,244), dims 3↔4 swap consistently; same at
(5543,953)↔(3248,2295). The 11/11 validation survives ONLY as a relabelled
claim (it validates the E_LU-model computation under our convention, not
E_08 as labelled). Quote the printed (947,459) instance only with the
convention stated.

### Other strand-1 completions

- **Other classes (task c):** E_0L degenerates below multiplicity 4 on 6/8
  ratios tested; E_04/E_L4/E′ below multiplicity 2 at scattered ratios; the
  other 7 classes show no degeneration on 8 ratios. (Small samples; see strand
  report for ratios and scope.)
- **Barrier E sweep:** m≤40 COMPLETE (331 ratios; S distribution 2/3/4/5/6 =
  69/142/88/29/3); random m≤1000 PARTIAL (21/30). No hit. No rational-point
  search was run (Selmer dimensions only); no rational point was found.
- **§3/§4 proof verdicts:** §3 containment PROVED in every case; equality
  CONDITIONAL on the single unproved size lemma in every case except ∞
  (proved directly). Key-lemma statement imprecise (wording gap). §4 counting
  CORRECT given §3 equalities (symbols, β-absence, k≥1/k=0 split, p=3 edge
  case, "2-adic automatic" all correct); the boxed "unconditional" statement
  is NOT unconditional as stated — the minimal publishable theorem must assume
  the size lemma + torsion pull-back; Schinzel/Bunyakovsky only for infinitude.
  Torsion pull-back assumption: UNPROVED anywhere in repo/notes.
- **Φ₂ claim:** strand 1 did NOT verify Φ₂(j(E_04),j(E_L4))=0 (its recalled
  polynomial failed CM sanity checks and was discarded). Strand 3's independent
  Φ₂ computation stands on its own; strand 1 neither confirms nor refutes it.
- **Mid-strand fixes (reported honestly):** an E_04 model error and a
  negative-discriminant crash were found and fixed mid-strand; j-checks all
  pass and the regression row is unchanged. Two jobs were killed by
  quartic_local memory blow-up (OOM) — the reason the thin-family (16/418)
  and forced-rule (4/200) samples did not complete.
- **Scripts (NEW, md5s in strand report §1.2):** strand1-descent.py,
  strand1-b.py, strand1-a.py, strand1-a2.py, strand1-xchk2.py,
  strand1-xchk3.py, strand1-c.py, strand1-e.py, strand1-igusa.py,
  strand1-igusa-glcheck.py, strand1-torsion-check.py.

### Updated blocked list (strand 1)

Other agent's programs never uploaded (no code-to-code check anywhere);
PARI/Sage/Magma absent (its PARI agreements quoted, not re-run); §3 size lemma,
torsion pull-back, and drop selector unproved/undetermined; thin-family and
forced-rule samples partial (OOM); E sweep partial above m≤40. The §2
"provisional" caveat on S-derived dims is now RESOLVED as above: S1 and
hard-row numbers are unchanged under the corrected bound; only the 11/11
labelling moves (relabelled, see above).
