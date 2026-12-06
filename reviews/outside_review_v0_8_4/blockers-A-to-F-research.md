# Blockers A–F: synthesis / speculation-check

**Written by an AI model. Not read by a person. Tier D throughout** (repository
`LEDGER.md` tier language: tier D = AI-written proof or computation that no
person has reviewed).

**Pin for all repo facts: `0f3cc52ce8ebd739d6725d75904b8b6d2a2814a5`
(Release 0.8.3).** The local checkout `~/workspace/mssq3-v6-claims` was left
at `44bf07b`, clean, and was not changed. Nothing was pushed, committed,
emailed, or messaged in producing this report.

**Status of the wall document's newer claims.** The wall document
(`~/workspace/user/files/Magic_squares_of_squares_past_the_wall.md`, 4 Dec 2026,
AI conductor, tier D throughout, not read by a person) describes work newer
than this pin — including a claimed Release 0.8.4 and unreleased rounds 19–23 /
long-runner work. Those claims are treated here as **conductor-reported, not
repo-verified**. None of them is imported into any pin verdict below. Where
this report says "doc-only", it means: present in the wall document (or in the
strand reports as conductor-reported) and **not found in the repo at the pin**.
See Appendix A for the 0.8.4 / pin-moved status and the unreleased-notes
status.

**Evidence base.** This synthesis takes as given, without further verification,
the findings of two strands: (1) repo-grounding at the pin, (2) literature.
It adds no new repo inspection and no new literature reading. The formal-proof
evidence-check skill (`~/workspace/custom-skills/formal_proof_evidence_check/SKILL.md`)
is enforced: claims are sorted kernel-checked / computed / prose-only; counts
are quoted only from source at the pin (or flagged as synthesis-carried where
they could not be recounted); literature is labelled read-directly only where
the literature strand actually read primary text, and the literature strand's
labelling is preserved — second-hand claims are **not** upgraded. No new
mathematics is presented as proved anywhere in this report. Every
SPECULATIVE passage is fenced as such.

**The M3-12 rational-curves paper is tier C, NOT Lean-checked
(aiXiv:2612.00004).** It is never conflated with Lean results in this report.
At the pin, Lean holds identities and finite facts only for M3-12, not the
theorem (see the deep-dive synthesis, §5).

**Pin verification (strand 1, taken as given).** Pin re-verified via
`ls-remote` (v0.8.3 tag = pin). Audit line re-read verbatim at the pin,
`scripts/audit_line.txt`: "AUDIT OK: 2835 theorems (including auxiliary ones),
standard axioms only". `MANIFEST.sha256`: 5003 lines. "Declared 1543" could
**not** be independently recounted — treat as synthesis-carried (deep-dive
synthesis, §2, which recounts the same audit line and manifest). Deep-dive
rating at the pin: **6/10**, unchanged from Run 16 (deep-dive synthesis, §9);
no first-hand kernel verification was completed in that review either.

## 1. Verdict on the wall document's ranking — overturned in part

The document ranks: **A first, then C (cheap), then D if G2 ends with a clear
path; B and E engineering; F one bounded pass at most.**

That ranking does **not** survive the combined evidence. The single most
important correction, from the literature strand, is that the document
**understates both A and C difficulty by presenting distributional / citation
results as uniform / applicable**, while the geometric half is **more**
relevant to C than the document claims — but in a different form than the
document states (rational curves in the projection embedding, not the G2
genus-2 list).

| Document claim | Verdict from combined evidence |
|---|---|
| A: "Medium: a uniform 2-descent on the explicit forms" | **Overturned as stated.** No known result gives a uniform theorem of the described kind; the closest literature is distributional (Smith, Kane) or exact only for bounded ω (congruent-number case). A uniform *computation* (explicit Selmer matrix) is plausible and is the correct reframing; a uniform *theorem* closing all members of a residue-class subfamily by fixed local conditions is implausible as stated. A stays first, but reframed — see §3. |
| C: "Low (a citation plus G2's output); cheap" | **Overturned.** No ready-made determinant theorem applies to this surface as stated (singular image, wrong ambient space, wrong removal list). C is a novel application needing new geometric work, not a citation. C is demoted from "cheap second" — see §5. |
| D: "Medium; G2 is on degree 8", and D as the supplier of C's curve list | **Overturned on both counts.** No genus-2 classification in any degree exists at the pin; the 8–292 range, Theorem 9.6, and the conic-route kill are all doc-only. And C does **not** need D's list at all (see §5). D's payoff is also lower than stated: genus ≥ 2 curves hold finitely many points anyway, so finishing D alone changes no arithmetic. D is demoted — see §6. |
| B and E: "engineering" | **Partly overturned.** B is bounded engineering *plus* hard mathematics at two of its rows (analytic infeasibility at conductor ~3.8e19; descent-only at ~6e53; no general-rank program). E is not executable as stated: the general-rank program and the batch rank-certificate generator do not exist at the pin. Both are promoted above C and D on expected value because they are concrete, measurable, and (for E) the only route that could produce an actual square — see §§4, 7. |
| F: "one bounded pass at most" | **Partly overturned.** Two F legs are dead by theorem (étale/maps from Ṽ itself; direct Lawrence–Venkatesh) and need no pass at all. Three legs are open but unconstructed (ramified-cover fibration, transcendental Brauer on the open part U, orbifold Mordell — conjectural). The document's obstructions are *weaker* than stated for Br(U): degenerate points do not exclude a Brauer obstruction on U. And F's one finite computation (Q2: Shioda–Tate / j(t)) is cheap and should be done first, alongside A's first step — it does not justify promoting all of F. F as a breakthrough programme stays last — see §8. |

**Recommended order (expected value = payoff × feasibility, discounted by
cost): 1. A (reframed) — 2. B — 3. E — 4. C — 5. D — 6. F.** Full
justification in §9. The one exception to the order: F's Q2 finite computation
is executed *first*, jointly with A's first step, because it is the cheapest
opening move overall and feeds A. That does not promote F as a whole.

## 2. Success criteria Q1–Q4 (from the wall document, corrected where evidence requires)

- **Q1 — Uniform Selmer (target A).** For a Lemma F quotient (start with
  E_08 = Jac(y² = F₀F₈) and E_0L), express its 2-isogeny Selmer groups
  through the prime factors of the forms in (m, n); find congruence or
  factorisation conditions under which the Selmer rank is provably below the
  number of maps for every member. **Counts as met:** a theorem closing an
  infinite, explicitly described set of edge ratios, with a check against the
  census rows it covers. A distributional statement, a bounded-ω statement, or
  a per-ratio computation does **not** meet Q1.
- **Q2 — Generic structure (target F, one pass).** Compute the Mordell–Weil
  ranks over ℚ(t) of the Lemma F elliptic surfaces (Shioda–Tate), and look
  for an isotrivial or constant piece, or a cover of Ṽ fibred over a curve of
  genus ≥ 2. **Counts as met:** such a structure exhibited, or a short proof
  that none exists. A generic-rank computation alone, without the
  isotrivial/constant-piece analysis, is progress toward Q2, not Q2 met.
- **Q3 — Paucity (target C). CORRECTED.** The document states Q3 as
  "Salberger's determinant method to V (degree 64), with the curves G1E and G2
  identify." That curve list is **wrong** per the literature strand: what a
  determinant bound in a chosen projection embedding needs is a complete
  classification of **rational curves (genus 0) — and, for uniformity,
  genus-1 curves — in that projection embedding**, not G2's genus-2 list
  (degrees 8–292 are irrelevant to the B^{3/8} exponent; genus ≥ 2 curves need
  no removal). **Counts as met:** an explicit unconditional bound on genuine
  squares of height ≤ B, with the projection/embedding, height comparison,
  singular-image determinant argument, rational-curve classification in that
  embedding, and exceptional-locus handling all in place, plus a prior-art
  check. A dimension-growth bound B^{2+ε} alone does **not** meet Q3.
- **Q4 — Counterexample watch.** Any genuine rational point found anywhere is
  checked exactly and reported first, before anything else. **Counts as met**
  only by an exactly verified genuine point (or, negatively, by the absence of
  one after a stated search — which is not a theorem). Q4 is a standing rule
  for every target, not a target of its own.

---

## 3. Target A — Uniform closure of an infinite family of ratios

**Document rating: Medium. Re-rated: LOW as stated; MEDIUM-LOW reframed as an
explicit uniform 2-descent computation. Disagree with the document's rating
and mechanism.**

### 3.1 Repo state at the pin

- The forms exist: `docs/G1_FULL_SYSTEM.md:45` (F0, F8, F4, L, U),
  `docs/FOUR_POINTS.md:11` (G4, GL = 4L, GU = 4U), Lean
  `MagicSquareOfSquares/G1Full.lean:9`; symmetries t ↦ −t, 1/t are in Lean.
- **No statement named "Lemma F" exists at the pin.** Closest: 12 elliptic
  quotients (`docs/G1_FULL_SYSTEM.md:196`); the multiplicity table at
  `docs/G1_FULL_SYSTEM.md:223-231` is **1/2/2/2/4** (E04 ×2, D1 ×2, E0L ×4,
  etc.), **not** the document's 4/2/2/1/1, and is in the older 12-quotient
  language. The document's "20 isogeny classes with multiplicities
  4/2/2/1/1" is doc-only at the pin.
- "20 isogeny classes", "number of maps", and "Selmer rank below number of
  maps forced by local conditions": **not found at the pin.**
- Genus-3 split exists as a symbolic computation, tier D:
  `experiments/genus3/genus3_split.py:2-7` (y² = F0·F8·L·U splits into 3
  elliptic curves).
- Generic ranks exist as notes, with no uniform Selmer theorem drawn:
  `experiments/research-pairing/xexc_curves/EMIX_RANK.md:17-24` (E_mix rank 1
  over ℚ(x), 3 over ℚ(y); generic rank exactly N−1, "no slack").
- 2-Selmer computation is **per-ratio only**: `scripts/second_descent/indep_rank.py`,
  `census_second_program/descent2.py`, `scripts/g1_full/rank_second.py`
  (Cassels–Tate), Fisher Theta4 `scripts/g1_full/rank_fisher_theta4_gen.py:1-14`
  (five named curves only, tier C, E-branch untested).
- Uniform rank theorems in `docs/UNIFORM_RANK.md` are **lower** bounds
  (rank ≥ 1 / ≥ 2 from a forced point) — the opposite direction from A.
- The congruent-number analogy is **not found at the pin as a worked analogy.**
- Evidence tier at the pin: forms and symmetries are computed/Lean source;
  Lemma F, the 20-class table, and any uniform Selmer statement are
  **prose-only / absent**. A cannot start from the pin alone: it needs the
  unreleased `ms/MS.md` + `ms/LEMMA_F_NOTE.md` (see Appendix A), or a
  re-derivation of Lemma F from the 12-quotient machinery.

### 3.2 Literature

- **Heath-Brown (1994), congruent-number 2-Selmer distribution: second-hand**
  (via Smith introduction / Kane slides). **Kane (2013, ANT 7): second-hand
  for the full theorem** (abstract + introduction + Lemma 1 / Theorem 2 read
  as extracts): for E with full rational 2-torsion and no rational cyclic
  subgroup of order 4, twists E_b have a *distributional* result — moments
  converge to the α_d distribution, α₀ = α₁ = 0; most twists have small
  Selmer, but a positive proportion have any larger rank as ω(b) → ∞.
- **Smith (2017, arXiv:1702.02325): second-hand** (abstract + introduction):
  2^∞-Selmer corank 0 for 50%, 1 for 50% in the limit, among twists.
  **Smith (2025): second-hand** (abstract + Theorem 1.1): removes technical
  conditions for arbitrary E/ℚ — but bounds 2^∞-Selmer *corank*, not MW rank
  (equality needs Sha/BSD control).
- Heath-Brown congruent case: minimal 2-Selmer rank 2 attained ≈ 41.9% in the
  limit (Smith introduction, second-hand) — **58% have larger rank even in
  the best family**.
- **Bhargava–Shankar (Ann. Math. 181): second-hand** (abstract + Theorem 1.1):
  average |Sel₂| = 3 over *all* curves by height — nothing about a thin
  subfamily.
- **Chan–Hanselman–Li (2018): second-hand** (abstract only): in the (2,8)-torsion
  family the average 2-Selmer size → ∞ — a caution against thin-family optimism.
- **Congruent-number analogy: inexact, and the inexactness is decisive.**
  Exact all-members forcing exists *only* for bounded ω (1–2 primes), where
  descent reduces to finitely many Legendre/quartic conditions. For unbounded
  ω the situation is distributional: the Selmer dimension comes from an
  n×n Legendre matrix over prime divisors; fixing residue classes fixes
  diagonal data, not the off-diagonal matrix; no finite congruence conditions
  force a small kernel for all n. Smith/Kane show random-matrix behaviour.
- **Gaps to the target (literature strand):** (1) this is not a quadratic-twist
  family of a fixed curve — Lemma F quotients have coefficients polynomial in
  (m, n), the base curve varies, bad primes vary; Smith/Kane are inapplicable
  even distributionally. (2) The family is thin in a strong sense (m²+n²
  prime, density zero, count ≍ X²/log X upper bound). (3) Full 2-torsion helps
  distributions, not uniform bounds. (4) Other forms have unboundedly many
  prime factors even given m²+n² prime; the Selmer matrix grows with ω;
  residue classes do not control those prime divisors. (5) Terminology needs
  definition: "2-Selmer rank below number of maps" — full 2-torsion implies
  dim Sel₂ ≥ 2 always; the congruent minimal value 2 *is* rank 0; for the
  one-map E_08, closing needs rank 0, i.e. Selmer dimension exactly 2, which
  happens only ≈ 42% of the time even in the best residue classes.
- Rescues named by the literature strand (not established results): (i) a
  subfamily where the Selmer matrix provably degenerates algebraically (then
  infinitude becomes a hard prime-value / S-unit problem); (ii) 2^∞-descent +
  root-number/parity killing rank without killing Selmer (needs Sha control);
  (iii) Heegner/CM input proving existence of points (wrong direction for
  closure). Keep A as the top direction — it is the only target closing
  infinitely many ratios — but reframed: literature gives distributional +
  bounded-ω exact descents, and nothing in between.

### 3.3 Minimal concrete next experiment / theorem

**Write the explicit φ-descent for E_08 = Jac(y² = F₀F₈) over ℚ(m, n)
generically.** Input: the explicit forms F₀, F₈ from
`docs/G1_FULL_SYSTEM.md:45` and the partner/mirror identities at the pin.
Output that counts as progress: Sel^φ and Sel^φ̂ written as subgroups of
ℚ×/ℚ×² cut out by squareclasses of prime divisors of F₀, F₈ and the
discriminant, with local conditions at 2 and at form primes, and the Selmer
dimension expressed as **2 + rank of an explicit Legendre-symbol matrix
M(m, n) over prime divisors of form values**. Until M is written down, A has
no precise content beyond analogy. Where it would live: a new note/script
under `experiments/` (no existing file computes this generically; the
per-ratio scripts in §3.1 do not generalise without this step). This is a
paper computation, not a Magma run.

### 3.4 First three actions, in order

1. Obtain or re-derive Lemma F in usable form: request `ms/MS.md` +
   `ms/LEMMA_F_NOTE.md` from the conductor's workspace (Appendix A), or
   re-derive the E_08 / E_0L models from the 12-quotient table at
   `docs/G1_FULL_SYSTEM.md:196,223-231`. Do not proceed on the 4/2/2/1/1
   table until its source is in hand — it contradicts the pin's table.
2. Write M(m, n) explicitly for E_08 as in §3.3, for generic (m, n) with
   m²+n² prime, and check it against at least the per-ratio descents already
   in the repo (consistency, not proof).
3. Inspect M(m, n) for algebraic degeneration: is there a residue/factorisation
   condition under which rank M is provably bounded for all members? If yes,
   state the subfamily and the Q1 theorem precisely; if no degeneration is
   visible, report that A-as-stated is dead and re-scope to rescue (i)/(ii).

### 3.5 Cheapest falsifier

The M(m, n) write-down itself. If the matrix is an ordinary Legendre matrix
whose size grows with ω of the form values and whose off-diagonal entries are
not controlled by the imposed residue/factorisation conditions, then no fixed
local conditions force Selmer dimension 2 for all members, and A as stated in
the wall document is falsified in one computation — no Magma, no large search,
no new code required.

### 3.6 Dependencies

A depends on Lemma F / Lemma P material that is **not at the pin** (Appendix
A). It does not depend on B, C, D, or E. It is informed, but not gated, by
Q2 (generic ranks / isotrivial piece, §8): a constant piece with rank 0 would
make the generic picture DM-friendly, but does not by itself close any ratio.

### 3.7 SPECULATIVE — new angle (fenced; not proved, not literature)

> **SPECULATIVE.** Use the Gaussian-prime structure of the condition m²+n²
> prime: work in ℤ[i], where m²+n² prime means m+ni is (up to unit) a Gaussian
> prime, and ask whether quartic reciprocity in ℤ[i] forces the
> off-diagonal Legendre entries of M(m, n) into a pattern determined by
> (m, n) mod a fixed modulus in ℤ[i] — i.e. whether the "diagonal-only"
> obstruction in §3.2 dissolves when the Legendre matrix is lifted to
> quartic symbols. No evidence for this is in the repo or in the literature
> strand's findings; it is a guess about where an algebraic degeneration, if
> one exists, would have to live, since ordinary Legendre symbols over ℚ do
> not control it. Test: compute M(m, n) for a sample of prime m²+n² ratios
> and check whether quartic-symbol data predicts rank M better than
> Legendre-symbol data. A negative test kills this angle cheaply.

---

## 4. Target B — Close the census (the open / hard rows)

**Document rating: Low to medium, given full Magma, for "the 2 open rows".
Re-rated: LOW-MEDIUM overall, with sharp per-row splits. Broadly agree on the
rating, disagree on the scope: at the pin all six hard rows are OPEN, not two.**

### 4.1 Repo state at the pin — pin state vs doc state kept separate

**Pin state (strand 1, taken as given).** Extended census verified at the pin:
`experiments/census-extended/` (`README.md`, `build_table.py` 519 lines,
`CENSUS_EXTENDED.tsv` 21,600 lines = 21,598 rows), scope
`build_table.py:23-27` (20,682 ratios 1000 < m ≤ 11000 + 916 degenerate-type
11000 < m ≤ 14000). **All six hard rows are OPEN** (step "open", label OPEN)
in the committed table. The pin adds an "another closure" column
(`build_table.py:39-52`, OTHER_CLOSURES):

- (11165, 7548): X9 case-split at partner (18713, 3617), rank 0 by Magma
  MordellWeilShaInformation + Cassels–Tate, step 3 one program, step 8
  `verify_eq.py` only.
- (12204, 9853): X9 at (22057, 2351), TwoPowerIsogenyDescentRankBound 0.
- (13899, 1180): X9 at (15079, 12719), #TwoSelmerGroup = #E[2] or TPID 0.

Review verdict `experiments/census-extended/README.md:9` +
`reviews/review_refx9k.md:167`: three G3 closures "hold with gaps (tier D)".
The document's "4 of 6 closed, 2 open" is **contradicted at the pin and
doc-only**: the mirror lemma, interval height bounds for (12201, 7360) /
(13348, 3795), and E_τ₁ do **not** occur at the pin.

**Doc state (conductor-reported, not repo-verified).** The document claims the
other four hard rows closed — (12703, 2767) by the mirror lemma; (12201, 7360)
and (13348, 3795) by two-map Demjanenko–Manin with exact interval height
bounds; (12204, 9853) "as above" (conditional on rank E_τ₁ ≤ 1). Note the
document's own tension: it counts (12204, 9853) among the closed four while
its row for that ratio says the closure is conditional on rank ≤ 1 with only
Magma's `TwoPowerIsogenyDescentRankBound` giving 1. Treat all four closures,
and the "2 open" count, as unverified newer work (rounds 19–23 / long runner)
until the round-23 bundle is supplied (Appendix A).

**Condition counts.** The document's "188 rows keep a condition" is only the
≤ 9000 block; the total is **285** (`census_extended.txt:43`). "17,636
off-locus rows" checks arithmetically (11,712 + 5,924).

**Per-row doc claims — all doc-only at the pin:**

- (11165, 7548): E_08 rank 0-or-2 / Cassels–Tate / root number / conductor
  ~3.8e19 / 2-cover search to 1e6 — not found at the pin.
- (13899, 1180): the sextic
  y² = (t²+1)(1392400t²+193182201)(194574601t²−65603280t+194574601) — not
  found as stated (only partial coefficient corroboration in
  `routes_open.jsonl:341-355` and `indep_b.jsonl:52-53`; sextic / involution /
  point-list / lifting unverified; the factor-2 twist warning is itself
  doc-only).
- (12204, 9853): conditional on rank E_τ₁ ≤ 1 — not found at the pin and **in
  tension** with the pin record
  (`experiments/conductor-t11/t11_theta_Sigp_12204_9853.txt:1-15`: Sig+ bound
  3, Theta4 unfinished, 289/364-digit cofactors unfactored; no E_τ₁, no bound
  1, no conductor figure).

**Certificate formats for the 192 (three tier-B bundles, second-programmed in
run 18; deep-dive synthesis §6):** (1) 60 rank-0-by-ellrank: Magma transcript
(MWSI [0,0] after Cassels–Tate, 46 pairs, or TPID = 0, 14 pairs) + exact
L(E,1) > 0 record (`rank0_lvalue.jsonl`, `lball_exact.py`, modularity +
Kolyvagin) for 36 isogeny classes + torsion step (`rank0_torsion.py`);
the checker verifies transcripts against rebuilt models, does **not** re-run
Magma/PARI/Sage; 16 negative tests refused. (2) 94 + 18 DM closures: Magma rank
bound 1 (TPID), generator, Saturation at primes ≤ 50, 13 curves
MordellWeilGroup with both proof flags; DM listings/heights **not** certified
by the second program (floating-point heights ×1.02+2,
`docs/G1_FULL_SYSTEM.md:368` item 5); 2 four-point closures add rank bound 3 +
height-pairing / regulator / saturation ≤ 50. (3) 18 L-value closures
(`census_lvalue_exact.py` + torsion). **No batch rank-certificate generator
exists.** Magma limits in-tree: 60s + 50,000 chars/request
(`census-extended/README.md:22`); genus-2 RankBound hit limits on 20/23 curves
(`docs/G1_FULL_SYSTEM.md:358`, `magma_g2.py:3,20`); class-group proof full 60s
on 12 curves; Saturation unbounded/unfinished; MordellWeilGroup finished 3/46
DM curves; lease discipline `magma_lease.py`, 11 requests broke spacing; HTTP
504s; 62/216 x9k requests never sent.

**Repo-only feasibility per row:**

- (11165, 7548): 4-/8-descent — **no program in-tree**; L-value machinery
  exists but ran ~11h at conductors ≤ 1.7e14 for 36 classes (no feasibility
  estimate at 3.8e19 in-tree); Theta4 code is for **one** rational 2-torsion
  point, E-branch untested — full-2-torsion extension is new code; if the
  rank is 2, no general-rank DM program exists.
- (13899, 1180): Richelot descent **exists** and fits the sextic shape
  (`experiments/roadmap-h/h6/h6_richelot.py:1-15`, exact Selmer dimensions via
  local-duality product formula) but only ran for (627, 364)/(991, 263) with
  best bounds 6–9, needs PARI + an `h6_split` input file absent for this
  ratio; Magma RankBound only as calculator requests; Chabauty–Coleman + MW
  sieve: **no program** for this curve (only X7 genus 5–6 Coleman work +
  H-curve mention); quadratic Chabauty / RM: **no code, no RM check.**

### 4.2 Literature (brief; labels preserved)

- **Kolyvagin + L(E,1) ≠ 0 ⇒ rank 0: second-hand** (paper not read). The
  computation at N ≈ 3.8e19 needs ≍ √N ≈ 6.2e9 coefficients (document
  arithmetic correct: √3.8e19 ≈ 6.2e9), ~3e8 primes, with a rigorous
  enclosure needed. No published L(E,1) computation at ~1e19 was found;
  standard implementations operate many orders below. **Feasible in
  principle, infeasible in practice with present methods.** A promotional
  "GPU modular symbols to 1e12" page is unreliable and was not relied on.
- **Genus-2 Chabauty–Coleman** needs rank ≤ 1 (the unproved point) + a
  finite-index subgroup. **Stoll 2025 note: second-hand** (abstract +
  introduction): practical Magma algorithm given a generator, termination
  conditional on conjectures 5.1/5.2 — a nuance the document omits. MW sieve
  needs a finite-index subgroup + odd-degree divisor.
- **Quadratic Chabauty (Balakrishnan–Dogra, via Siksek summary): second-hand.**
  Finite if rank J < g + rank NS(J) − 1; g = 2 permits rank 2 if rank NS ≥ 2.
  RM is the usual sufficient condition, but splitting also gives NS ≥ 2 —
  unverified for this curve whether NS ≥ 2 via RM or splitting; needs p-adic
  height pairing + finite-index closure conditions.
- **Richelot (Cassels–Flynn ch. 9/14: second-hand; Arnth-Jensen–Flynn
  introduction in extract):** applies when the sextic is a product of three
  rational quadratics — exactly the stated shape — bounds 2-Selmer of J and
  an isogenous Jacobian; does **not** determine rank (Sha[2] gap, needs dual
  descent).
- **Fisher 2-power isogeny descent (arXiv:1509.03234; Math. Comp. 86 (2017)
  per document, journal/version not verified; abstract only): second-hand.**
  5th descent generally, 6th (= 8-descent) with **full** rational 2-torsion,
  practical for large discriminant; Magma `TwoPowerIsogenyDescentRankBound`
  via Cassels–Tate pairing. **Correction to the document:** the
  full-2-torsion extension the document asks for is **already Fisher's
  content** — the gap is implementation/availability (Magma-only, 60s
  limits), not a missing theorem. Fisher gives bounds, which need not reach
  the true rank (Sha obstruction). No literature on a method called "Theta4"
  was found — the name appears internal to the repo.
- **(12204, 9853):** conductor ~6e53 rules out any analytic check; descent is
  the only route (literature strand).

### 4.3 Minimal concrete next experiment / theorem

Per row, in this order: **(13899, 1180) first** — build the missing
`h6_split` input file for this ratio and run the existing Richelot program
(`experiments/roadmap-h/h6/h6_richelot.py:1-15`) under PARI; output that
counts as progress: exact Selmer dimensions / a rank bound for J (even a
bound of 6–9, matching the (627, 364)/(991, 263) precedent, localises what
dual descent must close). **(12204, 9853) second** — an independent
second-program descent bound of rank ≤ 1 for E_τ₁, without Magma's
`TwoPowerIsogenyDescentRankBound` as the sole witness (the pin record shows
Sig+ bound 3 and unfinished Theta4; the doc's bound 1 is unverified).
**(11165, 7548) third** — decide rank 0 vs 2 by extending the Theta4 code
(`scripts/g1_full/rank_fisher_theta4_gen.py:1-14`) to full 2-torsion (the
E-branch is untested; Fisher's theorem already covers this case, §4.2) or by
a full-Magma 4-/8-descent; the L-value route at 3.8e19 is not a realistic
first attempt.

### 4.4 First three actions, in order

1. Supply-check: obtain the round-23 bundle / long-runner records for all six
   rows (Appendix A) and reconcile them row by row against the committed
   table before spending any compute — the pin and doc states contradict each
   other, and re-proving a row the long runner already closed (or vice versa)
   is the most likely waste.
2. (13899, 1180): construct the `h6_split` input; run Richelot; record the
   bound and the Sha[2] gap explicitly.
3. (12204, 9853): attempt the independent rank ≤ 1 descent; if it fails,
   record the best independent bound (pin: 3) and stop — do not present the
   Magma-only bound 1 as a closure.

### 4.5 Cheapest falsifier

For the document's "2 open rows" framing: the committed table itself — all
six rows OPEN at the pin (§4.1). For the (12204, 9853) closure specifically:
the pin record (`experiments/conductor-t11/t11_theta_Sigp_12204_9853.txt:1-15`)
already falsifies the claim that rank ≤ 1 is established in-repo (Sig+ bound
3, Theta4 unfinished, cofactors unfactored). For (11165, 7548): a
feasibility calculation showing the L-value route needs ~6.2e9 coefficients
at conductor 3.8e19 kills the analytic option in one paragraph; the descent
options then stand or fall on code that does not yet exist.

### 4.6 Dependencies

B depends on: full Magma access (a decision for the owner — licence cost; the
60-second calculator limits are in-tree, §4.1) **or** new open implementations
of Fisher descent / Richelot dual descent; on PARI for Richelot; and on the
unreleased round-23 records for the doc's claimed closures. B does **not**
depend on A, C, or D. E depends on B's certificate *formats* (see §7), but B
does not depend on E.

### 4.7 SPECULATIVE — new angle (fenced; not proved, not literature)

> **SPECULATIVE.** Implement Fisher's full-2-torsion 2-power descent as an
> open PARI/Sage program (a "Theta4-general" implementation), rather than
> waiting on full Magma: Fisher's theorem already covers the case (§4.2), the
> repo's Theta4 code is the one-torsion-point specialisation, and the
> 60-second Magma calculator is the binding constraint at the pin. If an open
> implementation reproduced the Magma `TwoPowerIsogenyDescentRankBound`
> values on the 46 TPID pairs in the 192-bundle, it would simultaneously
> de-risk B's (11165, 7548) and (12204, 9853) rows and E's batch programme.
> No such implementation exists in the repo; the difficulty (Cassels–Tate
> pairing, 2-power isogeny bookkeeping) is real and unestimated.

---

## 5. Target C — Paucity bound (Salberger determinant method)

**Document rating: Low (a citation plus G2's output); "cheap". Re-rated: LOW,
and NOT cheap. Disagree with the rating, the mechanism, and the dependency.
This is a novel application, not a routine citation.**

### 5.1 Repo state at the pin

- **"Salberger": zero hits at the pin.** "Determinant method": one remark,
  `experiments/research-pairing/round16_moonshot/moonshot_wild/MOONSHOT_WILD.md:276-278`
  (dead-ends list, no bound, no citation).
- Degree 64 is real: `MOONSHOT_M3.md:43` (six quadrics, degree 64, 256 nodes).
- **No G2 low-degree genus ≥ 2 list at the pin**; genus-1 low-degree
  enumeration only (`experiments/genus1_bound/lowdeg/`, degrees 4–5).
- Both inputs to "Low (citation + G2 output)" are therefore missing at the
  pin: no citation in-repo, no G2 output in-repo.
- Evidence tier: the degree-64 surface description is computed/prose; any
  determinant bound for Ṽ is **prose-only / absent**.

### 5.2 Literature

- **Salberger (2023, Proc. LMS 126, 1092–1133): second-hand** (abstract only
  via search extract; full theorem not read). Dimension growth:
  N(W; B) = O(B^{dim+ε}) for degree d ≥ 4 — for a surface, B^{2+ε}, far
  weaker than B^{3/8}, **not paucity**.
- The sharp surface bound is a **different, narrower** theorem, for
  **non-singular** X ⊂ ℙ³ of degree d, X′ = complement of **lines**:
  N(X′; B) ≪ B^{3/√d}(log B)^4 + B. Statement quoted verbatim in Andreaus
  (arXiv:2511.07060, abstract/introduction) + Salberger abstract snippet,
  agreeing; **proof and hypotheses unverified (second-hand)**. The exponent
  3/8 = 3/√64 arithmetically — that is the **only** sense in which d = 64
  enters; it is not a theorem about complete intersections in ℙ⁸.
- **Transfer fails three ways** (literature strand): (1) **BHS (2006, Duke
  132): second-hand** (abstract + projection theorem in extract) — the
  projection theorem transfers a hypersurface bound to general varieties,
  but for the **image** hypersurface with its own degree/singularities and a
  height comparison; a generic projection V → ℙ³ has a singular degree-64
  image, and the sharp bound needs non-singular. (2) No ready-made
  determinant theorem for singular complete intersections / Ṽ was found —
  new work, not a citation. (3) The document's curve-removal account is
  **wrong in an important way**: Salberger/Heath-Brown remove **lines**, not
  "low-degree genus ≥ 2 curves"; genus ≥ 2 curves need no removal (Faltings
  + auxiliary hypersurfaces). What needs removal is **rational** curves: a
  degree-e rational curve carries ≍ B^{2/e} points, so every rational curve
  of degree ≤ 5 in the chosen embedding exceeds B^{3/8} (conics ≍ B);
  elliptic curves contribute (log B)^{r/2} (below B^{3/8}, but number/ranks
  uncontrolled).
- **What C actually needs:** (i) a chosen projection/embedding + height
  comparison; (ii) a determinant argument adapted to the singular image (or
  hypotheses met on Ṽ); (iii) a complete rational-curve classification **in
  that embedding**; (iv) exceptional-locus handling. The needed input is the
  genus-0 (and for uniformity genus-1) classification in the projection
  embedding — the G1E / M3-12 direction — **not** G2's genus-2 list. G2
  degrees 8–292 are irrelevant to B^{3/8}. The M3-12 classification is for
  V ⊂ ℙ⁸, and transfer to a projected surface needs checking (a conic can
  project to a line/conic; a rational degree ≤ 5 curve in ℙ³ need not come
  from a low-degree curve in ℙ⁸). Uniformity over the family is fine (fixed
  d); the gap is geometric: wrong ambient space, singular, wrong removal list.
- **Precedents (labels preserved):** Heath-Brown (2002) — hypersurface,
  lines-only removal, uniform in degree (abstract/introduction/Theorem 3
  read; beyond that second-hand); Salberger (2023) sharp B^{3/√d}
  non-singular ℙ³ off lines + Fermat variant needing extra geometry
  (abstract only, second-hand); BHS (2006) dimension growth for all
  varieties, weak exponent (second-hand); affine/diagonal analogues
  (Heath-Brown/Marmon, second-hand) ≍ B^{2/√k} after removing parametric
  solutions, diagonal hypersurfaces only. **No published application
  handling a surface with a large known curve locus (128 conics + 256
  exceptional + 16 genus-1) was found.** Curve-removal is part of the
  novelty, not routine.
- **Honest statement:** dimension growth B^{2+ε} follows in shape; B^{3/8} is
  **conjectural for this surface** pending (i)–(iv).

### 5.3 Minimal concrete next experiment / theorem

**Fix the projection first, on paper.** Input: the six-quadric model of V
(`MOONSHOT_M3.md:43`) and the M3-12 curve list (tier C paper, not Lean).
Output that counts as progress: a named projection V → ℙ³ (or other chosen
embedding), the degree and singular locus of its image, the height comparison
between the ℙ⁸ height and the ℙ³ height, and a statement of exactly which
rational curves in the image embedding must be classified — i.e. items (i)
and (iii) of §5.2 reduced to a checkable list. Where it would live: a new
note under `experiments/`; no existing file does this (the only in-repo
determinant remark is the dead-ends list at `MOONSHOT_WILD.md:276-278`).
Until the projection is fixed, no exponent can be quoted for Ṽ.

### 5.4 First three actions, in order

1. Write down the projection/embedding choice and the singular-image
   obstruction (§5.3). If no projection meets the non-singular hypothesis,
   C's citation route is dead and the task becomes (ii): adapting the
   determinant argument — say so explicitly.
2. Determine the rational-curve classification needed **in that embedding**
   (degree ≤ 5 rational curves in the image; conics/lines under projection),
   and check what M3-12/G1E already give in ℙ⁸ vs what projection does to
   each curve class. Do not start from the G2 list.
3. Only then assess whether the determinant argument can be adapted to the
   singular image, and what exceptional-locus (conics, exceptional curves,
   genus-1 curves) handling is needed for a genuine-squares count (as
   opposed to a count off all low-degree curves).

### 5.5 Cheapest falsifier

The singular-image check in action 1. A generic projection V → ℙ³ has a
singular degree-64 image; the sharp Salberger bound requires a non-singular
hypersurface. Exhibiting the singularity (or the failure of the height
comparison) falsifies the "citation plus G2 output" version of C in one
paragraph, before any curve classification is attempted. The second falsifier,
nearly as cheap: the removal-list correction — genus-2 curves need no
removal, so any work plan whose critical path runs through G2 is
misdirected regardless of G2's outcome.

### 5.6 Dependencies

**C does NOT need D's list. Answer: no.** C needs the genus-0/1
classification **in the projection embedding** (G1E/M3-12 direction,
transferred), plus a determinant argument adapted to the singular image.
C does not depend on A, B, or E either. It does depend on the M3-12/G1E
material being available in a form that survives projection — at the pin,
M3-12 is a tier-C paper and G1E is unreleased (Appendix A), so the transfer
check cannot be completed from the pin alone.

### 5.7 SPECULATIVE — new angle (fenced; not proved, not literature)

> **SPECULATIVE.** Instead of projecting to ℙ³ and fighting the singular
> image, run the determinant method **directly on an affine patch of Ṽ**
> in the spirit of the Heath-Brown/Marmon affine/diagonal analogues
> (second-hand, §5.2): dehomogenise on a patch where the six quadrics take a
> near-diagonal shape, count integral points on the affine model, and
> transfer back via the height comparison on that patch only. The affine
> analogues are stated for diagonal hypersurfaces, which Ṽ is not, so this
> would still be new work — but it replaces one hard problem (singular
> ℙ³ image) with a different hard problem (non-diagonal affine determinant
> argument) that at least keeps the known curve locus (conics, exceptional
> curves) in its original embedding. No evidence in the repo or literature
> strand supports this route; it is a guess about which hard problem is
> more tractable.

---

## 6. Target D — Finish genus 2

**Document rating: Medium; "G2 is on degree 8". Re-rated: LOW-MEDIUM at best
(LOW for the stated 8–292 programme as a path to anything else). Disagree
with the rating, the stated status, and the implied payoff.**

### 6.1 Repo state at the pin

- **No genus-2 classification in any degree at the pin.** Searches for 292,
  degree 8–292, Theorem 9.6, and H⁰(Z, S²Ω_Z): nothing.
- What exists is per-ratio only: genus-2 quotients
  (`docs/G1_FULL_SYSTEM.md:358`: H curve RankBound 6/5/6, 20/23 undecided;
  `:332`: y² = F0·F8·GL splits), two-cover descent for (820, 799)/(889, 320)
  (Magma-only, HIGH residue — deep-dive synthesis §6), Richelot bounds 6–9.
- "G2 running on degree 8 / conic route killed / moved to curves through
  nodes": **all doc-only.**
- **No transfer from the genus-1 bound.** Genus-1 bound G1-B
  (`experiments/genus1_bound/G1C.md` §2.1, `G1B_NOTE.md`, conditional on
  Miyaoka Remark G, d ≤ 152 except centre curves, via double cover Z, orbit
  D, Lemma G1-n) uses genus 1 at every step (Miyaoka inequality, orbit
  genus, S1 table); the scripts encode genus-1 numerics; low-degree
  elimination is genus-1 combinatorics. **No reuse by changing a constant.**
  Only the methodological pattern transfers (bound → enumeration → Gröbner
  elimination), with Magma-alone residue as a known failure mode (G1-Q5:
  39/48 classes Magma-alone in-repo).
- **No direct transfer from M3-12 either.** M3-12 (tier C, aiXiv:2612.00004;
  Lean holds identities/finite facts only) — ω₄ vanishes on rational curves
  and says nothing about genus 2.
- "Genus grows with degree": **no such statement at the pin for any genus.**
- Evidence tier: per-ratio genus-2 quotients are computed; any genus-2
  classification, degree bound, or Theorem 9.6 is **prose-only / absent**.
  The degree range 8–292, if it exists anywhere, is in the unreleased
  `g2/G2.md` (Appendix A).

### 6.2 Literature

No literature strand finding directly establishes or refutes a genus-2
degree bound for Ṽ. The relevant literature facts are negative / framing:
genus ≥ 2 curves hold finitely many points anyway (Faltings), so a genus-2
classification finishes the *geometric* half only (wall document route 5,
accepted); it does not change the arithmetic. The Miyaoka Remark G input to
the genus-1 bound was verified read-directly in the deep-dive review
(publisher PDF pp. 403–408), but that verification covers the genus-1
argument only and transfers nothing to genus 2 (§6.1). No bound, constant,
or genus-2 result from the literature strand is available to quote here —
none was read in primary form for this purpose.

### 6.3 Minimal concrete next experiment / theorem

**Produce the degree-bound argument itself, or abandon the 8–292 range.**
Input: the unreleased `g2/G2.md` if supplied (Appendix A), else the genus-1
bound machinery (`experiments/genus1_bound/`). Output that counts as
progress: a written degree bound for genus-2 curves on Ṽ with its hypotheses
stated (what Miyaoka-type input, what orbit/cover input, what the "curves
through nodes" move actually proves), at tier D, with the degree-8 case
worked as the first enumeration — or an explicit statement that the bound
does not exist in the claimed form. Where it would live: `g2/G2.md` (to be
supplied) or a new note under `experiments/genus1_bound/`'s sibling
directory; no file at the pin contains it. A degree-8 enumeration without the
bound is not progress toward D — it is an unbounded search.

### 6.4 First three actions, in order

1. Obtain `g2/G2.md` (Appendix A) and extract the claimed degree-bound proof
   (Theorem 9.6, H⁰(Z, S²Ω_Z) = 0, degree-8 status, curves-through-nodes).
   If it cannot be supplied, D restarts from the genus-1 pattern, not from
   the 8–292 range.
2. Audit the bound's genus-1 dependencies one by one (Miyaoka step, orbit
   genus, S1 table) and mark each as transferable / replaceable / blocking
   for genus 2. Do not assume any step transfers.
3. Work degree 8 only *after* the bound is written: enumerate, eliminate,
   and record the Magma-alone residue explicitly (G1-Q5 precedent: 39/48
   Magma-alone in-repo is a failure mode, not a closure).

### 6.5 Cheapest falsifier

The transfer audit in action 2. The genus-1 bound's Miyaoka step already
falsifies the "change a constant" shortcut: the inequality, the orbit genus,
and the S1 table are all genus-1-specific (§6.1). If the audit shows the
genus-2 analogue of any one step has no known replacement, the programme as
a "finish G2 by the G1 route" is falsified and D must be re-scoped as new
geometry, not as completing an existing pipeline. Separately, the absence
of Theorem 9.6 / H⁰(Z, S²Ω_Z) = 0 at the pin falsifies the document's
implication that the conic route is already killed in-repo.

### 6.6 Dependencies

D depends on the unreleased `g2/G2.md` for its stated starting point, and on
nothing else among A–F. In particular, **D is not a dependency of C** (§5.6),
**not a dependency of A**, and **not a dependency of B or E**. Its payoff is
standalone geometric completeness (plus the speculative "genus grows with
degree" direction, which has no statement at the pin).

### 6.7 SPECULATIVE — new angle (fenced; not proved, not literature)

> **SPECULATIVE.** Bound genus-2 curves by their incidence with the 256
> exceptional curves rather than by plane degree: a genus-2 curve meeting an
> exceptional curve (the document's own claim, doc-only at the pin) has its
> intersection pattern constrained by adjunction on the resolution Ṽ, and
> the exceptional locus is finite and fully listed in the M3-12 direction.
> If the intersection numbers force the curve's class in the Picard lattice
> (whose rank is pinned between 518 and 544 by Auel–Singer Theorem 3,
> read directly — see §8.2) into finitely many possibilities, enumeration
> could proceed by lattice class rather than by degree 8–292. No such
> argument exists in the repo or in the literature strand's findings; the
> "meets an exceptional curve" premise itself is doc-only and would need
> proof first.

---

## 7. Target E — Automated sweep past the census

**Document rating: Medium; "needs the general-rank program and batch rank
certificates". Re-rated: LOW-MEDIUM. Disagree that it is "medium" as stated:
the two named prerequisites do not exist, and the height-bound machinery is
not in the rigorous form the sweep would need.**

### 7.1 Repo state at the pin

- A decision procedure exists **per-ratio, in pieces**: `cover_descent/`,
  `gauss_descent.py` + `indep_class.py` (five-class), `second_descent/`,
  `dm.py` / `dm2.py` / `dm3.py`, `dm_sigma.py`, `dm4.py` with interval height
  enclosures (`dm4.py:53`), `ea_dm/` (tier-D experiment), `roadmap-h/h7`,
  `dm_pari.py`.
- **Exact interval height bounds exist ONLY in `dm4.py` + `height_certify.py`.**
  The 122-line DM work uses **floating-point heights ×1.02+2**
  (`docs/G1_FULL_SYSTEM.md:368` item 5, explicitly not interval arithmetic).
  A sweep built on floating-point heights would not produce rigorous
  closures — the wall document's own pitfall ("floating-point height bounds
  and 'two programs agree' do not make a closure rigorous") applies.
- **General-rank program: absent** (searches for general-rank / batch rank:
  nothing). **Batch rank-certificate generator: absent**
  (`check_second_program.py` / `build_table.py` check committed records;
  they compute no ranks).
- Extended-table fields: m, n, type, block, step, detail, label, closing
  curves, second program, conditions, another closure; first-step order in
  `census_table.py:1-30`.
- DM usage at the pin: `dm*.py` 122 lines, census m ≤ 1000; `dm_sigma` 18
  closures + 3 moved; `dm4` 9 → 6 four-point rank 2–3; `ea_dm` rank-1 at
  (223, 167) not counted; h7 G3 rows; `dm_pari` extended DM rows.
- Evidence tier: per-ratio pieces are computed; any general sweep is
  **prose-only / absent**.

### 7.2 Literature

No literature finding in either strand bears directly on automating a sweep;
the literature constraints that bind E are the B constraints in §4.2 (Fisher
bounds need not reach true rank; Richelot leaves a Sha[2] gap; L-value
computation is infeasible at large conductor). The sweep's feasibility is
therefore a repo/code question, not a citation question, and it is answered
negatively at the pin by §7.1.

### 7.3 Minimal concrete next experiment / theorem

**Build the general-rank DM programme for one rank, on one known pair,
before any sweep.** Input: a four-point rank 2–3 pair already handled by
`dm4.py` (9 → 6), and the interval-height machinery of `dm4.py:53` +
`height_certify.py`. Output that counts as progress: a programme that, given
a Lemma F quotient of rank r ≥ number of maps and a set of independent maps,
produces a rigorous DM closure with interval height bounds — or an explicit
statement of the obstruction (which height/pairing step fails to
generalise). Where it would live: a new `dm_general.py` (or extension of
`dm4.py`); no such file exists at the pin. A sweep over larger heights
without this programme is just re-running per-ratio code by hand.

### 7.4 First three actions, in order

1. Generalise `dm4.py`'s interval height enclosures beyond the four-point
   rank 2–3 case, replacing every floating-point height (×1.02+2,
   `docs/G1_FULL_SYSTEM.md:368` item 5) with interval arithmetic in the
   general path. Record which pairs still fail.
2. Build the batch rank-certificate generator on top of B's three bundle
   formats (§4.1): given a ratio, emit the rank-0 / DM / L-value bundle in
   the run-18 format, with the second-programme check runnable, not
   hand-assembled.
3. Only then run a bounded pilot sweep (one block beyond m ≤ 1000, or one
   height band), with Q4 (counterexample watch) as the first reporting rule
   and a stop rule if the general-rank failure rate exceeds a stated
   threshold.

### 7.5 Cheapest falsifier

Attempt action 1 on a single rank-3 pair. If the interval-height
generalisation fails — i.e. the only working height bounds remain the
floating-point ×1.02+2 form — then E as a *rigorous* sweep is falsified in
its current form: it can search, but it cannot close, and its output would
be tier-D experiment, not census. The second falsifier is the absence
itself: `check_second_program.py` / `build_table.py` compute no ranks, so any
claim that a batch generator exists is refuted by inspection of those files.

### 7.6 Dependencies

E depends on B's certificate formats (the three tier-B bundles, §4.1) as
templates, and on the general-rank DM programme, which B alone does not
supply. E does **not** need all six B rows closed first — a pilot sweep can
proceed while B's hard rows remain open — but E cannot *close* anything it
finds without B-style certificates. E does not depend on A, C, or D. E is
the only target that can satisfy Q4 positively (find a genuine square).

### 7.7 SPECULATIVE — new angle (fenced; not proved, not literature)

> **SPECULATIVE.** Prioritise the sweep by Selmer parity / root-number
> prediction instead of by ratio height: for each candidate ratio, compute
> the cheap per-ratio 2-Selmer data already available (indep_rank.py /
> descent2.py machinery) and the root number, and search first the ratios
> where the Selmer dimension *exceeds* the number of maps by the largest
> margin — the ratios most likely to harbour a genuine point rather than a
> closure. This inverts the census logic (which closes ratios where rank is
> *below* the number of maps) and turns E from a closure sweep into a
> counterexample hunt, which is the only outcome that would settle the
> problem outright. No such prioritisation exists in the repo; the
> predictive value of the Selmer excess for genuine points is untested.

---

## 8. Target F — A genuinely new idea

**Document rating: Low; "q = 0 and trivial π₁ rule out the obvious versions".
Re-rated: LOW as a breakthrough programme; MEDIUM-LOW for the single finite
Q2 computation. Partly disagree: the obstructions are weaker than stated for
the open part U and for ramified covers, and the document overstates how much
of the geometric half is done.**

### 8.1 Repo state at the pin

- **Fragments only, tier C/D/E.** Étale/π₁: `G1C.md:85-92` (orbifold π₁ via
  Randell + Z simply connected). **No** Y_max degree 128, **no** orbifold π₁
  order 2^15, **no** (ℤ/2)^7 monodromy at the pin.
- X_exc analysis (`XEXC_GEOMETRY.md`, LEDGER DES-24): q = 0 for a (ℤ/2)^10-cover,
  no quotient to a genus ≥ 1 curve among the covers examined — partial,
  family-specific.
- Brauer: `docs/BARRIER.md` (Brauer cannot help alone for degenerate-type
  ratios) + `MOONSHOT_WILD.md` Harari remark (recalled, not re-read). **No**
  algebraic-Brauer computation ("all candidate classes constant"), **no**
  transcendental Brauer computation (zero hits).
- Density sieve: M1 model only.
- **Geometric Lang: genus 1 tier-D conditional, genus 2 not started** — the
  document's "geometric half done" **overstates** the pin. Genus-0 (M3-12) is
  tier C; genus-1 (G1E) is tier D with two routes, the second checked on
  1,977 lines; genus 2 is not started (§6.1).
- Lawrence–Venkatesh, Corvaja–Zannier / Levin / Subspace, Campana/Darmon,
  Selmer averages, uniform Mordell: **not found at the pin** (zero hits
  except bibliography mentions).
- Fibration / isotrivial / Shioda–Tate: closest is `EMIX_RANK.md` (generic
  ranks, Shioda–Tate bounds ≤ 6 / ≤ 14 over ℚ̄) + dzoba note (37 elliptic
  quotients of a genus-5 pencil, 4 generic rank 0, "not yet done"). **No**
  fibration of a cover over a genus ≥ 2 curve, **no** isotrivial-piece
  computation, **no** transcendental Brauer class constructed.
- The 11 dead routes (wall document rows 1–11) are **not** re-proposed here
  as fresh ideas. The live content of F below is confined to the three legs
  the literature strand leaves open, plus the Q2 finite computation.

### 8.2 Literature

All labels preserved from the literature strand. **Read directly:
Auel–Singer arXiv:2609.09351 HTML (abstract, Theorems 1–3, §1.1, §3/§5).**
Everything else in this section was read only as statement-level search
extracts or second-hand; Salberger (2023), Heath-Brown (2002) beyond
abstract/introduction/Theorem 3, Kane, Smith, DGH, Fisher,
Balakrishnan–Dogra, Kolyvagin, Cassels–Flynn, Campana/Darmon primary texts
were **not** read in full. No bound or constant from those is verified from
its proof.

**Premise correction (read directly, Auel–Singer).** The projection
π: V → ℙ² has **degree 64**; V is a (2,2,2,2,2,2) complete intersection in
ℙ⁸, degree 64 (2^6). **"(ℤ/2)^8-cover of ℙ²" is loose:** the sign-change
group is (μ₂)^9/μ₂ of order 256 = 2^8 (Theorem 1), but the degree-64 map is
a **2^6-cover, not 2^8**. The orbifold π₁ order 2^15 and Y_max degree-128
q = 0 claims do **not** appear in the Auel–Singer text read — tier-D /
internal, not literature. Auel–Singer verified directly: Ṽ simply connected;
Hodge diamond 1 / 0,0 / 111,544,111 / 0,0 / 1 (q = 0, pg = 111); b₂ = 766;
c₁² = 576, c₂ = 768; torsion-free geometric Picard 518 ≤ ρ ≤ 544 (Theorem
3); 256 A₁ singularities; no lines over ℚ̄ (introduction, proved in
Appendix A — appendix not read); 128 rational conics = components of Z₃,
and Auel–Singer **leaves open** whether these are all conics. "128 conics,
no lines" = no lines (Auel–Singer) + at least 128 conics (Auel–Singer) +
completeness **not** Auel–Singer. Auel–Singer proposes étale Brauer–Manin
only as a programme ("could provide an obstruction… first steps"), not a
proof.

**Route 1 (étale).** For Ṽ itself: **ruled out as a theorem** (π₁ = 1,
Auel–Singer Theorem 2, read directly; q = 0 ⇒ no map to a genus ≥ 1 curve,
Albanese argument, textbook, not re-verified). For ramified covers:
**merely hard** — a cover can have q > 0 and fibre over genus ≥ 2; Y_max
degree-128 q = 0 is tier-D/internal, unverified in literature. Auel–Singer
remark (read directly, programme level): étale input for étale Brauer–Manin
on U must come from covers ramified along the complement.

**Route 2 (Brauer).** Algebraic Brauer "all candidate classes constant" is
**not a literature result**: Br₁/Br₀ = H¹(ℚ, Pic) is uncomputed;
Auel–Singer gives a Galois-stable rank-518 sublattice, not the full Galois
module (read directly, Theorem 3); ρ is 518–544. It is **not ruled out**
that a nontrivial algebraic class exists — uncomputed. Transcendental
Brauer: **no construction known**; geometry says the group is large
(divisible corank b₂ − ρ ∈ [222, 248], standard Kummer/Tate description,
second-hand). K3 precedents point both ways (Hassett–VAV 2012 transcendental
obstruction via elliptic fibration, abstract only, second-hand;
Ieronymou–Skorobogatov–Zarhin-type vanishing via Bright summary, second-hand).
**Correction to the document's constraint:** "degenerate points rule out
Brauer" is true for projective Ṽ but **too strong for the open part U**
(distinct-entry locus): a class α ∈ Br(U) ramified along the boundary
evaluates on U(𝔸_ℚ) only; degenerate points lie on the boundary and need not
satisfy it. So a Br(U) obstruction is **not** excluded by degenerate points —
exactly Auel–Singer's programme. Unconstructed: computing Br(U) for the
complement of ~1204 divisor classes is not a known computation. "Fibre by
fibre only" is fair for classes from Br(Ṽ); it does not cover Br(U).

**Route 7 (Lawrence–Venkatesh).** Direct application over Ṽ: **ruled out**
(monodromy factors through π₁ = 1, period map constant — theorem-level,
Lawrence–Venkatesh 2020 Theorem 10.1 conditions via Ji summary in extract,
second-hand). Non-obvious versions: merely hard / unconstructed, plus a
scope mismatch (Lawrence–Venkatesh proves family/Shafarevich statements,
not fixed-surface non-density).

**Route 10 (Campana/Darmon).** **Open conjecture** even for orbifold curves
(follows from abc, survey second-hand). Application needs an unverified
correspondence (Ṽ points = Campana points of (ℙ², ½·nine lines)) plus fixing
the 2^6 / 2^8 degree confusion (§8.2, premise correction).

**Route 11 (Selmer averages). Category error** — distributional theorems are
never capable of per-member uniform bounds. "Unbounded average Selmer rank"
for this family is an internal claim, unverified; the closest verified
caution is the (2,8)-torsion unbounded average (second-hand, §3.2). Retire
as an "obstruction"; keep as a warning.

**Fibrations, q = 0.** No fibration over genus ≥ 1 for the surface itself
(theorem); it **can** fibre over ℙ¹; covers **can** fibre over genus ≥ 2
(Beauville-type, nothing rules out a ramified-cover fibration).

**Isotrivial piece.** Shioda–Tate formula (standard, second-hand, not
re-read): rank E(ℚ(t)) = ρ − 2 − Σ(m_v − 1); isotrivial = constant
j-invariant. Computing the 20 j(t) is a **finite computation, not
literature**: if a constant factor E₀(ℚ) has rank 0, the maps are
torsion-valued and DM-friendly; if rank > 0, it does not close alone; if no
j is constant, there is no isotrivial piece. Generic ranks: Shioda
y² = x³ + t^360 + 1, rank 68 over ℂ(t), isotrivial j = 0 (survey,
second-hand); non-isotrivial typically small; **no theorem predicts the
Lemma F generic rank — a computation to do.**

**Loughran–Smeets + DGH (for route 4 / route 9 context).**
Loughran–Smeets arXiv:1511.08027 Theorem 1.2 statement **verified as read**
(two agreeing extracts, v2 29 Aug 2016): proper smooth X/k, dominant
π: X → ℙⁿ with geometrically integral generic fibre ⇒ Δ(π) = Σ(1 − δ_D),
N_loc(π, B) ≪ B^{n+1}/(log B)^{Δ(π)}. Application to the document's
"Theorem D" **not** verified by reading Loughran–Smeets: needs n = 1,
Δ(π) = 1/2 (splitting-density computation over codimension-1 points =
project's own tier-D work), hypotheses (Ṽ proper/smooth, edge-ratio map
dominant with geometrically integral generic fibre, N ≤ N_loc for the upper
bound). "Theorem 1.2 contains Theorem D" is accurate **modulo** the Δ = 1/2
computation. Conjecture 1.6 sharpness: second-hand (Browning–Smeets 2026
extract); the document's "local methods cannot do better (Conj. 1.6)"
**overstates a conjecture** — the theorem gives an upper bound; the
conjecture says it is best possible among local methods of this shape.
DGH (arXiv:1904.07268 abstract + Theorem 1.2 partial; 2021 uniform version
arXiv:2001.10276 abstract + Theorem 1.1, second-hand): bounds points **per
fibre** by c^{1+rank} (c = c(g, d) / only g, [F:ℚ] in the uniform version);
says nothing about the number of fibres with points; ranks unbounded across
the family (internal, consistent); smooth fibres only, 2019 version
large-height fibres only; a counting bound, not a determination. The
document's route-9 summary is accurate.

**F verdict (literature strand): TWO legs dead by theorem** (étale/maps from
Ṽ itself; direct Lawrence–Venkatesh), **THREE legs open but unconstructed**
(ramified-cover fibration, transcendental Brauer on U, orbifold Mordell
conjectural).

### 8.3 Minimal concrete next experiment / theorem

**Q2 finite computation (the only cheap F step).** Input: the Lemma F
elliptic surfaces (unreleased `ms/` material, Appendix A — or the
12-quotient models at the pin as a fallback) and the existing generic-rank
machinery (`experiments/research-pairing/xexc_curves/EMIX_RANK.md:17-24`).
Output that counts as progress: the 20 j-invariants j(t), the Shioda–Tate
generic rank of each surface, and a yes/no on a constant/isotrivial piece
with the rank of any constant factor E₀(ℚ). Where it would live: a new
script/note under `experiments/research-pairing/` extending the EMIX work;
no isotrivial computation exists at the pin. This computation is also the
cheapest joint opening move with A (§3.3) and should be run before any
broader F exploration.

### 8.4 First three actions, in order

1. Run the Q2 finite computation (§8.3). Stop F work if it returns no
   isotrivial piece and no constant factor — that leg is then closed, not
   merely unexplored.
2. Only if Q2 gives a constant rank-0 factor: test whether its maps are
   torsion-valued and DM-friendly on a sample of ratios (feeds A/E).
3. Only then, one bounded pass on Br(U): list candidate ramified classes
   from the boundary divisor classes (see §8.7, SPECULATIVE) and test local
   constancy on U(𝔸_ℚ) for a single candidate. Do not attempt a general
   Br(U) computation — none is known.

### 8.5 Cheapest falsifier

For the "obvious versions" of F, no experiment is needed — they are already
dead by theorem (§8.2: π₁ = 1, q = 0). For the isotrivial leg, the Q2
computation itself: a single non-constant j(t) list falsifies the
isotrivial-piece hope in one finite computation. For the Br(Ṽ) leg, the
degenerate-points argument in its projective form is already decisive; the
falsifier that matters is the correction in §8.2 — it falsifies the
*exclusion* of Br(U), not Br(U) itself, and thereby keeps exactly one Brauer
leg open.

### 8.6 Dependencies

F's Q2 computation depends on Lemma F material (Appendix A), like A. The
ramified-cover and Br(U) legs depend on nothing among A–E except the
corrected surface invariants (§8.2, read directly). F does not gate any
other target; no other target gates F except through the shared Lemma F
dependency of Q2.

### 8.7 SPECULATIVE — new angle (fenced; not proved, not literature)

> **SPECULATIVE.** Compute candidate Br(U) classes from the boundary
> divisor-class lattice: Auel–Singer gives 518 ≤ ρ ≤ 544 (read directly,
> Theorem 3) and the boundary of U is the union of the degenerate locus
> divisors (~1204 divisor classes per the literature strand's count, itself
> unrecomputed here). The residue map Br(U) → ⊕ H¹(κ(D), ℚ/ℤ) along boundary
> components is finite linear algebra over that lattice; enumerating
> residue patterns compatible with a global class, then testing the
> survivors for constancy on U(𝔸_ℚ), would either produce the first
> candidate transcendental/algebraic class on U or show the residue
> obstructions vanish. No such computation is known, the divisor-class
> count is not verified here, and the passage from residues to a global
> Brauer class is the hard step — this is a guess about where a Br(U)
> computation, if one exists, would have to start.

---

## 9. Ranked recommendation and premise challenges

### 9.1 Ranking by expected value

1. **A (reframed)** — only target closing infinitely many ratios; first
   step is a cheap paper computation (M(m, n)) that decides the reframed
   question either way. Payoff highest; cost of the deciding step lowest.
2. **B** — bounded, measurable, per-row progress; the extended census is
   the project's most concrete unfinished object. Cost high at two rows,
   but the (13899, 1180) Richelot step is immediately actionable.
3. **E** — the only route to a genuine square (Q4 positive); needs B's
   formats plus new code, so it follows B. A pilot sweep after the
   general-rank programme is the right scope — not a blind large sweep.
4. **C** — unconditional paucity would be a major result, but the citation
   route is dead and the replacement is new geometry (projection +
   singular determinant + rational-curve classification in the embedding).
   High payoff, low feasibility, high cost.
5. **D** — geometric completeness only; no arithmetic consequence on its
   own; no transfer from genus 1; the 8–292 programme has no written bound
   at the pin. Do only if `g2/G2.md` supplies a clear path — the document's
   own condition, which the evidence makes stricter, not looser.
6. **F (as a programme)** — breakthrough payoff, near-zero feasibility as
   stated, unbounded cost if open-ended. One bounded pass, defined narrowly
   as the Q2 computation, is executed first (§8.3) without promoting F.

**Does the wall document change this order?** No — the document's order
(A, C, D, B/E, F) is the order this synthesis overturns. The overturning
comes from the strands, not from deference to the document: C's cheapness
and D's status as C's supplier both fail on the evidence, while B's and E's
concreteness survives. The document's one durable ranking judgement is that
A comes first; this synthesis keeps A first, reframed.

**Single cheapest first experiment overall.** Write the explicit Selmer
matrix M(m, n) for E_08 (§3.3), jointly with the Q2 j(t) computation (§8.3)
as its companion check. The M(m, n) write-down is the cheapest experiment
because it needs no Magma, no PARI, no large search, and no unreleased file
beyond the forms already at the pin — and it falsifies or reframes A, the
top-ranked target, in a single computation. If M(m, n) shows no algebraic
degeneration, A-as-stated is dead and the programme re-scopes to the
rescues in §3.2 before any other target spends compute.

### 9.2 Premise challenges (evidence warrants each)

1. **Exponent in C.** B^{3/8} is not a theorem about Ṽ. It is 3/√64 from a
   theorem about non-singular hypersurfaces in ℙ³ off lines (second-hand,
   §5.2). For Ṽ, B^{2+ε} follows in shape (dimension growth, second-hand)
   and B^{3/8} is conjectural pending projection + singular-image argument +
   rational-curve classification in the embedding.
2. **F obstructions weaker than stated.** Degenerate points exclude a
   Brauer obstruction on projective Ṽ, not on the open part U (§8.2). The
   document's constraint, applied to U, is too strong; Br(U) remains open,
   as does a ramified-cover fibration. Conversely, the document understates
   the deadness of the Ṽ-itself legs, which need no further work.
3. **B's "2 rows".** At the pin all six hard rows are OPEN (§4.1). The
   document's "4 of 6 closed" is newer, unverified, conductor-reported work,
   and its own (12204, 9853) row is conditional. Any B plan that budgets for
   two rows is under-budgeted by a factor of three at the pin.
4. **(ℤ/2)^8 vs degree 64.** Loose (read directly, Auel–Singer Theorem 1):
   sign-change group order 256 = 2^8, but the projection V → ℙ² has degree
   64 = 2^6. The 2^6/2^8 confusion also infects the Campana/Darmon
   correspondence (route 10), which needs the correct degree. All future
   statements should say "degree-64 projection; sign-change group of order
   256".
5. **L5 / Theorem-D conflation.** Three different things share the name
   (Appendix A): repo Theorem D = class-descent statement; document Theorem
   D = density O(X²/√log X), a special case of Loughran–Smeets 2016 Theorem
   1.2 (statement verified as read, application modulo Δ = 1/2, §8.2);
   Law L5 = a third thing, the 5-adic local law (two tuples only, tier C +
   script check), which does not force any Selmer rank. The document's
   "Theorem D's law L5" is a misattribution, and L5 cannot serve as A's
   "already this kind of local condition" precedent in the form claimed —
   it is a two-tuple local law, not a Selmer-forcing condition.
6. **"Geometric half done" overstatement.** At the pin: genus 0 tier C
   (M3-12, not Lean-checked), genus 1 tier-D conditional (G1E, second route
   checked on 1,977 lines), genus 2 not started (§§6.1, 8.1). The geometric
   half is not done; it is one tier-C classification, one tier-D conditional
   classification, and an unstarted programme.
7. **Pace vs verification (standing warning, deep-dive synthesis §10).**
   The pin already reflects ~210,384 insertions across 1,200 files in five
   commits over ~2 days, with no first-hand kernel verification completed.
   The wall document adds a further release (0.8.4) and unreleased rounds on
   top of that. No target in §§3–8 should be declared met on conductor
   report alone; each needs the in-repo or independently checked artefact
   named in its §.3.

---

## Appendix A — Disambiguation

### A.1 G2: four senses (do not conflate)

1. **Session/hunt label.** `roadmap-g/g2/REPORT_G2.md:1-15`;
   `roadmap-i/NOTES.md:18-19` — 3,876 ratios needing a good prime. A
   work-organisation label, not a mathematical object.
2. **Round-17 height-bound lemmas G2-0 / G2-4 / G2-9′.**
   `M2U_FAMILIES.md:76,171,330`; `round17/README.md:114-117` — reviewer
   numbering for height-bound lemmas. Not genus-2 curves.
3. **Per-ratio genus-2 quotient curves.** `scripts/g1_full/genus2/`; e.g.
   `docs/G1_FULL_SYSTEM.md:358` (H curve RankBound 6/5/6, 20/23 undecided).
   Concrete curves attached to individual ratios.
4. **The document's genus-2 strand** (degree bound 8–292, Theorem 9.6,
   curves through nodes). **Absent at the pin.** Lives, if anywhere, in the
   unreleased `g2/G2.md` (§A.4).

### A.2 The six hard B rows: pin state vs doc state

| Row | Pin state (committed table) | Doc state (conductor-reported) |
|---|---|---|
| (11165, 7548) | OPEN; "another closure" X9 case-split at partner (18713, 3617), Magma MWSI + Cassels–Tate, step 3 one program (`build_table.py:39-52`) | Open; needs 4-/8-descent, L-value, or Theta4 extension |
| (12204, 9853) | OPEN; "another closure" X9 at (22057, 2351), TwoPowerIsogenyDescentRankBound 0 (`build_table.py:39-52`) | Counted closed (conditional on rank E_τ₁ ≤ 1, Magma-only bound 1); also listed as needing a second proof |
| (13899, 1180) | OPEN; "another closure" X9 at (15079, 12719), #TwoSelmerGroup = #E[2] or TPID 0 (`build_table.py:39-52`) | Open; needs genus-2 rank bound ≤ 1, then Chabauty–Coleman + MW sieve |
| (12703, 2767) | OPEN in the committed table | Closed by the mirror lemma |
| (12201, 7360) | OPEN in the committed table | Closed by two-map DM with exact interval height bounds |
| (13348, 3795) | OPEN in the committed table | Closed by two-map DM with exact interval height bounds |

Condition counts: 188 rows keep a condition in the ≤ 9000 block only; total
**285** (`census_extended.txt:43`). Off-locus rows: 17,636 (11,712 + 5,924,
arithmetic checks). Three G3 closures "hold with gaps (tier D)"
(`experiments/census-extended/README.md:9`, `reviews/review_refx9k.md:167`).

### A.3 Lemma F / Lemma P / Theorem D / L5 — verbatim locations and conflation warnings

- **Lemma F.** No statement named "Lemma F" at the pin. Document claim:
  fibre Jacobians split into elliptic and genus-2 pieces with forced
  multiplicities 4/2/2/1/1, 20 isogeny classes. Closest pin material: 12
  elliptic quotients (`docs/G1_FULL_SYSTEM.md:196`); multiplicity table
  1/2/2/2/4 (`docs/G1_FULL_SYSTEM.md:223-231`, older 12-quotient language).
  **Warning:** the pin table contradicts the document's table; do not use
  the document's table until `ms/LEMMA_F_NOTE.md` is supplied.
- **Lemma P (mirror map).** Not found at the pin as a lemma. The partner map
  exists as identities only: `CensusPartners.lean:9`,
  `docs/G1_FULL_SYSTEM.md:239,48`. Document claim (from its pitfalls): a
  claimed √2-twist of the partner map was wrong; it is a ℚ-automorphism
  (Lemma P). **Warning:** verify every map exactly over ℚ; the √2-twist
  error is the documented failure mode.
- **Theorem D (repo sense).** Class-descent statement,
  `docs/LAST_PAIR.md:204-222`. This is the repo's "Theorem D".
- **Theorem D (document sense).** Density O(X²/√log X), claimed as a special
  case of Loughran–Smeets 2016 Theorem 1.2. **Not found at the pin** (only
  `experiments/genus3/session/NOTE_2026-11-27.md:103`, saying
  Loughran–Smeets "gives nothing", plus the M1 density model
  `MOONSHOT_M1.md:322`, explicitly a model). Loughran–Smeets Theorem 1.2's
  statement was verified as read (two agreeing extracts, §8.2); its
  application to this Theorem D is **not** verified and needs the Δ = 1/2
  computation. **Warning:** the two "Theorem D"s are different statements;
  citing Loughran–Smeets does not establish the repo's class-descent
  statement, and vice versa.
- **Law L5 (a third thing).** 5-adic local law, verbatim
  `experiments/research-pairing/round16_moonshot/ll5_note_and_guide/LL5_NOTE.md:58-72`:
  tuples (−,+,+,−) / (+,−,−,+) pass at 5 iff 25 | m²+n². Lean
  `LocalLawFive.lean`, tier C + script check, two tuples only. **It does
  not force any Selmer rank.** **Warning:** the document's "Theorem D's law
  L5" is a misattribution conflating all three items in this section. L5
  must not be cited as a Selmer-forcing precedent for target A.
- **Congruent-number analogy.** Not found at the pin as a worked analogy;
  literature assessment in §3.2 (distributional / bounded-ω only).

### A.4 0.8.4 / pin-moved status

- **0.8.4 exists on the remote (strand 1, via ls-remote); no v0.8.4 tag
  exists on the remote.** Remote HEAD is `d477b59` ("Release 0.8.4:
  verification and labelling only: a verified build of the census closures
  and the capstone, Fisher's Theta_4 rerun, tiers relabelled [full ci]").
  Diffstat pin → `d477b59`: **102 files, 8236 insertions, 350 deletions**
  (not reviewed in depth by either strand).
- The wall document's "Released: 0.8.4" therefore describes a **newer state
  than the pin**. None of 0.8.4's claims (verified build, Theta4 rerun,
  tier relabelling) may be imported into pin verdicts — in particular, the
  deep-dive synthesis's open gaps (no first-hand kernel verification;
  Fisher-conditional Magma tier; labelling pass outstanding) stand at the
  pin regardless of what 0.8.4 reports. A re-pin to `d477b59` and a review
  of its 102-file diffstat is a separate task; it is not done here.
- **The pin has therefore moved** since the deep-dive synthesis (which
  re-verified remote HEAD = pin on 2 Dec 2026). This report's verdicts are
  pinned at 0f3cc52 and do not speak for `d477b59`.

### A.5 Unreleased notes — status and exact files the owner would need to supply

`git ls-tree -r` at the pin (5004 entries) contains **none** of: `G1E.md`,
`G2.md`, `MS.md`, `LEMMA_F_NOTE.md`, `PRIOR.md`, nor the directories `g1e/`,
`g2/`, `ms/`, `next/`, `prior/`, nor any round-23 bundle. The following are
**not in the repo at the pin** and would need to be supplied from the
conductor's workspace before the targets that depend on them can be checked
or started:

1. `G1E.md` — genus-1 classification, second route, 1,977-line check
   (needed for C's transfer check, §5, and for the "geometric half" claim).
2. `g2/G2.md` — degree bound, degree-8 status, Theorem 9.6 (H⁰(Z, S²Ω_Z) = 0),
   curves-through-nodes move (needed for D, §6; C does **not** need it).
3. `ms/MS.md` + `ms/LEMMA_F_NOTE.md` — Lemma F / Lemma P, 20 isogeny
   classes, E_08 / E_0L / E_τ₁ models, open-row records including the
   factor-2 sextic warning (needed for A, §3, and Q2, §8).
4. `next/prior/PRIOR.md` — 3 Dec prior-art search (needed to audit the
   document's routes 7–11 and the literature claims attributed to it).
5. **Round-23 bundle** (audited 4 Dec) — E_08 / sextic / E_τ₁ computations,
   2-cover search to 1e6, RankBounds timeout transcripts (needed to
   reconcile B's pin-vs-doc states, §4).

Until these are supplied, every claim resting on them stays
conductor-reported, tier D, and outside pin verdicts.

### A.6 Surface invariants — in-tree vs derived vs read-directly

- In-tree: `MOONSHOT_M3.md:43-44` — degree 64, 256 nodes, q = 0, pg = 111,
  K² = 576, c₂ = 768, simply connected, quoted from Auel–Singer.
- (ℤ/2)^8-cover of ℙ² branched on nine lines: `G1C.md` §1/§2.2 — see the
  degree correction in §8.2 (degree-64 map; sign-change group order 256).
- **b₂ = 766 is NOT stated at the pin** (derivable arithmetically from
  c₂ = 768, q = 0, π₁ trivial — label as **derived** wherever used). It is
  stated in Auel–Singer Theorem 3, read directly (§8.2).
- Degenerate points exist: `docs/G1_FULL_SYSTEM.md:48-50`, `docs/BARRIER.md`,
  `scripts/degenerate_squares.py` (m ≤ 1000). This is the standing constraint
  on any obstruction argument for projective Ṽ — and, per §8.2, it does not
  extend to U.

---

*End of report. No new mathematics is claimed as proved. All repo citations
are file:line at pin 0f3cc52 as reported by the repo-grounding strand; all
literature citations carry the literature strand's read-directly /
second-hand labels, preserved without upgrading. SPECULATIVE passages are
fenced and must not be quoted as findings.*
