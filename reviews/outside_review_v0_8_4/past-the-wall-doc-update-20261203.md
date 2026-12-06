# PROPOSED update to "Magic squares of squares: past the wall" (Dec 3, 2026)

**PROPOSED — do not apply without the owner's approval. Written by an AI model
(coordinator synthesis of strands 1–4, pin d477b59). Not read by a person.
Tier D throughout. The original wall-doc files were NOT edited. Every replacement
below carries its evidence status; items marked PARTIAL/UNADJUDICATED come from
strand 1's incomplete report and must not be quoted as settled.**

Source synthesis: `past-the-wall-pushthrough-d477b59.md` (same folder).

## 1. Status table — replacement rows

- **Genus 1 (G1E):** replace "Tier D; two routes, the second checked independently
  on 1,977 lines" with: "Tier D, conditionally. Route (a) (generic line, Lemma D)
  avoids the degree bound honestly as written; Lemma D degree premises (78/64/233/191)
  verified from the pin tensors. The 1977-line run is bundle-prose only — no scripts,
  logs, or certificates in the bundle or the repo at d477b59. Tier C blocked by
  person-read alone; tier B blocked by the absence of any Lean formalisation or
  archived computation." (Strand 2.)
- **Genus 2 (G2, running):** replace with: "Tier D, in progress. 292's sole source
  is G2 §6 (scripts missing, absent from the repo); forms match G1-B at γ=0, S1=0
  table exact, full table numerically corroborated, exact certificate missing.
  Degree ≥8 theorem is sound-conditional (Lemma CB's dominance paragraph is garbled
  and must be rewritten; K2/PL have unproved inputs; degree-6 eliminations are
  unrunnable prose). Degree 8: 34/81 excluded by the bundle's own accounting, 47
  open. Degrees 9–292: no elimination argument exists." (Strand 2.)
- **Fibre arithmetic (Lemma F, Lemma P):** replace with: "Tier D, unreleased.
  20 classes confirmed in structure (16 elliptic + 4 genus-2, 39 atoms, dimension
  check 49). All 16 elliptic j-functions computed exactly, twice independently:
  15 distinct, only E_08=E_LU shared, none constant/isotrivial (E_a/E_b labels
  swapped between the two computations — quote the pair, not individual labels,
  until atoms.py is read). Genus-2 non-isotriviality proved exactly at
  specialisations (two methods). F2 exactness, hidden twist isomorphisms, and
  generic ranks remain unproved/uncomputed. Mirror map is a Q-automorphism
  (partner-map √2-twist claim withdrawn in MS §12.4)." (Strands 1, 3.)
- **Density (Theorem D):** append: "L5 proved at tier D (algebra checked); sieve
  bound proved-given a second-hand sieve citation; Δ=1/2 identification
  proved-given-X (fibre analysis + Loughran–Smeets hypotheses unverified).
  Pairing conjecture OPEN. DGH uniform Mordell is rank-dependent and must not be
  cited as rank-free. PRIOR B.3 ('two open census rows') is stale — predates the
  six-rows correction." (Strand 3.)
- **Census / Extended census rows:** append to the correction paragraph:
  "Tag v0.8.4 exists (lightweight, at d477b59). CI #112 + research #16 Success at
  run level; job-level detail unknown (signed-out read). Fisher '34 of 34' is
  documented in-tree (rerun_0_8_4/README.md, five Fisher curves only)." (Strand 4.)

## 2. "What we tried" — row 2 correction (PROPOSED, keep the rest)

Replace row 2's "Why it stops" with: "No obstruction for rational points from any
finite subgroup of Br(U) beyond Br(Ṽ), per Harari's formal lemma as read in
authoritative secondary form (primary text unread, paywalled). Full 'Br(U) dead'
is NOT established: Br(U)/Br(Q) finiteness is unverified and the degenerate-point
approximation step is not source-verified. The étale Brauer–Manin leg and the
integral/strong-approximation role of Br(U) are untouched by the lemma. The
transcendental leg is not a separate leg for the rational Hasse question in the
finite-subgroup sense." (Prior Selmer report; NOT re-verified by strand 3 —
Harari remains unread there. Keep the label "secondary reading" attached.)

## 3. Targets A–F — replacement ranking and wording

- **A:** replace the feasibility cell with: "STILL BLOCKED as an unconditional
  theorem. Two independent Selmer constructions agree it is dead unconditionally
  for E_08 within tested scope. The Schinzel-conditional p:2 statement is now
  precisely conditioned (strand 1 completed): Part 2 §§3–4 containment/counting
  are correct, but equalities need one unproved size lemma and the unproved
  torsion pull-back assumption; Schinzel/Bunyakovsky only for infinitude. A
  23-ratio cross-check CONFIRMED our descent script overcounts the bound by
  exactly 2 on some rows (joint local conditions; drop selector undetermined);
  S1 and hard-row numbers are UNCHANGED under the corrected matrix bound, but
  the 11/11 validation survives only relabelled (both-odd convention swap
  verified numerically). Quote the matrix bound, not S, and state the
  convention on the (947,459) instance." (Strands 1 + prior.)
- **B:** replace with: "Hardening only. All six hard rows already have tier-D
  closures with gaps. Second proofs: row 3's curve is corrected (no leading 2;
  only t=±1 lift) and its descent must be redone on the correct model; row 2's
  rank≤1 is Magma-only (no alternative certifier in-tree); row 1 is rank 0-or-2
  undecided. All blocked by missing Magma/PARI." (Strand 4.)
- **C:** replace the feasibility cell with: "DROP/RESHAPE. Projection to P³ gives
  a singular degree-64 image; the M3-12 rational-curve list does not transfer to
  it as a complete removal list; no singular determinant theorem exists. No
  concrete next computation closes C." (Strand 3.)
- **D:** replace with: "PARTIALLY PUSHED. A tier-D written programme exists
  (conditional d≥8, corroborated 8–292 bound, degree-8 campaign 34/81), but no
  degree is fully closed and degrees 9–292 are untouched. Payoff is geometric
  completeness only — finishing genus 2 can never change the arithmetic
  (Faltings). Resource D on that value alone." (Strand 2.)
- **E:** append: "NOT YET CHECKED in this push-through (mini-sweep undelivered).
  Prior status stands: general-rank program and batch certificate generator do
  not exist." (Strand 1 unfinished.)
- **F:** replace with: "PARTIALLY PUSHED. Elliptic isotrivial leg closed at tier D
  (15 distinct non-constant j-functions). Surviving legs: generic ranks /
  Shioda–Tate over Q(r) (uncomputed — needs PARI/Sage/Magma) and exact genus-2
  non-isotriviality over Q(r) (exact at specialisations only). Fibration/cover/
  Brauer legs remain dead on the evidence stated." (Strands 1, 3.)
- **Ranking (revised):** A-conditional (only if the size lemma + pull-back gaps
  close) and F-rank first as cheap checks; B hardening next only if Magma/PARI
  access is decided; D on geometric value alone; C dropped; E only if a
  counterexample hunt is wanted and its tools are built.

## 4. "The open rows" — replacement row texts

- **(11165, 7548):** append: "E_08 model/bad primes confirmed exactly; torsion
  Z/4×Z/2 unverified; rank≤2 via 2-descent+Cassels–Tate is doc-only here
  (rank_second.py needs PARI, no committed output for this row); Magma bound 2 is
  Magma-only. The prior dim Sel²=6 figure is an S-value from a script whose
  Sel² identity fails in general — provisional. Second proof needs a 4-/8-descent
  or L(E,1)≠0 + Kolyvagin, or Θ₄ extended to full-2-torsion curves (does not
  exist in-tree)." (Strand 4; strand 1 partial.)
- **(13899, 1180):** replace the genus-2 polynomial sentence with the CORRECT
  model: "y² = (t²+1)(1392400t²+193182201)(194574601t²−65603280t+194574601)
  (NO leading 2; the printed 2× version is its quadratic twist by 2, a different
  curve). Known points t=−1,0,1 and two at infinity are points of the correct
  curve, not of the twist; t=m/n is a point of the twist only. Only t=±1 lift to
  the fibre curve (twist class (2,1,2)). ROUND23's started descent was on the
  twist and must be redone on the correct model. The Q(i) 'two covers' claim is
  absent from the repo tree (doc-only)." (Strand 4.)
- **(12204, 9853):** append: "E_τ1 models confirmed identical (shift plus scale,
  equal j). Rank≤1 rests SOLELY on Magma TwoPowerIsogenyDescentRankBound=1 — no
  script/transcript in tree or bundle. The single most consequential missing
  certificate: a non-Magma rank-≤1 proof (complete 2-descent + Cassels–Tate in a
  PARI environment, or a Fisher/Θ₄ computation for this curve)." (Strand 4.)

## 5. Brief for a breakthrough attempt — replacement success criteria

1. **Uniform Selmer (A):** FIRST close the two gaps in Part 2 §§3–4 (size lemma;
   torsion pull-back) AND the corrected Selmer comparison (23-row discrepancy,
   convention question, corrected dims). Only then state the conditional p:2
   theorem. Success criterion unchanged otherwise.
2. **Generic structure (F):** replace with: "Compute generic Mordell–Weil ranks
   over Q(r) (Shioda–Tate) for the 20 Lemma F classes. Isotriviality is settled
   for the elliptic classes; do not redo it. Success: a class of generic rank 0,
   or a proof that none exists."
3. **Paucity (C):** replace with: "DROPPED as a citation route. Do not brief
   Salberger/projection work unless a singular determinant theorem is first
   identified in the literature."
4. **Counterexample watch:** unchanged. Add: "Any genuine rational point found
   anywhere is checked exactly and reported first, before anything else. No
   genuine point was found in this push-through."

## 6. Sources — append

- "Push-through review, pin d477b59 (Dec 2026, tier D, strands 1–4; strand 1
  incomplete with placeholders — see synthesis §2): strand reports and scripts
  in `reviews/` (past-the-wall-pushthrough-d477b59.md). NOTE_4DEC_PART2.md
  (other agent, tier D, programs not uploaded; §§3–4 hostile-read in part only)."
- "Correction: the workspace copy of E08_SELMER_NOTE.md is older than the
  round23 copy (pointer line to §2 added there); do not treat it as current."
