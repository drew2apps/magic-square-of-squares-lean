# Round 8 (27 November 2026, late): Theorem S made explicit in small cases; why good primes kill; curves on X_exc

Written by an AI model, not read by a person. Tiers as in the run-14 rows of `LEDGER.md`; no counts change; nothing was
sent or published.
Each folder is meant to sit under `experiments/research-pairing/` of the repository (main at 25f4e0b) and has its own
NOTES.md with run commands and run times. `../../centre_primes/sunit_r1/` is the coordinator's; `../../seven_squares/sunit_r2/`, `../../local_laws_and_pairings/good_prime_mechanism/` and
`../../exceptional_locus/xexc_curves/` were written by sub-agents (other instances of the same AI model) from the coordinator's briefs and
hints. "Re-run" means the coordinator ran the script from the repository root with `python3 -I` and saw `# matches`.
Nothing else in the sub-agents' folders was checked by the coordinator. Reviewed in run 14 by separate AI agents:
`../../centre_primes/sunit_r1/` and `../../seven_squares/sunit_r2/` by z27 and z28, `../../local_laws_and_pairings/good_prime_mechanism/` by z29, `../../exceptional_locus/xexc_curves/` by z30
(`reviews/review_z27.md` … `review_z30.md`); their text fixes are applied here and in the folders. "Theorem S1" below
is round 8's (`../../centre_primes/sunit_r1/SUNIT_R1.md`), not the Theorem S1 of `SELMER_SQUARE.md`.

| folder | what | re-run |
|---|---|---|
| `../../centre_primes/sunit_r1/` | Theorem S1: the centre root is not a prime power | `s1_check.py` (under 5 s) |
| `../../seven_squares/sunit_r2/` | Theorem S2: not `pq`; the two-prime case classified; what is open; constants; prior art | `s2_setup_check.py`, `s2_rule_checks.py` (4 s), `s2_p2q.py` (2 s) |
| `../../local_laws_and_pairings/good_prime_mechanism/` | priority 2: no uniform mechanism at good primes; Theorem E over ℤ for Lean | `crt_check.py` (5 s), `g2_dist.py` |
| `../../exceptional_locus/xexc_curves/` | priority 3: curves of genus 0 and 1; the conditional statement; generic rank of `E_mix` | none (three long scripts were run once by the sub-agent) |

Priority 4 (z20's list for revision 4) was not started: priorities 1 to 3 did not stall.

## 1. Theorem S, made explicit

"Seven-square configuration": `c = e²`, `c ± a`, `c ± b`, `c ± (a + b)` all squares, `a`, `b`, `a + b` non-zero, primitive.
A 3×3 magic square of nine distinct squares contains one.

- **Theorem S1 (`../../centre_primes/sunit_r1/`, written proof; reviewed by z27 in run 14: holds; only unique factorisation in `ℤ[i]`).**
  No seven-square configuration has a centre root `e` that is a prime power; this corollary is Lemma R1 of run 13
  (review z22), proved there by a valuation count, and kernel-checked in Lean since run 14 by that route
  (`MagicSquareOfSquares/FewSplitPrimes.lean`). S1 proves more: the three circle points never lie in `±i·⟨ξ/ξ̄⟩`
  for one `ξ` prime to `ξ̄`, so (as `y_x ∈ ±i⟨π_j/π̄_j⟩` by step 1 of round 7) they generate a group of rank at least
  2. Proof: the relation is a Laurent polynomial with at most six terms `±Z^n`, antisymmetric under `Z → 1/Z`,
  vanishing at `ξ/ξ̄`; by Gauss's lemma `ξ` divides a non-zero integer of absolute value at most 3.
- **Theorem S2 (`../../seven_squares/sunit_r2/`, written proof by the sub-agent; reviewed by z27 and z28: holds; unique factorisation in
  `ℤ[i]`, Fermat's `X⁴ − Y⁴ = Z²`, Fermat–Euler's four squares, and for rule E PARI's 2-descent).** No seven-square
  configuration has centre root `e = pq`.
- **The two-prime theorem is not proved.** Shown for `e = p^k q^l` by written proofs (tier C, read by no person; reviews z27, z28): every solution has one of two shapes (the
  coordinator's bounding-box argument; its first step is Lemma 3 of `experiments/seven_squares/few_centre_primes_search/NOTES_L4.md`);
  explicit divisibilities and inequalities (`p < 2q^l`, `q < 2p^k`, and more); seven closing rules, one of which uses
  a rank computed by PARI. With `k, l ≤ 6`, 1,654 of the 102,228 supports stay open, 845 up to `σ ↔ σ̄`.
- **First open case `e = p²q`: exactly one support survives** up to `σ ↔ σ̄`, `(2,1), (2,−1), (1,1)`, in two sign
  types. Sign case `ε_a = ε_b` (`2 sin 2θ cos φ = s·sin(θ + φ)`): the relation fixes the direction of `σ⁴`, and
  `s·π⁸ + π²π̄⁶ − s·π̄⁸` is primitive, so `σ⁴ = ±(s·π⁸ + π²π̄⁶ − s·π̄⁸)` (coordinator; the identity is checked in
  `../../centre_primes/sunit_r1/p2q_identity.py`). Sign case `ε_a = −ε_b` (`2 cos 2θ sin φ = s·sin(θ + φ)`): in the same way
  `σ⁴ = ±(π⁸ + π̄⁸ − s·π²π̄⁶)/δ`, `δ = 3` if `Re π⁴ ≡ −s (mod 3)`, else `δ = 1` (review z27). The sub-agent finds two
  genus-one quotients of rank 2 (PARI), so the case is undecided; no solution with `|Re π|, |Im π| ≤ 1500`, any `q`.
- Searches (exact): 0 solutions among 10,731 prime pairs below 2000 with exponents up to 6, and smaller boxes with
  larger exponents. The repository's own search (`seven_search.txt`) has no configuration of this type with centre
  root up to 10⁹: Bremner's square has two full lines through the centre, not three.
- Constants: Evertse–Schlickewei–Schmidt's Theorem 1.1 is as used in round 7; Amoroso–Viada (Theorem 6.2, as read
  through a summarising fetch tool) improves the bound of Theorem S to `2·40^{7500r + 15000}`.
- Prior art: MathPages kmath417 argues in outline for centres with at most four representations (`pq` and `p^k`,
  `k ≤ 4`, for nine squares). The prime-power case is Lemma R1 of run 13 (review z22). [Corrected in run 15 by the
  integrator I15a, an AI model, after review z35:] The prime-power case and `e = pq` for seven squares are in
  V. Voronsbekher's Zenodo preprint (doi:10.5281/zenodo.21910218, 13 August 2026, unrefereed); S1's rank statement
  is implied by a claim of the AI-generated, unrefereed archive github.com/uwe-schwarz/magic-squares-of-squares
  (`hourglass-sunit.md` §4, 20 August 2026 by its git log; not checked here); no source found for S2's shapes and
  rules I, P, Q, E or the `p²q` reduction (review z35; the searches in `../../seven_squares/sunit_r2/PRIOR_ART_S.md` §2).

So what is shown today without conditions is: **the centre root of a 3×3 magic square of nine distinct squares is not a
prime power and not a product of two primes** (the first kernel-checked in Lean since run 14, as Lemma R1; the second a
written proof read by no person (tier C), reviewed by AI agents z27 and z28 in run 14; the `pq` case does not use rule E or PARI;
both statements, for seven squares, are earlier in Voronsbekher's preprint, see the prior-art bullet above). Necessary conditions
only; nothing open is decided. (Since run 14, for nine squares also Theorem 124: the centre root is not
`p^k q^l` with `k, l ≤ 124`; `../../centre_primes/nine_two_primes/`, tier C, a written proof read only by AI agents.)

## 2. Why a good prime kills: there is no uniform mechanism (`../../local_laws_and_pairings/good_prime_mechanism/`)

- **Proposition N (written out as a proof; part (c) quotes Hasse–Weil, as in review z8; reviewed by z29: holds).** For
  coprime `m > n > 0` with `(m, n) ≡ (4, 3)` modulo `M_P = 2³·5³·7²·∏_{p ≤ P, p ∤ 70} p` (`P ≥ 7`), the tuples
  `(2,1,1,7)` and `(2,1,14,2)` of the points `t = ±1` of 4:3 are admissible and locally soluble at every prime up to
  `P`, through the points `(±1, 1)`; infinitely many such ratios have no trivial point; and for `P ≥ 67,583` no good
  prime kills them. So for every finite set of primes there are infinitely many ratios without a trivial point at
  which these two tuples pass every local test at those primes. If every tuple left by the bad primes at such a ratio
  is killed by a good prime, then on this family the two tuples are killed by a bad prime above `P`; a proof of that
  law has to show this (or be global). Whether they survive the bad primes at some ratio of the family is open.
  Checked with the repository's code on 720 of 720 cases and with z29's own exact test on 3,520.
- The covering curve of a tuple has genus 129 (four forms) or 769 (five forms). A good prime can kill a single tuple
  only if `p ≡ 1 (mod 4)` and `17 ≤ p < 67,583` (`p < 66,562` when the points over the branch points are counted); a
  good prime `p ≡ 3 (mod 4)` kills every tuple of the ratio or none, and only if `p ≡ 7 (mod 8)` and `p < 1154`.
- The kill is statistical: each small good split prime kills with high probability because a curve of that genus
  has few points modulo `p`. My first model was corrected by the sub-agent (a Klein four-group acts on the classes;
  `p ≡ 3 (mod 8)` never kills). Computed survival probability of a fixed tuple through the good primes `p ≡ 1 (mod 4)` below 6100: `10^−10.3` if
  every one of them were good for the ratio; weighting each prime by the chance that it is good, `2.2·10^−9`
  (`3.6·10^−7` with the calibration factor 0.79).
- Heuristic consequence: the first tuple that is locally soluble everywhere at a ratio without a trivial point is
  expected for `m` between `3·10⁵` and `4·10⁶`; in all ranges computed so far fewer than `10^−2` are expected. **Under this
  model (primes independent, the density of residual tuples constant in height, kill rates of random residues,
  calibrated on 120 ratios below `p = 300`) the computed absence is what is expected, so it carries little evidence
  either way.** At such a ratio only a global
  obstruction (pairings, higher descent) can exclude the tuple. None was constructed (the direct construction needs
  ratios of about 29,000 digits); a sieve design is written, not run.
- The 25 uncovered ratios (16 partner classes; 8 of the 25, four partner pairs, keep five-form tuples): every one of
  the 136 four-form tuples (80 up to the partner map) is killed first at 17, 29 or 37, and each is killed on `E_mix`
  by the full Cassels–Tate pairing. A "Theorem G on `E_mix`" is not stated (it needs the closed pairing formula on the
  mixed curve); since on `E_08`, `E_LU` the isogeny part captures fewer kills than the full pairing (at 13 of the 25
  ratios), it is not known that it would cover all 25.
- **Theorem E over ℤ** (`THEOREM_E_LEAN_READY.md`): restated with integers, divisibility and Legendre symbols only
  (no `ℤ[i]`, no p-adic numbers), nine lemmas with new proofs, reviewed by z29 (they hold; the boundary case `u = 0`
  is added); equivalent to round 7's Theorem E for integer solutions and to its Corollary E′, narrower than its form
  for locally soluble tuples; decision procedure tested against the
  repository's residual-tuple code (362 of 362 tuples at 6,857 ratios; 50 of 50 at 548 tier-A passers). Hardest
  step for Lean: the 2-adic lemma for `m`, `n` both odd.

## 3. X_exc, conditionally (`../../exceptional_locus/xexc_curves/`)

- Curves of genus 0 found (a search, not a classification): the conics of degenerate squares (128 on X5, all over ℚ;
  256 on X_exc, 128 over ℚ and 128 over ℚ(√2) without rational points) and the exceptional curves over the nodes
  (256 on X5, 384 on X_exc).
- Curves of genus 1: the sixteen "centre 0" curves of Auel–Singer on X5 (`j = 1728`, over ℚ(i), through points with
  nine distinct cells, no real point). On X_exc they have genus 5. Nothing else found in about 1.6 million graphs
  and fibres (mostly a floating-point screen with tolerance 10⁻⁵; the 104 graphs with `b ≤ 8` were recomputed exactly,
  and review z30 recomputed 906 graphs exactly, 0 disagreements); this is a search, not a classification.
- **The conditional statement** (a written proof, tier C, read by no person) follows from Faltings and non-density alone: if every curve of genus at most 1
  over ℚ with infinitely many rational points lies in the locus of repeated cells, Bombieri–Lang gives only
  finitely many primitive magic squares of nine distinct squares. It is routine and not new in substance; the
  cuboid analogue is the remark after Stoll–Testa's question in §7 on curves of genus ≤ 1 (numbered 7.5 or 19
  depending on the version read); it was not found in the part of
  Auel–Singer that could be read. No novelty to claim.
- **Generic rank of `E_mix`**: 1 over ℚ(x) and 3 over the base of X_exc (bounds from computations, tier D; equality by
  Gusić–Tadić's specialisation criterion, arXiv:1211.3851 Theorem 2.2, and PARI's upper bounds at five
  specialisations; the criterion was read and its hypotheses checked by review z30; lower bounds certified exactly by
  z30 at three ratios). `E_mix` occurs four times in the Jacobian of the fibre, so
  Demjanenko–Manin needs rank at most 3: the generic rank is exactly the limit. There is no slack and no uniform
  statement. At 331 exceptional ratios: `E_mix` has rank exactly 3 at 94 by PARI's upper bounds; one of `E_mix ≤ 3`, `E_c1 ≤ 1`, `E_c2 ≤ 1`
  holds at 248 by PARI's upper bounds and at most at 288 (by its lower bounds; review z30). PARI's bounds are not certified.

## 4. Where this leaves the three bets

1. Theorem S: two unconditional statements (prime power, kernel-checked; `pq`, a written proof read by no person), and the next case reduced to one explicit
   equation. The general two-prime theorem needs a new tool for the 1,654 open supports (linear forms in
   logarithms or Chabauty on the curves they define were not tried).
2. Good primes: there is no mechanism at the good primes alone. By Proposition N, for every finite set of primes
   there are ratios without a trivial point at which a tuple passes every local test at those primes, and above
   67,583 no good prime kills at all; so a proof that a good prime kills every residual tuple has to use the bad
   primes above any bound, or be global. Under the model of `../../local_laws_and_pairings/good_prime_mechanism/GOOD_PRIME.md` §4 the data so far
   would look the same if everywhere locally soluble tuples first occurred at height `10⁶`.
3. X_exc: nothing beyond the conditional statement; Demjanenko–Manin has no slack on `E_mix`.

## 5. What I would do next

1. `e = p²q`: both sign cases are reduced (review z27); treat the equations `σ⁴ = ±(sπ⁸ + π²π̄⁶ − sπ̄⁸)` and
   `σ⁴ = ±(π⁸ + π̄⁸ − sπ²π̄⁶)/δ` as curves over ℚ (its points with `π̄` conjugate to `π`); try
   quotients by its automorphisms and Chabauty on a quotient of small rank.
2. Use the fourth line. A magic square has two relations (for `a + b` and `a − b`) sharing `a` and `b`; both supports
   must have one of the two shapes at once. That may close most of the open supports for nine squares even where
   seven squares stay open.
3. Send Theorem S1 to Lean: it is a statement about a polynomial with six terms and Gauss's lemma in `ℤ[i][Z]`.
   (Run 14: its prime-power case, Lemma R1, is kernel-checked by z22's valuation route,
   `MagicSquareOfSquares/FewSplitPrimes.lean`; the rank-one form is not in Lean.)
4. Build the sieve for an everywhere-locally-soluble tuple at a ratio without a trivial point, then apply the ten
   pairings to it: that is the real test of the weak form's global mechanism.
