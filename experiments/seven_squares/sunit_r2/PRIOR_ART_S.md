# Prior art and constants for Theorem S, S1, S2

Written by an AI model, not read by a person. Sub-agent `s2`, 27 November 2026. Every paper was read through an
automated page reader that returns a summary made by a small model, so formulas are "as the reader returned them"
unless marked. Nothing is quoted beyond a short phrase. No computation is involved except the arithmetic in §1.4.

## 1. The constant in Theorem S

1.1 **Evertse, Schlickewei, Schmidt**, "Linear equations in variables which lie in a multiplicative group",
arXiv:math/0409604 (abstract page and PDF opened; the arXiv text does not print the journal reference; Ann. of Math.
155 (2002), 807–836 is from the coordinator's brief, not checked on a page). Theorem 1.1 as returned: `K` an
algebraically closed field of characteristic 0, `Γ` a subgroup of `(K^×)^n` of finite rank `r` (rank is defined for the
subgroup of `(K^×)^n`: there is a finitely generated subgroup `Γ_0` of rank `r` with `Γ/Γ_0` torsion), `a_i ≠ 0`; a
solution of `a_1x_1 + … + a_nx_n = 1` is non-degenerate if no non-empty subsum of the left side vanishes; the number
of non-degenerate solutions in `Γ` is at most `exp((6n)^{3n}(r + 1))`. A remark says it can be improved to
`exp((r + 1)·exp(c_1 n))`. This confirms the statement used in `SUNIT_THEOREM.md` (with `n = 5` and rank at most `3r`
for the subgroup of `(ℚ(i)^×)^5`: the constant `exp(30^{15}(3r + 1))` is right as a use of that theorem).
Earlier bounds listed in its introduction, as returned: Beukers–Schlickewei `2^{9(r+1)}` for `n = 2` (the reader's
figure; I remember `2^{8(r+1)}` in the published paper; not resolved); Evertse `3·7^{4s}` for `n = 2`, `S`-units;
Schlickewei–Schmidt `(2d)^{41n³r}·r^{n²r}` for a group of rank `r` in a field of degree `d`.

1.2 **Amoroso, Viada**, "Small points on subvarieties of a torus", Duke Math. J. 150 (2009) (PDF from the Turin
repository opened). Theorem 6.2 as returned: same hypotheses as ESS (`K` algebraically closed of characteristic 0,
`Γ ⊂ G_m^n(K)` of finite rank `r`, non-degenerate = no vanishing subsum); at most `(8n)^{4n⁴(n + r + 1)}` non-degenerate
solutions. The authors present it as an improvement of the ESS bound.

1.3 **Evertse**, "The number of solutions of decomposable form equations" (author's PDF at Leiden opened; Invent.
Math. 122 (1995) from memory). Theorem 3 as returned: for `S`-units of a number field `K`, `s = |S|` with `S` containing
all infinite places, the equation `a_1u_1 + … + a_nu_n = 1` has at most `(2^{35}n²)^{n³s}` solutions with no vanishing
subsum. The exponent came out garbled in the extraction (the reader printed `2^{35n²}`); `(2^{35}n²)^{n³s}` is the
form in the coordinator's brief and in my memory. The ESS introduction, as returned by the reader, prints it as
`2^{35n⁴s}`. **Not resolved**; the two forms differ.

1.4 **Best explicit bound for Theorem S** (`n = 5`; number of triples = 2 × number of solutions):
- ESS: `2·exp(30^{15}(3r + 1))`, about `10^{6.2·10^{21}·(3r+1)}`.
- Amoroso–Viada, Theorem 6.2: `2·40^{2500(3r + 6)}`, about `10^{12015r + 24031}`. For `r = 2`: about `10^{48061}`.
- Evertse, Theorem 3, with `K = ℚ(i)` and `S` = the complex place and the `2r` primes `π, π̄` (the five unknowns are
  units outside these), `s = 2r + 1`: if the bound is `(2^{35}n²)^{n³s}`, `2·(2^{35}·25)^{125(2r+1)}`, about
  `10^{1492(2r+1)}`, i.e. `10^{7459}` for `r = 2`; if it is `2^{35n⁴s}`, about `10^{6585(2r+1)}`.
So: **the best bound whose statement was read without ambiguity is Amoroso–Viada's, `2·40^{7500r + 15000}`**; Evertse's
`S`-unit bound is smaller for all `r` if its form is `(2^{35}n²)^{n³s}` (to be checked on the printed paper).
All of these are bounds for a fixed set of primes; none bounds the primes.

## 2. Prior art for "the centre cannot be a prime power / needs three primes"

Written with Claude (an AI model) for this project (agent I15a). Rewritten in run 15 (28 November 2026) after review z35, which
found three outside sources that the searches of rounds 7 and 8 and of reviews z22, z27 and z33 missed (see
`reviews/README.md`). No priority is claimed for anything in this folder. The former 2.1 to 2.3 are kept as 2.4 to
2.6, and the former 2.4 ("no source found") is replaced by 2.7.

2.1 **V. Voronsbekher**, *On magic hourglasses of squares having no centre of prime-power or semiprime type*,
Zenodo preprint v1, doi:10.5281/zenodo.21910218 (published 13 August 2026; University of Bayreuth; unrefereed).
Only the record page was read, by review z35 (the PDF could not be opened from its session). As summarised there:
no magic hourglass of squares has centre `e²` with `e` a prime power or a product of two distinct primes; hence the
centre of a 3×3 magic square of nine distinct squares is neither `p^{2α}` nor `(pq)²`. A magic hourglass of squares
is the seven-square configuration of this note (three lines through the centre). Its method, as described by 2.2
(not checked here): distinct `p`-adic valuations for `p^α`; for `pq`, `A⁴ − 3A²B² + B⁴ = w²` and the rank-0 curve
`Y² = X(X + 1)(X + 5)` (LMFDB 80.a2), the elliptic-curve part disclosed by the author as AI-generated and checked in
Magma and PARI/GP (as 2.2 reports; the record page shows no such disclosure). **So the prime-power case of Theorem
S1 (Lemma R1, after dividing out 2 and the primes `≡ 3 (mod 4)`, which divide every root of a configuration; whether
the preprint states that step was not seen) and Theorem S2(d), `e = pq` for seven squares, were stated and proved
there earlier.** S1's proof (Gauss's lemma) and S2(d)'s (rules C, L, F; no elliptic curve) are different; R1's
valuation proof is of the same kind as Voronsbekher's.

2.2 **github.com/uwe-schwarz/magic-squares-of-squares** (AI-generated, "not a human-authored proof", unrefereed;
every file cited here first committed on 20 August 2026, commit 220c912, by its git log, whose dates are set by the
committer and were not verified independently; read in a clone by review z35, nothing run; not checked here):
- `research/prime-support/hourglass-sunit.md`: for three pairwise distinct positive offsets in a relation with
  coefficients {1,1,1} (this note's configuration) or {2,1,1}: the largest `p`-adic valuation of the three
  primitive denominators occurs twice (Step U of S2); the paired Gaussian S-unit equation; and every such relation
  is "orientation-frustrated". A configuration whose three circle points lie in `±i⟨ξ/ξ̄⟩` is orientation-coherent,
  so that claim implies Theorem S1 and its rank form (equal offsets are excluded by Fermat–Euler). §5 closes the
  two-prime supports whose coordinates are all in `{0, ±k} × {0, ±l}`.
- `research/prime-support/two-block-exponent-one.md`: no primitive magic square of nine distinct squares has
  centre root `p^k q^l` for any `k, l` (a written proof that couples the two edge relations, so nine squares only;
  Fermat's descent and two 2-isogeny descents by hand). It does not treat seven squares.
- `research/prime-support/three-block-squarefree.md`: no centre root `pqr` (nine squares).

2.3 **MagicNumbers** (Ofer Tiber Labs, labs.ofertiber.com/magic-square/; AI-generated, unrefereed; its index read by
review z35 through a summarising fetch tool): restates the nine-square two-prime exclusion, "reconstructed" from 2.2
(the document dated 9 September 2026 by its path; the others September to October 2026). Later than 2.2.

2.4 **MathPages kmath417** (opened; undated, unrefereed). As returned: the page treats the full 3×3 square (it
uses the outer rows and columns), proves by case analysis, partly in outline ("ruled out similarly" for the last three arrangements), that
a centre whose double is a sum of two squares in at most four ways is impossible, and concludes in words that the
root would need more than two distinct primes `4k + 1`. As returned, the argument does not treat more than four
representations. For `e = p^k q^l` the number of representations of `2e²` with unequal parts is
`((2k+1)(2l+1) − 1)/2`: 4 for `pq`, 7 for `p²q`. So the proposition covers `p^k` for `k ≤ 4` and `pq`; the worded
conclusion about two primes is not supported for `p^k q^l` with `k + l ≥ 3`. Difference from Theorem S2(d): the
MathPages statement is about nine squares; S2(d) is about the seven-square configuration (three lines through
the centre), which is weaker as a hypothesis. **So `e = pq` for magic squares of squares is prior art (in outline);
for the seven-square configuration round 8 found no source, but Voronsbekher's preprint (2.1, 13 August 2026)
states it.**

2.5 **multimagie.com** (C. Boyer; page `English/SquaresOfSquaresSearch.htm` opened). As returned: the centre of a
primitive square of nine squares is a squared product of primes `4k + 1`; entries are `≡ 1 (mod 24)`; Morgenstern's
lower bound `10^{14}` for all entries; Roberts's divisibility of `xyz`. No statement on the number of prime factors
of the centre, none on prime powers.

2.6 **Bremner's two Acta Arith. papers and the Kepler71 notes**: not reopened; see
`xexc_prior_art/PRIOR_ART.md` (round 7), which reports no statement of this kind.

2.7 **Not found in 2.1 to 2.6** (a bounded search, not a novelty claim): Theorem S2's shapes (2a), (2b) with their
divisibilities, rules I, P, Q, E, the table of open supports, and the reduction of `e = p²q`, all for seven squares,
where the two-prime case is open in every source read (apart from small exponents: github.com/Igkerdouki/magic-square-congrua (public 7 Sep 2026; computer-assisted, unaudited) claims no seven-square configuration with centre root `p²q` (all primes), and `p³q`, `p²q²` partially (12 and 78 relations open) (review z44)); the finiteness statement of Theorem S (2.2 has the S-unit
equation, not a finiteness theorem). Round 8 also found no source for "three Pythagorean triangles with a common
hypotenuse and areas `Δ_1 + Δ_2 = Δ_3`" (the seven-square configuration in other words: `x = 4·area`); it is the
magic hourglass of 2.1, and 2.2 cites MathOverflow question 269278 (2017) for it (not opened). In this repository
the prime-power case is Lemma R1 of run 13 (review z22), kernel-checked in Lean since run 14. Searches: round 8's
(below), review z27's (run 14, eight more, `reviews/review_z27.md` §5), review z33's (§4) and review z35's (run 15:
six queries, the uwe-schwarz clone, the Zenodo record, the MagicNumbers index).

Round 8's searches (WebSearch, 27 Nov 2026): (i) "magic square of squares 3x3 centre prime power OR at least three prime
factors 4k+1 central entry cannot proof" — hits: MathPages kmath417, Hill arXiv:2510.08286 (a claimed proof of
non-existence, already discussed in the repository's `HILL_NOTE.md`; not reopened), Woll arXiv:1809.03067 (the
round-8 text said "Rabern"; it is C. Woll's paper, integrator I14c, run 14), Wikipedia, primepuzzles 79; (ii) "three arithmetic progressions of three squares common middle term differences
a, b, a+b Pythagorean triangles same hypotenuse areas sum" — hits on congrua and on Pythagorean ratios in
arithmetic progression (Glasgow Math. J.), none on this configuration; (iii) Amoroso–Viada bound; (iv) Evertse's
bound. Pages opened: arXiv abs and PDF math/0409604, the Duke paper's repository PDF, Evertse's PDF, kmath417,
multimagie search page. Not opened: Hill's paper, Woll's, the Glasgow paper, Bremner, Ben Chaffin's page.

## 3. Classical results used in SUNIT_R2.md (from memory, standard)

- Fermat: `X⁴ − Y⁴ = Z²` has no solution in non-zero integers (equivalently, no three squares in arithmetic
  progression with a square common difference; 1 is not a congruent number).
- Fermat, proved by Euler: no four distinct squares in arithmetic progression.
