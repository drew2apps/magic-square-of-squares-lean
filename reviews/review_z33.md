# Review z33 — NINE_TWO_PRIMES (n9)

Written by an AI model (z33), not read by a person.

*Integrator's note (I14b, run 14, 28 November 2026; written by an AI model, not read by a person): copied unchanged
apart from this note. Paths are the reviewer's scratch folder (`/home/claude/conductor/z33/`, `n9copy/`, `n9mut/`);
n9's bundle is `experiments/research-pairing/nine_two_primes/`, and `z33_bb.py`, `z33_elim.py`, `z33_table.py` are in
`experiments/referee_z33/` (not `reviews/z33/` as §5 suggests); `z33_ctrl.py`'s identity is now inside `direct90.py`.
Every [fix] and replacement text of §5 is applied (`CHANGES.md`, Fourteenth run). One slip, left in the review's text below: §4 ("Others found") and the verdict table of §5 cite arXiv:1809.03067 as
Rabern's; it is C. Woll's paper (2018), whose Theorem 3.1 is the fact cited; Rabern's paper is Rose-Hulman Undergrad.
Math. J. 4(1) (2003), where the same fact is Theorem 1.2 (`REFERENCES.md`, `README.md`; this sentence made precise by
the integrator I14c).*

Started: Sat Nov 28 16:43:21 UTC 2026

## 1. Proof, line by line (my derivation first, then compared with NINE_TWO_PRIMES.md)

Checked by hand first, then compared with the note.

- §1.1 reduction: holds. Distinct entries iff |a|,|b|,|c|,|d| distinct and non-zero (entries E, E±a, E±b, E±c, E±d).
  r ≡ 3 (mod 4) or 2 dividing e forces r² (resp. 4) | all nine entries (s²+t² = 2e² on each of the four lines, and
  E = e² itself). Corollary scaling: the coprime centre root e' divides e, so its split primes are among e's with
  exponents no larger; 0 or 1 split prime is Lemma R1 (c = 1 included: no triangle). Holds.
- §1.2 parametrisation: t+is = (1+i)·unit·G, (t+is)² = ±2i G², x = ∓Im(G²), G² = e² z0^α w0^β. v_p(x) = 2(k−α) for
  α > 0 (G²−Ḡ² has π- and π̄-valuation exactly 2(k−α)). z0 depends only on π up to associates ((u/ū)² = 1). Torsion
  lemma holds (v_π(z0^a w0^b) = 2a, v_σ = 2b). Holds.
- §1.3 Step U on the four triples c−a−b, d−a+b, c+d−2a, c−d−2b: coefficients ±1, ±2 are π- and σ-units (p, q odd);
  the unique term of least valuation argument is valid with coefficient 2. At σ each x contributes at most one of the
  terms of valuation 2(l−B). Holds.
- §1.4 support: primitivity (all α < k ⇒ p² | a,b,c,d and p^{2k} | E ⇒ p² | all nine entries); ≥ 3 vectors with α = k
  (with exactly 1 or 2, the triple {one of them, the two with α < k} has its maximum once; all four triples carry a
  relation); same for |β| = l; ≥ 2 corners, ≤ 2 by distinctness (v = ±v' ⇒ |x| = |x'|); hence X1, X2, S1 = (k, β),
  |β| < l, S2 = (α, εl), 0 ≤ α < k. The two remaining vectors cannot both have α = k (then only two have |β| = l).
  Holds. Count 192(2k−1)(2l−1) correct (2l−1 values of β, 2k−1 of (α, ε)).
- §1.5 equations: T(v)(z0,w0) = z0^k w0^l · 2i sin t_v (|z0| = |w0| = 1), so c−a−b = 0, d−a+b = 0 are P1 = P2 = 0;
  the other two relations are their sum and difference. Holds.
- §2 Gauss's lemma step: the minimal polynomial of z0 is p²z² − (ξ²+ξ̄²)z + p², primitive (π ∤ π⁴+π̄⁴), so p² divides
  the lowest and highest coefficients of Rz/z^ord. Holds (not needed for Theorem 124).
- §3 Lemma FS: z-exponents of T are {0, 2k} for α = k and {g, 2k−g} for S2, so P_j − B_j ∈ z^g ℤ[z,w]; z0 has
  π-valuation 2, w0 is a π-unit; Res = U·B1 + V·B2 with U(w0), V(w0) π-integral. B_j ≠ 0 (≥ 2 vectors with α = k in
  each relation, distinct β). w-exponents: X1 → {2l, 0}, X2 → {0, 2l}, S2 → {0, 2l}, S1 → {l±β}, min h. Holds.
  Monomials of B_j: X1 → w^0, X2 → w^{2l}, S1 → w^m; of C_j: X1 → 1, X2 → z^{2k}, S2 → z^g (ε = 1) or z^{2k−g} (ε = −1),
  so m' = k − εα. Checked.
- Lemma S: holds (Re, Im of σ^{2d} non-zero, squares sum to q^{2d}).
- Proposition A: differences of {0, m, 2l} pairwise have gcd gcd(m, 2l) = d; d | m and d | 2l − m give d ≤ h;
  likewise d' = gcd(m', 2k) ≤ min(g, 2k−g) = g (g ≤ k). p^{4g} < q^{2h} < p^g impossible. Holds, all k, l.
- Proposition FS2: S2 = c: B1 = w^{e(a)} + s_b w^{e(b)}, B2 = w^{e(a)} − s_b w^{e(b)} − s_d w^{e(d)}; at a root of B1
  the second is w^{e(a)}(2 − s_d w^t). Same with S2 = d. So w0^{u'} ≡ ±1, w0^t ≡ ±2 (mod π^{2g}), gcd(u', t) = d;
  (±2)^{u'/d} ≡ ±1 (negative exponents fine in (ℤ[i]/π^{2g})^×); 2^n ∓ 1 is a non-zero rational integer divisible by
  π^{2g}, hence p^{2g}. n = |u'|/d ≤ 2l. Holds, all k, l. Note the proof gives a definite sign of 2^n ± 1 in each
  case (from s_b, s_d and the parities of u'/d, t/d); the statement uses "or", which is what the table needs.
- Proposition FS (resultant form): holds in pattern B at π (product over roots of the binomial; root w = 0 gives the
  constant term ±1 of the trinomial, which contains X1). [fix] NINE_TWO_PRIMES.md:33-35 (§0) states it without the
  hypothesis "in pattern B at π"; in pattern A at π the two B_j are binomials and the closed form is false (e.g. the
  resultant is 0 or ±2^j). §3:166 has the hypothesis. Replacement for line 33: "- *Proposition FS* (pattern B at
  `π`; the weaker resultant form, ...)".
- §4 case analysis: the four patterns (S2 ∈ {a,b} or {c,d}) × (S1 ∈ {a,b} or {c,d}) cover all 24 role assignments.
  A/B: FS2 at σ with n' ≤ 2k ≤ 248 ⇒ q ∈ {5,13,17,1093}, 2h ≤ v_q(2^{n'}±1) ≤ 3 ⇒ h = 1; pattern A at π ⇒
  w0^d ≡ ±1 (mod π^{2g}), d ≤ h = 1, so p² | Re(σ²) or Im(σ²) ∈ {3,4}, {5,12}, {15,8}, {1085 = 5·7·31, 132}: none
  has the square of a prime ≡ 1 (mod 4) (I recomputed 33² + 2² = 1093, σ² = 1085 + 132i). Holds, uses k ≤ 124 only.
  B/A mirror holds (uses l ≤ 124). B/B: g = h = 1, p, q ∈ 𝒫 distinct; reduces to a finite evaluation per (k, l).
  Edge cases: k = 1 (S2 = (0, l) only, g = k = 1, m' = 1), l = 1 (S1 = (k, 0), m = h = 1, d = 1), α = 0 (g = k,
  m' = g = 2k − g), β = 0 (m = l = h, d = l, FS2 gives n ∈ {1, 2}: 2^n ± 1 ∈ {1, 3, 5}, no p² — closed), p = 5:
  all consistent with the general argument; nothing in §3–§4 divides by α or β.
- Verdict on the written proof: **holds**, conditional only on the two computations (the table and the BB evaluation),
  which I re-implemented (§2 below).

## 4. Prior art (28 Nov 2026; WebSearch + WebFetch, pages returned as small-model summaries; nothing quoted at length)

- **Auel, Singer, "The algebraic geometry of 3-by-3 magic squares of squares", arXiv:2609.09351v1 (8 Sep 2026)**: PDF
  read (first 100,000 of 114,035 characters, i.e. all but the bibliography). Main results: Theorem 1 geometric
  automorphism group of the surface V ⊂ P⁸ (order 2048), Theorem 2 Hodge/Betti/Chern numbers of the resolution,
  Theorem 3 Picard rank 518 ≤ ρ ≤ 544; del Pezzo/K3/Enriques projections. Arithmetic statements only for M = 0
  (centre zero: Prop. 3.3, 3.4, Remark 3.5, over ℚ(i)). **Nothing on the prime factorisation of the centre, primes
  ≡ 1 (mod 4), or two-prime centres.**
- **Weisenberg, "Some Thoughts on The 3 × 3 Magic Square of Squares Problem", RHUMJ 24(1) art. 7 (2023)**: the PDF
  could not be fetched (scholar.rose-hulman.edu viewcontent.cgi returned a client error twice; the supplementary
  PrimeArrangements.java likewise; curl is blocked by the proxy). Read: the article page (abstract, keywords) and
  search-engine extracts of the PDF. What is visible: §2 results on how a prime can divide entries (Lemma 2.1:
  a prime dividing two entries of a centre line/diagonal/pandiagonal divides the third; Lemma 2.6; Theorem 2.9 for
  a prime dividing a centre-side entry; Theorem 2.10 for a prime dividing the centre: "p ≡ 1 (mod 4)", mod-8
  conditions such as "no prime ≡ 3 (mod 8) divides any entry", "no prime ≡ 5 (mod 8) divides a middle-side entry");
  §3 "Sums of Two Squares, and The Prime Signature of the Center Entry", §3.1 "Finding Expressions as Sums of Two
  Squares": by the abstract a *proposed* computational approach by prime signature, no result announced. Nothing seen
  claims a lower bound on the number of primes ≡ 1 (mod 4) of the centre root or treats e = p^k q^l. **Not read in
  full: must be read before any novelty claim** (same as n9 said).
- **MathPages kmath417** (both versions opened, all 140,653 characters of the updated page): Proposition 1: a square
  satisfying the four central sums whose central number is a sum of two squares in at most four ways cannot satisfy
  the outer rows and columns; proved by case analysis on one parametrisation (from two factors (X²+Y²)(A²+B²)); the
  page itself says the four partitions need not come from one factorisation of e and those cases are not covered;
  it then states in words that the root of the centre would need more than two distinct primes 4k+1. No treatment
  of exponents. For e = p^k q^l the count of representations of 2e² with unequal parts is ((2k+1)(2l+1) − 1)/2
  (4 for pq, 7 for p²q), so Prop. 1 covers at most e = pq and p^k, k ≤ 4 (as PRIOR_ART_S.md §2.1 already says). It
  does **not** prove the two-prime case with exponents, bounded or not.
- Others found: Rabern, arXiv:1809.03067 (Theorem 3.1: primes of the centre of a primitive square are 2 or ≡ 1 mod 4;
  §1.1's reduction is classical, also on multimagie.com and Wikipedia); Hang Lung Mathematics Awards 2010 report
  "Magic squares of squares" (abstract: in a primitive square the centre is not the square of a prime — the case
  e = p, k = 1, of Lemma R1); primepuzzles.net Puzzle 79 (centre root a prime 4k+1 has too few representations);
  RHUMJ 4(1) art. 3 "Properties of Magic Squares of Squares" (mod-8 prime conditions); Pierrat–Thiriet–Zimmermann
  (searches, 7-square configurations); github tcox-coding/m2o2 (search: no square with centre root ≤ 10¹³, as its
  README states; not checked). Robertson (Math. Mag. 1996), Bremner (Acta Arith. 1999, 2001), Boyer (multimagie,
  Math. Intelligencer 2005), LaBar (CMJ 1984): no hit stating anything on the number of split primes of the centre;
  PRIOR_ART_S.md §2.2-2.3 and xexc_prior_art/PRIOR_ART.md report the same for Boyer and Bremner. Searches run:
  Weisenberg title; arXiv 2609.09351; Weisenberg prime signature (×3, one "extended"); Robertson centre 4k+1;
  "magic square of squares" centre product primes 4k+1 "at least three".
- **Conclusion:** no source found that proves "at least three primes ≡ 1 (mod 4) in the centre root", nor the
  two-prime case with exponents (bounded or not). The worded claim exists (kmath417) without proof beyond e = pq.
  Weisenberg remains partly unread. No "first" claim should be made; the note's §7 wording is right.

## 2. Independent re-implementation (my code from the prose; z33_bb.py written before reading any n9 script, z33_elim.py before reading nine2.py; the odd-d restriction in z33_table.py was added after reading fs2_primes.py, with its justification in the comment; no n9 code imported)

All in `/home/claude/conductor/z33/`, exact arithmetic, run with `nice -n 10 python3 -I`.

- **`z33_bb.py 124 124 --plant`** (output `z33_bb_124.txt`, 79 s wall / 39 s CPU): pattern BB with g = h = 1 for
  every k, l ≤ 124, all 4 role assignments {X1,X2} = {a,b}, {S1,S2} = {c,d}, all 8 signs, both S1 = (k, ±(l−1)),
  both S2 = (k−1, ±l) (for k = 1 both (0, ±l), a harmless duplicate), and **every** ordered pair of distinct primes
  from {5, 13, 17, 1093} — **no FS2 filter**. Decision: P1, P2 evaluated in F_ℓ for two primes ℓ ≡ 1 (mod 4) near
  2^62 (ring map ℤ[i][1/(π̄σ̄)] → F_ℓ); non-zero image ⇒ non-zero; exact fallback in ℤ[i] (denominators cleared)
  for anything zero mod both. Result: 23,522,304 case×pair evaluations (= 248·247·32·12), **none vanishes even mod
  the first ℓ**, so no exact fallback was needed; 0 solutions. This is stronger than n9's filtered 187,392 and
  confirms the last step of Theorem 124 independently. One point (z0, w0) per (p, q) suffices: π, σ are fixed once
  and the enumeration covers all supports and signs for that choice (n9's second point is redundant, harmless).
  Planted control: the minimal polynomials p²z² − 2Re(π⁴)z + p² and q²w² − 2Re(σ⁴)w + q² vanish at the evaluation
  points both exactly and mod ℓ for all 12 pairs and three (k, l); a perturbed one (+1) does not (0 failures).
- **Count of n9's filtered evaluations, recomputed from the proof:** in BB with g = h = 1 one has m ∈ {1, 2l−1},
  so n = 2l/gcd(m, 2l) = 2l, and n' = 2k. FS2 then admits p iff p² | 2^{2l} ± 1 (5 iff 5 | l; 17 iff l ∈ {34, 68,
  102}; 13 iff l ∈ {39, 78, 117}; 1093 iff l = 91). With 4 roles·n_S1·n_S2 supports, 4 points, 8 signs this gives
  **187,392** (K = 124) and **77,824** (K = 90, primes {5,13,17}), exactly the totals in `direct124.txt`,
  `direct90.txt`. My own sum of the per-line counts in `direct124.txt`: 187,392.
- **`z33_table.py 248`** (output `z33_table_248.txt`, 186 s): factors Φ_d(2) for d ≤ 248 and even d ≤ 496 (odd
  d | 2n forces d | n ≤ 248, so nothing else is needed) with PARI `factor`, asserts the product, proves every factor
  with `isprime` (flag 0) and the 171 factors > 2^64 again with `isprime(·, 2)` (APRCL only), then computes
  valuations of 2^n ± 1 directly. Result identical to n9's `fs2_primes_248.txt`: p = 5 (n = 10, 20, …, 240; v = 3
  at n = 50, 100, 150, 200, else 2), 13 (78+, 156−, 234+; v = 2), 17 (68+, 136−, 204+; v = 2), 1093 (182+; v = 2).
  Cross-check without factoring: for p not Wieferich, p² | 2^n ± 1 forces p·ord_p(2) | 2n, so p ≤ 496; the direct
  test of every prime p ≤ 497, p ≡ 1 (mod 4) gives {5, 13, 17}; the only Wieferich prime among the 960 factors is
  1093 (3511 has ord 1755 > 496). Consistent.
- **PARI's isprime** (doc of `isprime`, PARI site, read 28 Nov 2026): flag 0 "proves or disproves rigorously", using
  BPSW (deterministic below 2^64), the p−1 test when x−1 is smooth, APRCL for medium and ECPP for large x; flag 2 =
  APRCL only, flag 3 = ECPP only. `factor` alone returns BPSW pseudoprimes above 2^64 unless `factor_proven` is set;
  n9 calls `isprime` on each factor, which is right. It is a proof that rests on PARI's implementation; no
  certificate is stored. [nit] NINE_TWO_PRIMES.md:21 and fs2_primes.py:7 should say which: "isprime (PARI 2.17.4,
  flag 0: BPSW below 2^64, APRCL above at these sizes; no certificate stored)". Optional hardening: store
  `primecert` (ECPP) certificates for the 171 factors > 2^64 and check them with `primecertisvalid`, or compare
  the table with the Cunningham tables (complete far beyond n = 248).
- **`z33_elim.py 3 --plant`** (output `z33_elim_3.txt`, 85 s): every one of the 15,552 cases with k, l ≤ 3, by my own
  elimination: gcd over ℚ, my own torsion classification (exponent vectors collinear + `poliscycloprod` of the
  one-variable polynomial), Rz = Res_w, Rw = Res_z of the cofactors (asserted non-zero), and **all roots of Rz and Rw
  in ℚ(i) by `nfroots`** (not the lowest-coefficient shortcut), each tested for the form (π/π̄)² (denominator p²,
  numerator of norm p⁴ prime to p). Result: 0 CURVE, 0 admissible roots on either side, 0 solutions. Cases with a
  non-trivial gcd: 80, 176, 224, 176, 272, 320, 224, 320, 368 for (k,l) = (1,1)…(3,3) — identical to n9's
  `torsion=` column in `nine2_1_1_3_3.txt`; zroot = wroot = 0 there too. Planted controls (all pass): a coprime pair
  vanishing at ((π/π̄)², (σ/σ̄)²) for (p, q) = (13, 29), (5, 17), (37, 41) is found as SOLUTION; the same times a
  common factor z + w + 3 is reported as CURVE and still solved; times z²w³ − 1 is classified torsion and removed.

- **`z33_elim.py 4 --onlymax`** (output `z33_elim_4max.txt`, 419 s): the remaining 33,600 cases with max(k, l) = 4.
  0 CURVE, 0 admissible roots, 0 solutions; non-trivial-gcd counts 368, 464, 512, 656, 368, 464, 512 for (1,4),
  (2,4), (3,4), (4,4), (4,1), (4,2), (4,3) — identical to n9's `torsion=` column of `nine2_1_1_5_5.txt`. So all
  49,152 cases with k, l ≤ 4 are decided by a second, independent elimination for **all** primes p ≠ q, with
  case counts agreeing case-class by case-class.
- **`z33_ctrl.py`** (46,080 cases, 3 prime pairs incl. (13, 1093), (k,l) ∈ {(1,1),(2,3),(3,2),(4,4)}): every
  e² ± Im(G_v²) is a perfect square (the parametrisation produces real lines of squares), and the identity
  P1(z0,w0) = z0^k w0^l·(2i/e²)·(s_c x_c − x_a − s_b x_b), x_v = Im(G_v²), holds exactly in every case. This is the
  positive control I propose for direct90.py (§3).

## 3. n9's scripts, run in a copy (`/home/claude/conductor/z33/n9copy/`, `python3 -I -B`, read first)

Read: fs2_primes.py, direct90.py, uniform.py in full; nine2.py and nine2fast.py core and every file write (only with
`--write`/`--details`; they insert their own folder in sys.path, hence the copy). Results (wall time here, shared
CPU, nice 10):

| command | result | time |
|---|---|---|
| fs2_primes.py 66 / 120 / 180 | `# matches` | 0.1 / 0.2 / 3.2 s |
| fs2_primes.py 248 | `# matches` | 97 s |
| direct90.py 90 | `# matches`, total 77,824, 0 solutions | 45 s |
| direct90.py 30 | no reference file; its 30 lines equal the k, l ≤ 30 lines of direct90.txt; 0 evaluations (for k, l ≤ 33 FS2 admits only p = q = 5 in BB) | 1 s |
| direct90.py 124 | `# matches`, total 187,392, 0 solutions | 168 s |
| uniform.py 6 --resultants | `# matches` | 20 s |
| crosscheck_probe9b.py 2 (sympy) | `# matches` | 59 s |
| uniform.py 12 | `# matches` (no BB-left anywhere) | 11 s |
| nine2.py --negative / nine2.py 3 3 | `# negative ok` / `# matches` | 0 / 7 s |
| nine2fast.py --negative / 6 6 | `# negative ok` / `# matches` | 9 / 17 s |
| extremes_check.py 3, fs2_check.py 12 | `# matches` | 5, 20 s |

Mutations (in a second copy, n9mut/):
- M2 table: `2^68+1:v=2` → `2^70+1:v=2` in fs2_primes_180.txt: direct90.py 90 fails its `# matches` assertion (the
  evaluation counts change), and fs2_primes.py 180 fails against the edited reference. Detected.
- M3 output: one count in direct90.txt edited: direct90.py 90 fails. Detected.
- **M1 evaluator: `T_at` with `+` instead of `−` (a wrong polynomial): direct90.py 90 still prints `total
  evaluations=77824 solutions=0` and `# matches`.** [fix] direct90.py has no positive control: its committed output
  records only counts and the assertion is one-sided ("never both zero"), so any evaluator bug that makes values
  non-zero passes CI. The theorem is not affected (z33_bb.py re-did the step independently), but the CI line does not
  guard it. Replacement: add to `main()` for every evaluated case (i) `assert evals(k, l, perm, signs, 1, 1) == (0, 0)`
  (every T(v) vanishes at (1, 1)), and (ii) for the first sign triple of each (case, p, q), the integer identity of
  z33_ctrl.py: with x_v = Im(π^{2(k+α)}π̄^{2(k−α)}σ^{2(l+β)}σ̄^{2(l−β)}), assert that e² ± x_v are squares and
  `P1 == z0**k * w0**l * 2*I/e**2 * (sc*x[vc] - x[va] - sb*x[vb])` (and the same for P2). (ii) catches M1 and any
  exponent slip; (i) alone catches M1.

Every number in §0 and §2–§4 of the note checked against the committed outputs: 187,392 and 77,824 (sums of
direct124.txt / direct90.txt, and recomputed from the proof, §2); 645,888 (= 29²·4·6·32); 120,000, 3,981,312,
248,832, 15,552, 3,072 (= 192·(Σ(2k−1))²); 255,776 (famI sum, nine2fast_1_1_12_12.txt); 80,336 and 10,204 (famI,
famI_distinct sums, _9_9_full); 96 (fs2_check_12.txt); 53,448 / 33,148 (printed by nine2fast --negative). All agree.

## 5. Verdicts, tier, replacement text, CI

### Verdicts
| claim | verdict |
|---|---|
| §1.1 reduction (coprime entries ⇒ e odd, all primes ≡ 1 mod 4) | holds (classical; also Rabern arXiv:1809.03067 Thm 3.1) |
| §1.2 parametrisation, valuations, torsion lemma | holds |
| §1.3 Step U on all four triples (coefficients ±1, ±2) | holds |
| §1.4 support: X1, X2, S1 = (k, β), S2 = (α, ±l); count 192(2k−1)(2l−1) | holds |
| Lemma FS, Lemma S, Proposition A (all k, l) | holds |
| Proposition FS2 (all k, l; n ≤ 2l) | holds |
| Proposition FS (closed form of Res_w(B1, B2)) | holds in pattern B at π; **§0 statement lacks that hypothesis** [fix] |
| Table: p ≡ 1 (4), p² \| 2^n ± 1, n ≤ 248 ⇒ p ∈ {5, 13, 17, 1093}, v ≤ 3 | holds (recomputed; PARI isprime proof, APRCL second opinion) |
| §4 case analysis (AA, AB, BA, BB) | holds |
| BB evaluation k, l ≤ 124 | holds (recomputed with no FS2 filter, all 12 ordered pairs) |
| **Theorem 124**, Theorem 90 | **holds** |
| Corollary (≤ 2 split primes, exponents ≤ 124) | holds (with Lemma R1, kernel-checked) |
| Uniform corollary (mixed pattern: k ≤ 124 any l; mirror) | holds |
| nine2.py (k, l ≤ 5), nine2fast.py (k, l ≤ 12) | consistent; my independent elimination agrees on all 49,152 cases with k, l ≤ 4 |
| "every prime factor proved prime by isprime" | holds; it is PARI's flag-0 proof (BPSW < 2^64, APRCL/ECPP above), no certificate [nit] |
| direct90.py as a CI guard | holds with a gap: no positive control (mutation M1 passes) [fix] |
| prior-art statements (§7) | accurate; no source proves the two-prime case; Weisenberg still not read in full |

**Tier recommendation: C** (written proof; every computational step an exact script, run by the author and by me,
and the two steps the theorem needs — the table and the BB evaluation — re-implemented independently). Scope must
say *nine* squares: Theorem S2's seven-square two-prime question stays open from e = p²q; nothing here touches it
(the note's §7 says so). No "first" claim.

### Exact replacement text
1. NINE_TWO_PRIMES.md:33, replace
   "- *Proposition FS* (the weaker resultant form, explains the conductor's extreme coefficients): `p^{2g}` divides"
   by
   "- *Proposition FS* (in pattern B at `π`, i.e. `S2` has role `c` or `d`; the weaker resultant form, explains the
   conductor's extreme coefficients): `p^{2g}` divides".
2. NINE_TWO_PRIMES.md:21, replace "(PARI, every prime factor proved prime by `isprime`; `fs2_primes.py 248`, 99 s)" by
   "(PARI 2.17.4; every prime factor proved prime by `isprime` with flag 0: BPSW, deterministic below 2^64, and
   APRCL/ECPP above — a proof that rests on PARI, no certificate stored; `fs2_primes.py 248`, 99 s; recomputed
   independently by review z33, the 171 factors above 2^64 also proved by APRCL alone)".
   Same in fs2_primes.py:7: "(APR-CL / ECPP-backed proof in PARI, not a pseudoprime test)" →
   "(PARI isprime flag 0: BPSW below 2^64, APRCL/ECPP above; a proof in PARI, no certificate stored)".
3. NINE_TWO_PRIMES.md:50, replace "Prior art: one search (§7); a 2023 RHUMJ paper and a September 2026 arXiv paper
   were seen but not read; no "first" claim." by "Prior art (§7, and review z33 §4): no source found that proves the
   two-prime case or "at least three primes ≡ 1 (mod 4)"; Weisenberg (RHUMJ 2023) has been read only in search
   extracts; no "first" claim."
4. NINE_TWO_PRIMES.md §7, replace "arXiv 2609.09351 "The algebraic geometry of 3-by-3 magic squares of squares" (title
   and snippet only). Neither read; they must be checked before any claim of novelty." by "A. Auel, B. Singer, "The
   algebraic geometry of 3-by-3 magic squares of squares", arXiv:2609.09351 (Sept. 2026), read by review z33: the
   geometry of the surface (automorphism group, Hodge numbers, Picard rank 518 ≤ ρ ≤ 544); its only arithmetic
   statements concern centre 0; nothing on the primes of the centre. Weisenberg's PDF could not be fetched by z33
   (abstract page and search extracts only: how primes divide entries, Theorem 2.10 on primes dividing the centre,
   and in §3 a proposed computation by the prime signature of the centre; no bound on the number of primes seen); it
   must be read in full before any claim of novelty."
5. NINE_TWO_PRIMES.md:3 "Not reviewed." → "Reviewed by a separate AI agent (z33, run 14): the proof holds; the table
   and the BB step were re-implemented independently (no FS2 filter, 23,522,304 evaluations, none zero)." and
   line 11 "**Theorem 124 (proved here).**" → "**Theorem 124 (proved here: written proof, tier C).**";
   NOTES.md:34 "(tiers as in LEDGER.md; nothing reviewed)" → "(tiers as in LEDGER.md; reviewed by z33)".
6. [nit] NINE_TWO_PRIMES.md §4 BB bullet, after "both `(σ/σ̄)²`" add "(one point per pair suffices, `π` and `σ`
   being fixed once; the second is redundant)".
7. direct90.py [fix]: in `main()`, inside the `for signs` loop, add
   `assert evals(k, l, perm, signs, 1, 1) == (0, 0)` and, once per (case, p, q), the integer check of
   `z33/z33_ctrl.py` (x_v = Im(G_v²); e² ± x_v squares; P1 = z0^k w0^l·(2i/e²)·(s_c x_c − x_a − s_b x_b), same for
   P2). Re-run and re-commit nothing else (outputs unchanged).

### CI lines (times measured here, nice 10, shared CPU)
```
python3 -I experiments/research-pairing/nine_two_primes/fs2_primes.py 180            # 3 s
python3 -I experiments/research-pairing/nine_two_primes/direct90.py 90               # 45 s (after fix 7)
python3 -I experiments/research-pairing/nine_two_primes/uniform.py 12                # 11 s
python3 -I experiments/research-pairing/nine_two_primes/nine2.py --negative          # <1 s
python3 -I experiments/research-pairing/nine_two_primes/nine2.py 3 3                 # 7 s
python3 -I experiments/research-pairing/nine_two_primes/nine2fast.py --negative      # 9 s
python3 -I experiments/research-pairing/nine_two_primes/nine2fast.py 6 6             # 17 s
python3 -I experiments/research-pairing/nine_two_primes/extremes_check.py 3          # 5 s
python3 -I experiments/research-pairing/nine_two_primes/fs2_check.py 12              # 20 s
python3 -I experiments/research-pairing/nine_two_primes/uniform.py 6 --resultants    # 20 s
python3 -I experiments/research-pairing/nine_two_primes/crosscheck_probe9b.py 2      # 59 s (sympy)
# slow lines (the theorem's two computational steps):
python3 -I experiments/research-pairing/nine_two_primes/fs2_primes.py 248            # 97 s
python3 -I experiments/research-pairing/nine_two_primes/direct90.py 124              # 168 s
# independent checks from this review, if the conductor files them (e.g. under reviews/z33/):
python3 -I reviews/z33/z33_bb.py 124 124 --plant      # 79 s wall / 39 s CPU; asserts exact_zero == 0 and plants
python3 -I reviews/z33/z33_elim.py 3 --plant          # 85 s; prints per-(k,l) lines, asserts plants
```
(z33_table.py 248 takes 186 s and duplicates fs2_primes.py 248; not proposed for CI.)

### Not checked
- Weisenberg's paper in full (PDF blocked). nine2.py 5 5 and nine2fast.py 12 12 / 9 9 --full not re-run (12 min,
  5 min, 12.5 min); their committed numbers are consistent with everything I ran. direct90.py 15 --unfiltered not
  re-run (superseded by z33_bb.py, which is unfiltered for all k, l ≤ 124 and all 12 pairs).
- Re-listed n9/ at 17:20 UTC: no script or output changed since my copy (cmp); the .md changed only by the clause
  "the check is the first line of direct124.txt" in §4 (true: "mixed patterns: Lemma S checked for 4 (q, d)") and
  NOTES.md by one long-session line (nine2fast.py 5 34 …), both fine.

## Final

Written 17:25 UTC. **Bottom line: Theorem 124 holds** (and Theorem 90, the Corollary with Lemma R1, Propositions A,
FS2, Lemmas FS, S for all k, l). Recommend **tier C**, scope "nine squares".

- Proof (§1–§4) checked line by line: reduction, parametrisation, Step U with coefficient 2, support, distinctness,
  patterns, edge cases — no gap. Proposition FS holds only in pattern B at π; §0 omits that [fix, text in §5].
- Independent re-implementation: BB step for all k, l ≤ 124 with **no FS2 filter** and all 12 ordered pairs from
  {5, 13, 17, 1093}: 23,522,304 evaluations, none zero (79 s). Factor table n ≤ 248 recomputed: identical; 171
  factors > 2^64 also proved by APRCL alone. My own elimination (nfroots over ℚ(i), own torsion test) on all 49,152
  cases with k, l ≤ 4: 0 curves, 0 admissible roots; case-class counts identical to n9's. Planted controls found.
  n9's filtered count 187,392 recomputed from the proof.
- n9's scripts: all CI lines re-run, `# matches`. Mutations of the table and of outputs are detected; **a broken
  evaluator (sign flip in T) still passes direct90.py** — add a positive control [fix, text in §5].
- isprime: PARI flag 0 is a proof (BPSW < 2^64, APRCL/ECPP above), no certificate [nit].
- Prior art: Auel–Singer arXiv:2609.09351 read — geometry only, nothing on the centre's primes. kmath417 proves
  at most e = pq / ≤ 4 representations; its "more than two primes" is unproved. Weisenberg (RHUMJ 2023): PDF blocked,
  extracts only, no such bound seen. No source proves the two-prime case.
- Not checked: Weisenberg in full; nine2.py 5 5, nine2fast 12 12 / 9 9 --full not re-run.
