> Integrator's note (conductor, run 15): committed with the prior-art corrections that rest on it (docs commit after 2a58aee). Its rows on the research session's round 9 (Theorem T2, Theorems P and Q, the three-prime folders) refer to material that was not yet published when it was committed; that material is integrated later in run 15 (I15b: `experiments/research-pairing/nine_two_primes_all/`, `nine_three_primes/`; Theorems P and Q there are now called N3-P and N3-Q), with the §3.5 texts applied; paths under /home/claude/... are the reviewer's working copies. Written by an AI model, not read by a person.

# z35: prior-art audit for the centre-prime results

Written by an AI model (z35), not read by a person.

Started Sat Nov 28 18:55 UTC 2026 (`date -u`).

## Progress

- 18:55 cloned github.com/uwe-schwarz/magic-squares-of-squares into /home/claude/untrusted/z35/ (29 commits,
  2026-08-20 to 2026-08-27 by git dates). GitHub API not enabled for this session, so push dates could not be
  read; dates below are git author/committer dates (set by the committer, not independently verifiable).
- 19:20 read uwe-schwarz: two-block-exponent-one.md (nine squares, e = p^k q^l all exponents, written proof,
  Fermat descent + two hand 2-isogeny descents, no PARI), squarefree-semiprime.md, hourglass-sunit.md (seven-square
  111 relations: denominator-support lemma = our Step U; "every 111/211 relation is orientation-frustrated", which
  implies our S1 rank >= 2), three-block-squarefree.md (squarefree pqr claimed, nine squares), literature-audit.md
  (already cites Voronsbekher on 20 Aug 2026). All first committed 2026-08-20 09:41 +0200 (220c912); the GitHub
  squash merge 34fbe79 (committer GitHub, gpgsig key B5690EEEBB952194, signature time 2026-08-22 23:25:49 UTC,
  key not obtainable here so signature not verified) has 220c912 as ancestor.
- 19:25 Voronsbekher PDF: shell download refused (proxy 403 on zenodo.org); WebFetch of the file link returned
  binary data, the preview is robots-disallowed. Only the record page was read (title, date 13 Aug 2026, v1,
  Univ. Bayreuth, CC BY 4.0, abstract paraphrased, 12 references incl. PARI/GP 2.15, Cremona, Silverman).
- 19:40 MagicNumbers = Ofer Tiber Labs, labs.ofertiber.com/magic-square/ (research.html): documents dated by path
  2026-09-06 to 2026-10-04; two-prime centre p^k q^l (nine squares, primitive) "reconstructed" from an
  "AI-generated, unrefereed external project" (links the uwe-schwarz archive), path dated 2026-09-09; squarefree
  pqr and four infinite three-prime classes claimed (AI-reviewed); exhaustive search to centre root 10^15
  (validation 2026-10-04). Read through WebFetch summaries only (the per-document links load by JavaScript).
- 19:05 extra searches (WebSearch, 6 queries: Voronsbekher title; "ofertiber" MagicNumbers; MagicNumbers two-prime;
  UnsolvedMath NT-036; Zenodo 2026 centre primes; "magic hourglass" prime power 2026; GitHub "center root" two
  primes): nothing further on centre-root prime support. UnsolvedMath NT-036 page: fetch failed (client_error), so
  its comments were not read. MathOverflow 269278 and MathPages kmath511 known only as cited by uwe-schwarz.

## 1. Sources, dated

**A. V. Voronsbekher**, *On magic hourglasses of squares having no centre of prime-power or semiprime type*, Zenodo
preprint v1, doi:10.5281/zenodo.21910218; record created 12 Aug 2026, published 13 Aug 2026; University of Bayreuth;
CC BY 4.0; one version; 12 references (Boyer 2005, Buell 2004, Cain 2019, Conrad, Cremona, Hardy–Wright, PARI/GP 2.15,
Pech 2006, Pierrat–Thiriet–Zimmermann 2015, Robertson 1996, Silverman). **PDF not read**: `curl` from the shell was
refused by the proxy (403, host zenodo.org); WebFetch of `.../files/MagicHourGlassPrimes.pdf?download=1` returned
"[binary data]"; the preview link is robots-disallowed; the API is robots-disallowed. What I have is the record
page (abstract, paraphrased by the fetch tool): no magic hourglass of squares has centre `e²` with `e` a prime power
or a product of two distinct primes; consequence: the centre of a 3×3 magic square of nine distinct squares is
neither `p^{2α}` nor `(pq)²`. The abstract states no primitivity hypothesis and no congruence condition. Method,
only as described by source B (an AI source that read the PDF, `literature-audit.md` and `hourglass-sunit.md` §7):
prime power by distinct `p`-adic valuations of the Gaussian representations; `pq` by reduction to
`A⁴ − 3A²B² + B⁴ = w²` and the rank-0 curve `Y² = X(X+1)(X+5)` (LMFDB 80.a2) by a 2-descent with four terse steps
(B supplies them); "the author also discloses that the elliptic-curve portion was AI-generated and then checked in
Magma and PARI/GP" (B's words; the record page shows no AI disclosure). Status: unrefereed preprint.
A "magic hourglass" (Buell, Cain) = the seven cells other than the middle side cells with the five lines through
them magic; in centred form this is exactly our seven-square configuration `c², c² ± a, c² ± b, c² ± (a + b)`
(the top row forces the third offset to be `−(a + b)`), as B also says.

**B. github.com/uwe-schwarz/magic-squares-of-squares** (cloned at d35c18f into /home/claude/untrusted/z35/; nothing
run). README: "an AI-generated mathematical research project, not a human-authored proof … Nothing here has been
peer reviewed"; Uwe Schwarz disclaims mathematical authorship. 29 commits, git dates 2026-08-20 09:41 +0200 to
2026-08-27 11:03 UTC. Every file below was first committed in **220c912, 2026-08-20 09:41:52 +0200** ("Publish
prime-support research archive"); `hourglass-sunit.md`, `literature-audit.md`, the paper changed again in f330e01
(2026-08-20 21:50 +0200); UNSOLVEDMATH-COMMENT.txt first in 92ad0ea (2026-08-20 10:12 +0200); research/coupled-p2qr-scan
from 8d219c4 (2026-08-22) to d35c18f (2026-08-27); research/prime-power-rigidity from 34fbe79 (2026-08-23). Git dates are
set by the committer; the one server-side anchor is 34fbe79, a squash merge with committer "GitHub" and a gpgsig from
key B5690EEEBB952194 made 2026-08-22 23:25:49 UTC, whose ancestry contains 220c912 (GitHub API not enabled for this
session; GitHub's key could not be fetched, so the signature is **not verified**). Push dates unknown.

| file (first commit) | statement | squares | method, dependencies | stated status / gaps |
|---|---|---|---|---|
| `two-block-exponent-one.md` (220c912) | no primitive 3×3 magic square of nine distinct positive squares has centre root `p^k q^l`, distinct primes, all `k, l ≥ 1` | nine (four offsets `a, b, a+b, |a−b|`; the last step couples the two edge relations) | exceptions per prime (unique non-unit offset, from `block-balance.md`); Fermat `X² + Y⁴ = Z⁴`; quartic `R⁴ − 3R²S² + 4S⁴` via `y² = z(z−1)(z+7)`; block bounds `√3, √2`; mod 8, 16; coupled norm identity (37) ⇒ `μ = 3` ⇒ `y² = t⁴ − 10t² + 1` ⇒ `y² = x(x−2)(x+1)`; both curves by hand (Kummer images, 2-isogeny descent, torsion by reduction at small primes); **no software**; quotes `block-balance.md` §7–10 and `squarefree-semiprime.md` | complete written proof, "No claim of novelty"; no gap stated |
| `squarefree-semiprime.md` (220c912) | centre root ≠ `pq` | nine | trigonometric obstruction on the four offsets | complete; credits Voronsbekher as earlier and stronger (seven squares) |
| `block-balance.md` (220c912) | `p^{2k} < 3M²` for `p^k ∥ e`, `M = e/p^k`; `p^k < M` if `p ≡ 5 (8)`; a dominant block has a unique edge exception, `p ≡ 1 (8)`; ≥ 3 offsets are `p`-units (Step U for nine squares) | nine | Gaussian valuations, exact quotients, Legendre conditions | written; no novelty claim |
| `hourglass-sunit.md` (220c912, rev. f330e01) | §2: max of `v_p(h_i)` over the three primitive denominators attained twice (= our Step U); §3: paired six-term Gaussian S-unit form `Σ c_i(x_i − x_i^{-1}) = 0`; §4: coherent orientation ⇒ `g = 1`; "every coefficient-111 [and 211] relation has a frustrated orientation cycle"; §5: prime power excluded; two blocks with all indices balanced/extreme give no 111 relation | seven (111) and the 211 sub-relation | unique factorisation, size bound on `K = R̄n`, four unit vectors summing to 0; §5 the curve 80 (Voronsbekher's) | "not a proof of global nonexistence … no novelty claim"; §5 credits Voronsbekher |
| `three-block-squarefree.md` (220c912) | three blocks `p^k q^l r^m`, every local index balanced or extreme: impossible; in particular `e = pqr` | nine | §1 all-extreme: Hadamard form, curve `Y² = X(X+1)(X+5)`, 2-descent by hand; 28 classes by trigonometric inequalities, Fermat descent, simultaneous squares, Gaussian quotients, three rank-0 curves; scripts for the finite classification | complete for that regime; "general intermediate-index configurations remain open" |
| `three-block-p2qr.md` (220c912) | `p²qr`: 134 classes, 118 excluded, 16 remain | nine | filters | partial; none of 16 claimed realizable |
| paper `prime-support-restrictions.tex` (220c912, rev. 92ad0ea, f330e01) | Theorem (two-block exclusion), Theorem (three balanced/extreme blocks), Corollary (`pqr`) | nine | index of the above | "AI-generated … not peer reviewed … no priority claim" |
| `literature-audit.md` (220c912, rev. f330e01) | cites Voronsbekher (13 Aug 2026) as earlier for `p^α`, `pq` (seven squares); found no source for arbitrary-exponent `p^k q^l`; MathOverflow 269278 (2017) and MathPages kmath511 for the 111/211 subproblems | — | — | "bounded negative search, not … novelty" |
| `UNSOLVEDMATH-COMMENT.txt` (92ad0ea) | the two claims above, prepared for UnsolvedMath NT-036 | nine | — | whether posted: unknown (NT-036 page did not open) |

**C. MagicNumbers** (Ofer Tiber Labs; labs.ofertiber.com/magic-square/ and `research.html`; read through fetch-tool
summaries only; per-document links load by JavaScript and did not open). Document paths dated 2026-09-06 to
2026-10-04. "Two-prime centers are impossible: a reconstructed proof" (`research/autonomous-20260909/PROOF.md`):
nine squares, primitive, `p^k q^l`; the page says the block inequality and the two-prime theorem "were first claimed
by an AI-generated, unrefereed external project" and links the uwe-schwarz archive. Also: squarefree `pqr` (with an
"Ordering gap and repair", 2026-09-09), four infinite three-prime classes, 6 of the 16 `p²qr` classes; exhaustive
search to centre root 10¹⁵ (validation 2026-10-04). Status: AI-generated / AI-reviewed, unrefereed. Later than B and
derivative of it for the two-prime result.

**D. MathPages kmath417** (undated, unrefereed; already in REFERENCES): Proposition 1 (≤ 4 representations, nine
squares, partly in outline) covers `pq` and `p^k`, `k ≤ 4`; the "more than two primes" sentence is unproved there.

**E. Searched, nothing further**: 6 WebSearch queries (§Progress); arXiv/Zenodo/GitHub hits were Cain 2019, Woll 2018,
Hill 2025–26, Rome–Yamagishi, Auel–Singer, unrelated prime-magic-square records. UnsolvedMath NT-036 not readable.

## 2. Table (our results × earliest outside source)

All our dates are 27–28 Nov 2026 (git, int15: Theorem S dcb1de8 2026-11-28 05:41 UTC; review z22 / Lemma R1
be81e81 06:57 UTC; S1, S2, Proposition N 59077cf 14:47 UTC; FewSplitPrimes.lean c5a93de 15:31 UTC; Theorem 124
bae7c84 17:38 UTC; T2, P, Q 5b71f6b 18:54 UTC, not public). Every outside source below is 3+ months earlier.

| our result | earliest outside source (date; status) | statement there vs ours | method | what remains ours |
|---|---|---|---|---|
| Lemma R1 (Lean, `FewSplitPrimes`): seven squares, `c` with ≤ 1 prime `≡ 1 (4)`, no primitivity/distinctness | A, Voronsbekher, 13 Aug 2026 (preprint, unrefereed; EC part AI per B) | same for prime powers (`e = p^α`, hourglass ⇒ nine squares); ours = A + the classical division by 2 and primes `≡ 3 (4)` (whether A states it: not seen); also B `hourglass-sunit.md` §5 (20 Aug) | same (distinct `p`-adic valuations; z22's route) | the kernel-checked proof; the hypothesis-free form; the `BrunoriStatement`/`OpenStatement` corollaries |
| Theorem S1 of round 8 (rank ≥ 2) | B `hourglass-sunit.md` §4, 20 Aug 2026 (AI, unrefereed) | stronger there: coherent ⇐ rank 1 (if `y_x/i = ±μ^{n_x}`, `μ = ∏(π_j/π̄_j)^{m_j}`, then `sign α_{x,j} = sign m_j · sign n_x`), and B claims no 111 relation of three distinct offsets is coherent; equal offsets die by Fermat–Euler. Prime-power case: A (13 Aug) | different (ours: Gauss's lemma in `ℤ[i][Z]`; B: `K = R̄n` size bound, then four unit vectors summing to 0) | a second, different proof only; statement implied by B's claim (not checked) |
| Theorem S2, `e = pq`, seven squares | A, 13 Aug 2026; for nine squares D (undated, outline) and B `squarefree-semiprime.md` (20 Aug) | same | different (ours: rules C, L, F: Fermat–Euler, a sine product identity, Fermat `X⁴ − Y⁴ = Z²`; A: quartic and curve 80.a2) | a different, elliptic-curve-free proof |
| two-prime classification, seven squares (Step U, shapes 2a/2b, divisibilities, rules C L F I P Q E; 1,654 / 845 open supports, `k, l ≤ 6`) | B `hourglass-sunit.md` §2 (Step U = its denominator-support lemma) and §5 (balanced/extreme supports closed), 20 Aug 2026 | B has Step U and one sub-family (all coordinates in `{0, ±k} × {0, ±l}`, closed by our F and L too); not the shapes, rules I/P/Q/E, the `p²q` reduction or the table. The two-prime case for seven squares is open in A, B, C | Step U same (valuations); rest not found | the classification, rules I, P, Q, E, the counts, the `p²q` reduction (not found in A–D; bounded search) |
| Theorem 124 (nine squares, two primes, `k, l ≤ 124`) | B `two-block-exponent-one.md`, 20 Aug 2026 (AI, unrefereed); C restates 9 Sep 2026 | weaker (bounded) than B's all-exponent claim | different (2^n ± 1 table to n = 248, PARI `isprime`, pattern-BB evaluations; B: hand descents) | an independent, reviewed, computation-backed route in the bounded range |
| Theorem T2, round 9 (all exponents) | B `two-block-exponent-one.md`, 20 Aug 2026; C 9 Sep 2026; D in words | same (B: distinct primes, primitive, nine squares) | partly the same, partly different: both use the two edge relations together through exact identities with integer cofactor (B's (34) ~ our Lemma X; B's quotient lemma in `block-balance.md` §9); endgame differs (B: norms ⇒ `y² = t⁴ − 10t² + 1`, 2-isogeny descent; ours: Lemma H precision, sizes, `p^{2g} ∣ 2^n ± 1`, no curve) | a second proof with a different endgame (unreviewed by the conductor's reviewers); not the statement |
| Theorem P, round 9 (no `±v_a ± v_b ± v_c ± v_d = 0`, any number of primes) | B `three-block-squarefree.md` §1, 20 Aug 2026 (three blocks all extreme ⇒ impossible); the quartic `y² = T⁴ − 3T² + 1` is A's | B has the all-vertex case for exactly three blocks; ours is stated for any number of primes and any signed zero sum (not seen in B in that form; B's §17 block transfer not compared) | same curve (conductor 80); ours by PARI `ellrank`, B by hand | the general form, as far as read |
| Theorem Q, round 9 (no `±v_x ± v_y ± v_z = 0`, `2v_x ± v_y ± v_z = 0`) | 111 part: our own rules L, F; 211 part: B §4 proves a different, incomparable condition (incoherence); MathPages kmath511 poses the 211 subproblem | not the same statement in B | different | the statement as stated (not found) |
| squarefree `pqr`, nine squares (open for us: 76 supports) | B `three-block-squarefree.md`, 20 Aug 2026; C (with a gap "repaired", 9 Sep 2026) | B and C claim it proved; stronger than ours | B: 28 classes by exact arguments, three rank-0 curves | nothing beyond our partial reduction and searches; B's proof must be read before we say "open" without qualification |
| Theorem S (finitely many for fixed S, ESS) | B `hourglass-sunit.md` §3 has the S-unit equation, 20 Aug 2026, without a finiteness theorem; Kepler71 notes (already cited) for a cell-based variant; B's Faltings finiteness for 10 of 16 `p²qr` classes (25 Aug) is a different statement | not found | — | the statement and constant, as far as read (a routine use of ESS) |
| Proposition N (good primes) | none found in A–D (C lists other local-method limits, e.g. "Crossed 5:6 is locally soluble", 9 Sep, on another object; not compared) | — | — | as before |

## 3. Replacement text

### 3.1 `experiments/research-pairing/sunit_r2/PRIOR_ART_S.md`, lines 44–77 (§2), replace the whole section by

```
## 2. Prior art for "the centre cannot be a prime power / needs three primes"

Rewritten in run 15 (28 November 2026) after review z35, which found three outside sources that the searches of
rounds 7 and 8 and of reviews z22, z27 and z33 missed (`reviews/review_z35.md`, or the conductor's copy of its
report). Written by an AI model, not read by a person. No priority is claimed for anything in this folder.

2.1 **V. Voronsbekher**, *On magic hourglasses of squares having no centre of prime-power or semiprime type*,
Zenodo preprint v1, doi:10.5281/zenodo.21910218 (published 13 August 2026; University of Bayreuth; unrefereed).
Only the record page was read (the PDF could not be opened from the session). As summarised there: no magic
hourglass of squares has centre `e²` with `e` a prime power or a product of two distinct primes; hence the
centre of a 3×3 magic square of nine distinct squares is neither `p^{2α}` nor `(pq)²`. A magic hourglass of
squares is the seven-square configuration of this note (three lines through the centre). Its method, as
described by 2.2 (not checked here): distinct `p`-adic valuations for `p^α`; for `pq`, `A⁴ − 3A²B² + B⁴ = w²`
and the rank-0 curve `Y² = X(X + 1)(X + 5)` (LMFDB 80.a2), the elliptic-curve part disclosed by the author as
AI-generated and checked in Magma and PARI/GP. **So the prime-power case of Theorem S1 (Lemma R1, after dividing
out 2 and the primes `≡ 3 (mod 4)`, which divide every root of a configuration) and Theorem S2(d), `e = pq` for
seven squares, were stated and proved there earlier.** S1's proof (Gauss's lemma) and S2(d)'s (rules C, L, F;
no elliptic curve) are different; R1's valuation proof is of the same kind as Voronsbekher's.

2.2 **github.com/uwe-schwarz/magic-squares-of-squares** (AI-generated, "not a human-authored proof", unrefereed;
every file cited here first committed on 20 August 2026, commit 220c912; read in a clone by z35, not run):
- `research/prime-support/hourglass-sunit.md`: for three pairwise distinct positive offsets in a relation with
  coefficients {1,1,1} (this note's configuration) or {2,1,1}: the largest `p`-adic valuation of the three
  primitive denominators occurs twice (Step U of S2); the paired Gaussian S-unit equation; and every such
  relation is "orientation-frustrated". A configuration whose three circle points lie in `±i⟨ξ/ξ̄⟩` is
  orientation-coherent, so that claim implies Theorem S1 and its rank form (equal offsets are excluded by
  Fermat–Euler). §5 closes the two-prime supports whose coordinates are all in `{0, ±k} × {0, ±l}`.
- `research/prime-support/two-block-exponent-one.md`: no primitive magic square of nine distinct squares has
  centre root `p^k q^l` for any `k, l` (a written proof that couples the two edge relations, so nine squares
  only; Fermat's descent and two 2-isogeny descents by hand). It does not treat seven squares.
- `research/prime-support/three-block-squarefree.md`: no centre root `pqr` (nine squares).
2.3 **MagicNumbers** (Ofer Tiber Labs, labs.ofertiber.com/magic-square/; AI-generated, unrefereed; documents dated
September–October 2026): restates the nine-square two-prime exclusion, "reconstructed" from 2.2. Later than 2.2.

2.4 **MathPages kmath417** [the text of the former 2.1, unchanged].

2.5 **multimagie.com** [the former 2.2, unchanged]. 2.6 **Bremner, Kepler71** [the former 2.3, unchanged].

2.7 **Not found in 2.1–2.6** (a bounded search, not a novelty claim): Theorem S2's shapes (2a), (2b) with their
divisibilities, rules I, P, Q, E, the table of open supports, and the reduction of `e = p²q`, all for seven
squares, where the two-prime case is open in every source read; the finiteness statement of Theorem S (2.2 has
the S-unit equation, not a finiteness theorem). Searches: those of round 8 (below), review z27 §5, review z33 §4,
and review z35 (six queries; the uwe-schwarz clone; the Zenodo record; the MagicNumbers index). [Keep the list of
round-8 searches, former lines 70–77, with "Rabern's" corrected to "Woll's" as in line 72.]
```

### 3.2 `LEDGER.md`

- **Line 44** (Lemma R1 in Lean), after "the proof follows z22 (valuations over `ℤ[i]`)." insert:
  > Prior art (review z35): the statement for prime powers, for seven squares and so for nine, is in V. Voronsbekher,
  > Zenodo preprint doi:10.5281/zenodo.21910218 (13 August 2026; unrefereed), by distinct `p`-adic valuations (as
  > described by a second source; the PDF was not read); R1's form follows from it by dividing out 2 and the primes
  > `≡ 3 (mod 4)`. This repository's part is the kernel-checked proof and the two corollaries.
- **Line 98** (Lemma R1, tier C): replace "read by no person; no source found; kernel-checked since run 14" by
  > read by no person; earlier in V. Voronsbekher's Zenodo preprint (doi:10.5281/zenodo.21910218, 13 August 2026,
  > unrefereed) for prime-power centre roots, up to dividing out 2 and the primes `≡ 3 (mod 4)` (review z35);
  > kernel-checked since run 14
- **Line 103** (S1), after "one unstated step and the rank-2 remark completed)." insert:
  > Prior art (review z35): the prime-power case is Voronsbekher's (Zenodo, 13 August 2026); the rank statement is
  > implied by the stronger claim of github.com/uwe-schwarz/magic-squares-of-squares (`research/prime-support/
  > hourglass-sunit.md` §4, 20 August 2026; AI-generated, unrefereed, not checked here) that no relation among three
  > distinct offsets is orientation-coherent. The proof here is different.
- **Line 104** (S2), after "text fixes applied)." insert:
  > Prior art (review z35): `e = pq` for seven squares is in V. Voronsbekher, Zenodo doi:10.5281/zenodo.21910218
  > (13 August 2026, unrefereed; by a rank-0 curve of conductor 80, as described by a second source), earlier and
  > by a different proof; Step U is the denominator-support lemma of github.com/uwe-schwarz/magic-squares-of-squares
  > (`hourglass-sunit.md` §2, 20 August 2026; AI-generated), whose §5 also closes the supports with coordinates in
  > `{0, ±k} × {0, ±l}`. The shapes, rules I, P, Q, E and the table were not found there; the two-prime case for
  > seven squares is open in these sources too.
- **Line 106** (Theorem 124): replace "Prior art: MathPages kmath417 claims … no claim that it is new." by
  > Prior art (review z35): weaker than an earlier claim. github.com/uwe-schwarz/magic-squares-of-squares,
  > `research/prime-support/two-block-exponent-one.md` (first committed 20 August 2026; AI-generated, unrefereed, not
  > checked here), states the same exclusion for all `k, l` with a written proof (nine squares; the two edge
  > relations coupled; two 2-isogeny descents by hand); MagicNumbers (labs.ofertiber.com, September 2026) restates
  > it. Theorem 124's method (the table of `p² ∣ 2^n ± 1`, pattern BB) is different. MathPages kmath417 states at
  > least three primes `≡ 1 (mod 4)` in outline (its Proposition 1 covers at most `e = pq` and `p^k`, `k ≤ 4`);
  > Voronsbekher (Zenodo, 13 August 2026) excludes `p^α` and `pq` for seven squares.
- When Theorem T2 gets a row: "Prior art: the same statement, all exponents, is claimed with a written proof in
  github.com/uwe-schwarz/magic-squares-of-squares (`two-block-exponent-one.md`, 20 August 2026; AI-generated,
  unrefereed); T2's end game (Lemma H, `2^n ± 1`) differs, its exact identities (Lemma X) have a counterpart there
  (eq. (34)) (review z35)."

### 3.3 `README.md`

- **Line 65**, before "It decides nothing open": insert "The statement is not this repository's: for prime powers
  it is in V. Voronsbekher's Zenodo preprint (13 August 2026, unrefereed), for seven squares; this repository adds a
  kernel-checked proof (`REFERENCES.md`)."
- **Line 69**, at the end: "This is weaker than an earlier claim: an AI-generated, unrefereed archive
  (github.com/uwe-schwarz/magic-squares-of-squares, 20 August 2026) gives a written proof for all exponents (nine
  squares), not checked here. For seven squares, `e = p^k` and `e = pq` are in Voronsbekher's preprint; the general
  two-prime case for seven squares is open in all sources read (review z35)."
- **Line 163**, after "Necessary conditions only.": "The prime-power statement is Voronsbekher's (Zenodo, 13 August
  2026; `REFERENCES.md`)."

### 3.4 `REFERENCES.md`: a new section after line 176

```
## Added on 28 November 2026 (run 15; review z35; read by an AI model through a clone or summarising fetch tools)

| Source | What it holds | Bearing here |
|---|---|---|
| V. Voronsbekher, *On magic hourglasses of squares having no centre of prime-power or semiprime type*, Zenodo preprint v1, doi:10.5281/zenodo.21910218 (published 13 August 2026; University of Bayreuth; the record page read; the PDF could not be opened) * | As summarised from the abstract: no magic hourglass of squares (the seven-square configuration) has centre `e²` with `e` a prime power or a product of two distinct primes; so the centre of a 3×3 magic square of nine distinct squares is neither `p^{2α}` nor `(pq)²`. Method as described by the next row (not checked): distinct `p`-adic valuations; for `pq`, `A⁴ − 3A²B² + B⁴ = w²` and LMFDB 80.a2; the elliptic-curve part disclosed as AI-generated, checked in Magma and PARI/GP. Unrefereed | Earlier than Lemma R1 (prime powers; R1's form after dividing out 2 and primes `≡ 3 (mod 4)`) and than Theorem S2's `e = pq` for seven squares |
| github.com/uwe-schwarz/magic-squares-of-squares (AI-generated, "not a human-authored proof", unrefereed; first commit 220c912 of 20 August 2026, read at d35c18f of 27 August 2026 in a clone; nothing run) * | `two-block-exponent-one.md`: no primitive 3×3 magic square of nine distinct squares with centre root `p^k q^l`, all `k, l` (written proof; hand 2-isogeny descents); `hourglass-sunit.md`: Step U, the paired Gaussian S-unit equation, every {1,1,1} or {2,1,1} relation of three distinct offsets orientation-frustrated; `three-block-squarefree.md`: no centre root `pqr` (nine squares); `three-block-p2qr.md`: `p²qr` reduced to 16 classes; `literature-audit.md` cites Voronsbekher | Earlier than Theorem T2 of round 9 (same statement), stronger than Theorem 124, implies Theorem S1 of round 8, contains Step U and the all-vertex case of Theorem P; claims the `pqr` case open here. Not checked here |
| MagicNumbers (Ofer Tiber Labs), labs.ofertiber.com/magic-square/ and `research.html` (AI-generated and AI-reviewed, unrefereed; documents dated 6 September to 4 October 2026 by their paths; the index read through a fetch tool) * | The two-prime exclusion for nine squares "reconstructed" from the previous row (9 September 2026); squarefree `pqr`; four infinite three-prime classes; no centre root up to 10¹⁵ | Later than the previous row; not an earlier source for anything here |
| MathOverflow question 269278 (2017), as cited by the uwe-schwarz archive (not opened) * | Can the areas of two rational right triangles with unit hypotenuse sum to the area of a third? (the {1,1,1} relation) | Brunori's statement (`Brunori.lean`) in rational form |
| MathPages kmath511, *Discordance Impedes Square Magic*, as cited by the uwe-schwarz archive (not opened) * | The {2,1,1} subproblem: three rational right triangles with a common hypotenuse and areas in arithmetic progression | Relations (R3), (R4) of Theorem Q (round 9) |
```

### 3.5 Round 9

- `ROUND9_NOTES_2026-11-28.md:22`: replace "This is the statement MathPages kmath417 makes in outline; no claim of priority is
  made." by "This statement is not this repository's: github.com/uwe-schwarz/magic-squares-of-squares
  (`research/prime-support/two-block-exponent-one.md`, first committed 20 August 2026; AI-generated, unrefereed, not
  checked here) states it with a written proof for all exponents (nine squares; the two edge relations coupled; two
  2-isogeny descents by hand); MagicNumbers (labs.ofertiber.com, September 2026) restates it; MathPages kmath417
  states it in outline. Lemma H and the end game through `2^n ± 1` differ from that proof; Lemma X's exact
  identities have a counterpart there (its (34)) (review z35)."
- `ROUND9_NOTES_2026-11-28.md:56–58` (Theorem P), add: "Its all-vertex case for exactly three primes is §1 of the
  uwe-schwarz archive's `three-block-squarefree.md` (20 August 2026), by the same curve."
- `ROUND9_NOTES_2026-11-28.md:61` ("Squarefree centre root `p1·p2·p3`: not proved."), add: "(not proved here; the
  uwe-schwarz archive, `three-block-squarefree.md`, 20 August 2026, and MagicNumbers claim a proof; not checked)".
- `nine_two_primes_all/NINE_TWO_PRIMES_ALL.md:21`: replace "What is new here:" by "What this note adds to N9's:" and
  append to the paragraph (line 24): "Neither the theorem nor the exact-identity form of Lemma X is new: see §7."
- `nine_two_primes_all/NINE_TWO_PRIMES_ALL.md:174–175`: replace by "- Prior art (review z35): the theorem, all
  exponents, nine squares, is claimed with a written proof in github.com/uwe-schwarz/magic-squares-of-squares
  (`research/prime-support/two-block-exponent-one.md`, first committed 20 August 2026; AI-generated, unrefereed; not
  checked here), by coupling the two edge relations (exact identities with an integer cofactor, its (34)) and two
  2-isogeny descents by hand; MagicNumbers (labs.ofertiber.com, 9 September 2026) restates it; MathPages kmath417
  states "more than two primes" with an outline that covers at most four representations. Lemma H and the end game
  through `2^n ± 1` are not in that proof. No claim of priority."

### 3.6 Every other `file:line` in int15 with a "no source / not found / new" sentence on these results

| file:line | now says | corrected text |
|---|---|---|
| `CHANGES.md:5` | "No source found proves the two-prime case; no claim that it is new." | "An earlier AI-generated, unrefereed archive (github.com/uwe-schwarz/magic-squares-of-squares, 20 August 2026) claims the two-prime case for all exponents (nine squares); Theorem 124 is weaker (review z35, run 15)." (or leave the run-14 entry and add a run-15 erratum bullet with this text) |
| `REFERENCES.md:174` (last cell) | "… no prior art for Theorem 124 of `research-pairing/nine_two_primes/` (review z33)" | "Nothing on the prime factorisation of the centre or on two-prime centres (review z33); for Theorem 124's prior art see the run-15 rows (the uwe-schwarz archive)" |
| `experiments/research-pairing/ROUND8_NOTES_2026-11-27.md:53–55` | "The prime-power case is Lemma R1 of run 13 (review z22). No outside source found for S1, S2 or the `p²q` reduction" | "The prime-power case and `e = pq` for seven squares are in Voronsbekher's Zenodo preprint (13 August 2026); S1's rank statement is implied by a claim of the uwe-schwarz archive (`hourglass-sunit.md` §4, 20 August 2026); no source found for S2's shapes and rules or the `p²q` reduction (review z35; searches in `sunit_r2/PRIOR_ART_S.md` §2)" |
| `sunit_r1/SUNIT_R1.md:45–48` | "z22 and z27 found no outside source. MathPages kmath417 …" | "- Prior art (review z35): the prime-power statement is in V. Voronsbekher, Zenodo doi:10.5281/zenodo.21910218 (13 August 2026, unrefereed), for seven squares, by `p`-adic valuations; in this repository it is Lemma R1 (z22), kernel-checked. The rank statement is implied by the claim of github.com/uwe-schwarz/magic-squares-of-squares (`hourglass-sunit.md` §4, 20 August 2026; AI-generated, unrefereed, not checked) that no relation among three distinct offsets is orientation-coherent. MathPages kmath417 [rest of the sentence unchanged]." |
| `sunit_r2/PRIOR_ART_S.md:54–55, 65–69` | "for the seven-square configuration no source was found"; "**No source found** for: Theorem S1 …" | replaced by §3.1 above |
| `sunit_theorem/NOTES.md:16` | "No source found; it is easy, and may be known." | "For prime-power centre roots it is in V. Voronsbekher's Zenodo preprint (doi:10.5281/zenodo.21910218, 13 August 2026) (review z35)." |
| `sunit_theorem/SUNIT_THEOREM.md:6` | "No source was found for Theorem S (6 web queries …)" | keep, and add: "Review z35 (run 15): the paired Gaussian S-unit equation of a seven-square configuration is in github.com/uwe-schwarz/magic-squares-of-squares (`hourglass-sunit.md` §3, 20 August 2026), with no finiteness theorem; Theorem S itself was not found there either." |
| `nine_two_primes/NINE_TWO_PRIMES.md:57–58` | "no source found that proves the two-prime case or "at least three primes ≡ 1 (mod 4)"" | "an earlier AI-generated, unrefereed archive (github.com/uwe-schwarz/magic-squares-of-squares, `two-block-exponent-one.md`, 20 August 2026) claims the two-prime case for all exponents with a written proof (not checked here); Theorem 124 is weaker and by a different method (review z35); no "first" claim." |
| `nine_two_primes/NINE_TWO_PRIMES.md:255–256` | "Review z33 searched again …: no source found proves the two-prime case, bounded or not." | "Review z33 searched again (§4) and found none; review z35 (run 15) found the uwe-schwarz archive (20 August 2026), which claims it for all exponents, and Voronsbekher's preprint (13 August 2026) for `p^α` and `pq`, seven squares." |
| `nine_three_primes/NINE_THREE_PRIMES.md:28` | "for (R3), (R4) (`c ± d = 2a, 2b`) it is new in this repository" | "for (R3), (R4) (`c ± d = 2a, 2b`; the {2,1,1} subproblem of MathPages kmath511) it is new in this repository; not found in the sources of review z35" |
| `nine_three_primes/NINE_THREE_PRIMES.md:262` | "and, new here, the curve arguments (Theorems P and Q)" | "and the curve arguments (Theorems P and Q; the all-vertex case of P for three primes is §1 of the uwe-schwarz archive's `three-block-squarefree.md`, same curve)" |
| `nine_three_primes/NINE_THREE_PRIMES.md:268–269` | "… and this note does not prove the squarefree statement either." | add: "The uwe-schwarz archive (`three-block-squarefree.md`, 20 August 2026) and MagicNumbers claim it; not checked here." |
| `nine_three_primes/NINE_THREE_PRIMES.md:274–275` | "prior-art search (… no claim of novelty for Theorems P and Q)" | "a full prior-art comparison with the uwe-schwarz archive (`three-block-squarefree.md`, `hourglass-sunit.md`; review z35); no claim of novelty for Theorems P and Q" |
| `reviews/review_z22.md:323, 335`; `review_z27.md:234–235, 300–301, 407`; `review_z32.md:243–244`; `review_z33.md:106–107, 226, 315` | "no source" / "found nowhere" for R1, S1, S2, the two-prime case | historical records: leave unchanged; add one line to `reviews/README.md`: "Reviews z22, z27 and z33 missed Voronsbekher (Zenodo, 13 August 2026) and the uwe-schwarz archive (20 August 2026); see review z35." |

Not about these results (no change): `review_t4.md:78` (the `SELMER_SQUARE.md` Theorem S1), `review_z22.md:197, 215`
(Theorem S: still not found), `CITATION.cff:32`, `README.md:216`, `LEDGER.md:105` (seven-square `p²q`: open in all
sources). `FewSplitPrimes.lean` docstring makes no novelty claim (optional: one line citing Voronsbekher; needs a
rebuild).

## Final

Bottom line: every centre-prime result of ours has an earlier outside statement except Theorem S, Proposition N,
Theorem Q's 211 part, Theorem P's general form, and the seven-square two-prime classification (shapes, rules I/P/Q/E,
1,654/845 counts, `p²q` reduction). Voronsbekher (13 Aug 2026) has R1 (prime powers) and S2's `pq` (seven squares);
uwe-schwarz (20 Aug 2026, AI) has T2's statement (so Theorem 124 is weaker), Step U, a claim implying S1, P's
all-vertex case, and claims `pqr` (open for us). Distinctly ours: the Lean proof of R1 and its formal-conjectures
corollaries; different proofs of S1, S2(pq), T2's endgame, Theorem 124's computation. Not done: Voronsbekher's PDF
(not reachable), the uwe-schwarz proofs not checked, UnsolvedMath NT-036 comments not readable. Nothing edited in
int15; nothing run from the clone.
