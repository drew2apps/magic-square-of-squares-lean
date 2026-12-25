Written with Claude (an AI model) for this project (integrator's note by PACKQ, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev2_wk: integrator's note

**Source.** `rev2_wk/rev2_wk.md (research record of 23 December 2026)` (sha256 `bdc5d4a694db1157c0779aff7e832fee029d0c72465d885ec9d770b4790ed512`, 20179 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** The same claim as rev_lawq (the uniform W_k theorem of the report `lawq`), second and independent:
own derivations and own code; rev_lawq read only after its checks. Steps: the reduction magic square → W_k (c = k),
Theorem R, the swap, the trace, C4_d (own Cassels evaluator), the combination. Verdict: HOLDS (tier D); no FATAL;
1 MUST (wording), 5 SHOULD.

**Applied, and where** (`experiments/exceptional_locus/surface_w/twists_sign/SIGN_LAW.md`). Its accepted statement is
Theorem 2.3 (a)–(c) and Lemma 1.1 (Task 1). MUST 1: §1 "Classes". SHOULD 1: Theorem 2.3 (b) and Lemma 1.1. SHOULD 2:
§3.2 (e), §3.3. SHOULD 3: Theorem 2.3 (c), word for word up to notation. SHOULD 4: §5 (d). SHOULD 5: §2 and §7.

**Not applied, and why.** Nothing. Its prior-art search (Task 4: "Nothing found that states or implies the result")
did not cover C. D. Long's note `notes/diagonal-sign.md`, which states the one-diagonal sign −1 theorem (SIGN_LAW.md
§8.1); this is recorded there and in §7, and the review is left as it is.

**Programs.** `reviews/checks/rev2_wk/`: `t1_reduction.py` (the reduction identity, sympy), `trace_identity.py` (the
trace, sympy), `cas.py` (its Cassels evaluator), `const_test.py` (local constancy), `thmR_test.py` (Theorem R by an
own local sampler). Need sympy and cypari2; machine paths replaced by `<workspace>/`; `c4d_test.py` and `sel.py` (its
2-Selmer code) are not copied, so the C4_d batch of its log is not rerunnable from the repository.

---

<!-- report: rev2_wk.md -->

# rev2_wk: second hostile review of the uniform W_k theorem (tier D)

Written with Claude (an AI model). Reviewer REV2_WK, 23 December 2026 (UTC). Work folder
`<workspace>/conductor/next/rev2_wk/`; everything else read only; nothing sent or pushed.

## VERDICT (final, 19:00 UTC): HOLDS (tier D). No FATAL. 1 MUST (wording), 5 SHOULDs.

Second, independent check (own derivations and own code; the first review, `rev_lawq.md`, was read only after the
checks below were done, and reaches the same verdict). Every step was re-derived by hand; every computational claim
was re-tested with code written here, with a different method where possible:

| Step | Own check | Result |
|---|---|---|
| 0. MSS -> W_k, c = k (Task 1) | exact sympy identity for arbitrary T, S (`t1_reduction.py`); class argument by hand | holds; details below |
| 1. Theorem R | proof re-derived (identity 2.1, quartic reciprocity signs, lemmas (a)-(d)); one lemma missing in the text (SHOULD 2); own local sampler incl. exact Z_2[i] squares (`thmR_test.py`) | holds: 805 fibres (full and one-diagonal), 2,076 admissible f, 0 violations |
| 2. Swap e_sigma = f_tau | Z_j(sigma, tau) = Z_{j+2}(tau, sigma) is a relabelling | holds (trivial) |
| 3. Trace: R in E_core(d s1 s2 k)(Q), delta(R) = (1, k, k) | re-derived by hand; exact sympy check of every identity (`trace_identity.py`); cor o delta_K = delta o Tr quoted (standard, tier E) | holds |
| 4. C4_d: <A, B> = prod (2d/p)_4 | local factor at p \| k re-derived; own Cassels evaluator (`cas.py`) with the index convention fixed by a DIFFERENT criterion (must kill delta(E(Q)); only one of six does); own Selmer check of A, B; PARI ellrank as falsifier; a third, elementary test (C_A(Q) != 0 iff Im(pi^2 rho^4) in -D Q*^2, ratpoints) | holds: 496/496 pairings; A realised on 0/282 curves with product -1 (three methods) and on 41/214 with +1 (union of the methods); local constancy on 889 places x 6 points |
| 5. Combination | by hand | holds: prod(f/p)_4 = 1 (R) and prod(2f/p)_4 = 1 (C4_d on the sigma-fibre) force prod(2/p)_4 = 1 |

**What it rests on (tier E, quoted):** quartic and Jacobi reciprocity; Cassels 1998: the local factors of his formula
are constant on C_A(Q_v) (only this and Hilbert reciprocity are needed, not "Cassels pairing = Cassels-Tate pairing":
at a global point R of C_A the product of the local factors is 1, while by constancy it equals prod(2d/p)_4);
Hasse-Minkowski (a rational point on the conic Q_2); functoriality of the Kummer map under corestriction.

**The statement I accept (tier D; AI-written proof, two AI reviews, not peer-reviewed).** Let k > 1 be squarefree,
every prime p | k with p = 1 (mod 8), prod_{p|k}(2/p)_4 = -1, pi in Z[i] of norm k. There are no Gaussian integers
T = s1 + i s2, S = t1 + i t2 with N(T), N(S) in k*Q*^2 (equivalently T, S in pi*Q*K*^2, K = Q(i), for any one pi of
norm k) such that N(t1 T + t2 conj T) and N(t1 T - t2 conj T) are both squares; by the mirror argument, none with
N(s1 S + s2 conj S) and N(s1 S - s2 conj S) both squares. (Nonzero is automatic: s1 s2 t1 t2 != 0 since k is not a
square.) Hence W_k(Q) is empty, and every 3x3 magic square of squares (if one exists) has c = 1 or
prod_{p|c}(2/p)_4 = +1, c the odd squarefree part of m^2 + n^2, m : n = |b + d| : |h + f| (the same c for
(b + d) : (f - h) and for every rotation or reflection). More strongly: no 3x3 magic square (all eight lines) whose
centre, four edge-middles and the two corners of ONE diagonal are squares has such a c of sign -1 (the other two
corners are rational numbers, not required to be squares). By Lemma L1 / Lean `IsMSS.edge_norm`, every c of a magic
square of squares already has all p = 1 (mod 8), so the only hypothesis that bites is the sign.

## Details by task

**Task 1 (from the magic square down; own derivation).** Primitive square, roots a b c / d e f / g h i, b != d,
h + f != 0, f != h. Lean's `IsMSS.primitive_factorization`: b + ih = alpha*conj(beta), d + if = alpha*beta,
2e^2 = N(alpha)N(beta), alpha = m + in, beta = m' + in', m : n = (b + d) : (h + f), m' : n' = (b + d) : (f - h), both in
lowest terms. Exactly one of N(alpha), N(beta) is even (coprime pairs, product 2*square). Put (T, S) = (alpha/(1+i), beta)
if N(alpha) is even, (alpha, beta/(1+i)) otherwise; then T = s1 + i s2, S = t1 + i t2 are primitive with odd norms, and
for ANY Gaussian T, S the identity of `t1_reduction.py` gives the whole square: e^2 = N(T)N(S), all eight line sums 3e^2,
corners {a^2, i^2, c^2, g^2} = {N(Z1), N(Z2), N(Z4), N(Z3)} (N(alpha) even) or {N(Z3), N(Z4), N(Z2), N(Z1)} (odd), with
Z1 = s1 S + s2 conj S, Z2 = s1 S - s2 conj S, Z3 = t1 T + t2 conj T, Z4 = t1 T - t2 conj T. e rational <=> N(T)N(S) a
square <=> [T] = [S] in K*/Q*K*^2 (the norm is injective there: N(x) in Q*^2 => x in Q*K*^2, Hilbert 90). k := the
squarefree part of N(T) (odd) = c, the odd squarefree part of m^2 + n^2 (also of m'^2 + n'^2; also, checked by hand, of
the ratios of every rotation/reflection: e.g. (d + h) + i(f + b) = beta(alpha + i conj alpha) = (m + n)(1 + i)beta).
pi: any element of norm k (all lie in one class: conj pi = pi*conj(pi)^2/k; units are in Q*K*^2 since i = (1+i)^2/2;
the choice pi_p vs conj pi_p per prime, which records which middle line p divides, is absorbed in sigma, up to Q*).
tau, sigma in K* with pi tau^2 in Q*T, pi sigma^2 in Q*S (exist because [T] = [S] = [pi]). So EVERY primitive square
lands in exactly one W_k, k = c; the corner law is k = 1 (W itself); the theorem's hypothesis p = 1 (mod 8) holds for
every c of a square. Conversely a point of W_k gives a magic square of rational squares, possibly with repeated entries
(hence SHOULD 1). Factor 2: k is always odd; the factor 1 + i sits on alpha or on beta. Signs, units, conjugations
change no class and no symbol.

**Task 2 (the obstruction, as I read it).** It is not, as far as I can see, one Brauer class on W_k: it is descent on
one fibration plus Brauer-Manin on the other, joined by the class f. For a rational point P: (i) on the tau-fibre
(T global) the class f = [Z3 Z4] is the class of the descent torsor F_tau^(f) containing P; Theorem R says that torsor
is not everywhere locally soluble unless prod_{p|k}(f/p)_4 = +1 (local conditions at 2, at l | N(T), at q | f, glued
by quartic reciprocity) - a pure descent statement; (ii) on the sigma-fibre (S global) the trace is a Q-morphism
phi: F_sigma^(f) -> C_A, C_A the 2-covering of E_core(f t1 t2 k) of class A = (1, k, k) (it lifts because delta(phi)
is constantly A), and phi^*(script A) with script A = (H1/z0, k) + (H2/z0, k), H1 = z2 - z3, H2 the tangent of
z1^2 - k z3^2 + m z0^2 at a rational point, has constant local invariants with total prod_{p|k}(2f/p)_4: a Brauer-
Manin obstruction on F_sigma^(f) exactly when that product is -1. The target curve and the conic point move with sigma,
so the algebra does not obviously spread over W_k. Invariants verified numerically on C_A: 889 places x 6 random local
points, constant, total = prod(2d/p)_4 on all curves tested; the elementary form (C_A(Q) != 0 iff Im(pi^2 rho^4) lies
in -D Q*^2, D = m/k) agrees with it on 496 curves. An elementary proof of C4_d along that form was attempted and not
finished (the primes of y in Im(pi^2 rho^4) = -D y^2 need the conic point of Cassels' proof).

**Task 3 (falsifier hunt).** Two methods on the genus-1 curves y^2 = N(Z3)(sigma) over each small tau (ratpoints;
Mordell-Weil lattices with |n_i| <= 3 after Connell's map), testing N(Z4) (one diagonal) and N(Z1), N(Z2) (all of W_k):
no point for sign -1 (9 k) and none for sign +1 (5 k) either; the k = 1 control finds only the degenerate points. No
falsifier; low power (V34_k is of general type and the unobstructed sign +1 twists are empty in the same boxes). Where
points exist (the elliptic curves E_core(d s1 s2 k)), every falsifier attempt of C4_d failed (0/282) while the positive
controls fired (41/214).

**Task 4 (prior art; searches 23 Dec 2026).** Nothing found that states or implies the result. Closest:
- A. Auel, B. Singer, "The algebraic geometry of 3 x 3 magic squares of squares", arXiv:2609.09351 (Sept 2026),
  https://arxiv.org/pdf/2609.09351 : geometry of the surface V (automorphisms, simply connected resolution, Picard
  rank); proposes an etale Brauer-Manin attack, notes that, V-tilde being simply connected, etale input must come from
  covers ramified along the complement of the distinct locus; computes no Brauer group or obstruction; no quartic
  symbols, no Cassels-Tate pairing. (Plausibly the W_k are twists of such a ramified cover W -> V - not checked; their M = 0 section is 16 curves
  y^2 = x^3 - x over Q(i), the family whose twists E_core(d s1 s2 k) carry the obstruction here: consistent, not a
  statement of the result.)
- J. P. Robertson, "Magic squares of squares", Math. Mag. 69 (1996) 289-293 (congruent-number reformulation); A. Bremner,
  "On squares of squares" I, II, Acta Arith. 88 (1999), 99 (2001) (the only known seven-square square, OEIS A221669: its
  non-squares are z4 and z9, not two opposite corners, so it is not in the one-diagonal family).
- Method: Cassels 1998 and its use with quartic/Redei symbols for congruent-number curves (Z. Wang 2016, arXiv:1511.03810;
  Wang-Zhang; S. Zhang arXiv:2303.05059), as already cited by C4K; Lei-Xu arXiv:2609.23419 (Cassels pairings and higher
  reciprocity for y^2 = x(x - m)(x + 4m)) is method-adjacent only.
- Rome-Yamagishi (Res. Number Theory 11 (2025) 91, arXiv:2406.09364) is about n >= 4; Hill arXiv:2510.08286 claims a
  proof of non-existence (not examined; not peer-reviewed).

## MUST / SHOULD (exact text)

**MUST 1 (agrees with rev_lawq MUST 2; found independently from (c^2 x/p)_4 = (x/p)_4 (c/p)).** In lawq §1 after
"Q(x) := ∏_{p|k}(2x/p)₄" add: "evaluated at the squarefree representative x of the class (sign irrelevant, as
(−1/p)₄ = 1 for p ≡ 1 mod 8); Q is not a function of the class in ℚ*/±ℚ*²." All my checks use squarefree d, f.

**SHOULD 1 ("equivalently").** Replace "equivalently every 3×3 magic square of squares … has c = 1 or ∏_{p|c}(2/p)₄ = +1"
by "consequently every 3×3 magic square of squares … has c = 1 or ∏_{p|c}(2/p)₄ = +1 (a point of W_k is a magic square
of rational squares, possibly with repeated entries, so the converse needs those excluded)".

**SHOULD 2 (agrees with rev_lawq SHOULD 1; the missing lemma, with its hypotheses).** In lawq §2.2 add "(e) at odd
q ∤ s1s2(s1² + s2²), v_q(f) is even. Inert q: Z3, Z4 are q-units (q | Z3 forces q | t1 + t2 and q | t1 − t2). Split q,
components Z3± = t1T± + t2T∓, Z4± = t1T± − t2T∓: if q | Z3+ then Z4+ ≡ 2t1T+ and Z3− ≡ t1(T−² − T+²)/T− are units
(T+ ≢ ±T− as q ∤ s1s2), so v(Z3+) = v(N(Z3)) is even because N(Z3) is a square; likewise for Z4+ with N(Z4). Uses
N(Z3) and N(Z4) squares separately (not only their product)." and in §2.3 cite (e) instead of "(d3, d4 | 4s1s2)".

**SHOULD 3 (labels in the one-diagonal extension).** rev_lawq's MUST-1 sentence "The proof uses only N(Z1), N(Z2)
squares on the fibre of the trace (N(Z3), N(Z4) on the fibre of Theorem R)" mixes the two fibres' labels and can be
read as using both diagonals. Replace by: "In the labels of the τ-fibre, the chain of §2.5 uses only N(Z3) and N(Z4):
Theorem R on the τ-fibre and the trace on the σ-fibre, whose corners they are; the mirror chain uses only N(Z1) and
N(Z2). So V34_k(ℚ) = V12_k(ℚ) = ∅: no magic square with centre, edge-middles and one diagonal's corners squares has
such a c." (Checked: `thmR_test.py v34` drops C1, C2 and finds no violation.)

**SHOULD 4 (what is quoted).** State that from Cassels 1998 only the local constancy of the factors (H_i(P_v), b_i)_v
on C_A(ℚ_v) for b ∈ Sel² is used (plus Hilbert reciprocity at the global point R), and that the index convention was
fixed twice independently (C4K: alternating form; here: the only matching that kills δ(E(ℚ)) on curves with rank 1 and
Sha[2] ≠ 0).

**SHOULD 5 (scope).** Say that the result closes no k with sign +1 and not W itself, and that for k with
(k/7), (k/31) or (k/47) = −1 W_k was already locally empty (rev_lawq SHOULD 6); whether those congruences also empty the one-diagonal
variety was not checked (they are proved for full squares).

## Scripts (`<workspace>/conductor/next/rev2_wk/`, `python3 -I`, PARI 2.17.4 via cypari2, sympy)
`t1_reduction.py` (Task 1 identity); `cas.py` (own Cassels evaluator), `sel.py` (own 2-Selmer), `conv_test.py`,
`conv_test_gen.py` (convention); `c4d_test.py` (+ `c4d_neg.jsonl`, `c4d_multi.jsonl`), `bsel_check.py`, `const_test.py`,
`c4d_elem.py` (C4_d three ways); `thmR_test.py` (+ `thmR_full.out`, `thmR_v34.out`, `thmR_v34b.out`); `trace_identity.py`;
`t3_search.py`, `t3b_mw.py` (+ `t3_neg.out`, `t3b_neg.out`, `t3b_pos.out`) (falsifier hunt).

## Log
- 18:20 read lawq.md, gapmap X6/X7, ledger rows, SURFACE_W.md, G1_FULL_SYSTEM.md (not rev_lawq.md).
- 18:30 Task 1 (own derivation, `t1_reduction.py`, sympy, exact): for ANY Gaussian T = s1+is2, S = t1+it2, put
  alpha = (1+i)T, beta = S (eps = 1) or alpha = T, beta = (1+i)S (eps = 0), b+ih = alpha*conj(beta), d+if = alpha*beta,
  a^2 = n^2m'^2+m^2n'^2, i^2 = m^2m'^2+n^2n'^2, c^2 = e^2-2mnm'n', g^2 = e^2+2mnm'n' with e^2 = N(T)N(S): all 8 line sums
  equal 3e^2 identically, and the corners are exactly {a^2, i^2, c^2, g^2} = {N(Z1), N(Z2), N(Z4), N(Z3)} (eps = 1) or
  {N(Z3), N(Z4), N(Z2), N(Z1)} (eps = 0). (b+d):(h+f) = m:n. So a primitive MSS <-> (T, S) with N(T)N(S) a square and the
  four N(Zj) squares; N(T)N(S) square <=> [T] = [S] in K*/Q*K*^2 (norm is injective there: N(x) in Q*^2 => x in Q*K*^2
  by Hilbert 90); units are in Q*K*^2 (i = (1+i)^2/2), 1+i is not. Exactly one of N(alpha), N(beta) is even, so T, S can
  always be chosen with odd squarefree norm class k = c (the odd squarefree part of m^2+n^2, same for both ratios). All pi of
  norm k lie in one class (conj(pi) = pi*conj(pi)^2/k), so "same pi on both sides" is no restriction (mixed choices of
  pi_p vs conj(pi_p) for multi-prime c are absorbed by sigma' = sigma*prod conj(pi_p), up to Q*). Every MSS with c > 1
  satisfies the theorem's hypotheses (p | c => p = 1 mod 4 and not 5 mod 8). Z3, Z4 are one diagonal, Z1, Z2 the other.
- 18:35 Own Cassels-pairing evaluator `cas.py` (local points by search, PARI p-adic Hilbert symbols, conic points by
  qfsolve, tangent forms) and own 2-Selmer code `sel.py` (sampled local images). Convention fixed WITHOUT the C4K
  criterion: the right matching must give <a, delta(P)> = 1 for every Selmer a and every rational point P
  (`conv_test.py`, y^2 = x^3 - m^2 x, m = 205, 221, rank 1 with Sha[2] != 0): only "conic omitting z_i <-> b_i" gives
  1 on 24/24; each of the other five gives -1 at least once. Same convention as C4K.
- 18:35 C4_d batch (`c4d_test.py`, k in {17,41,97,977,2713,2753,4561,1241,1513}, random primitive fibres, random d with
  (d/p)=1, (k/q)=1, d of both signs, with primes inside and outside s1s2, sometimes even): own Cassels value =
  prod (2d/p)_4 on 140/140 so far, local factors constant on two random points per place; PARI ellrank as falsifier:
  A = (1,k,k) in the span of found points + torsion on 0 of 87 with product -1, on 9 of 53 with product +1.
- 18:39 C4_d batch final: own Cassels value = prod_{p|k}(2d/p)_4 on 376/376 (9 k incl. 1241 = 17*73, 1513 = 17*89;
  185 with d < 0, 61 with d even, 232 with a prime of d not dividing s1s2 - the sigma-fibre situation of the chain);
  no "nonconst"/"nolocal" failures. PARI falsifier: A in the image of found points + torsion on 0/209 with product -1
  (113 of these curves have rank >= 1) and on 31/167 with product +1 (positive control). Theorem R end-to-end
  (`thmR_test.py`, full fibre C1..C5, own local sampler at 2 (exact Z_2[i] square test), l | s1^2+s2^2, q | s1s2 and
  6 auxiliary primes): 132 fibres of 10 k, 334 locally admissible f, 0 with prod (f/p)_4 = -1; odd valuation at an
  auxiliary prime never admissible.
- 18:45 Theorem R on the one-diagonal fibre (only C3 = N(Z3), C4 = N(Z4), C5 = k(t1^2+t2^2) squares; `thmR_test.py v34`):
  395 fibres of 11 k, 972 locally admissible f (206 with |f| > 1), 0 with prod (f/p)_4 = -1; the auxiliary primes
  (3..37 and the primes of s1^2 - s2^2 below 3000) never admit odd v_q(f). 12 fibres skipped (sampler found no local
  point at p | k = 2753; re-run with a residue-class sampler under way).
- 18:45 Falsifier hunt (Task 3), two methods, neither the first reviewer's (not read): (i) `t3_search.py`: PARI ratpoints
  (hyperellratpoints, H = 3000) on the genus-1 curve y^2 = N(Z3)(sigma), S = pi*sigma^2, for every primitive tau with
  |Re|, |Im| <= 8; every point tested for N(Z4) (V34_k) and N(Z1), N(Z2) (W_k). (ii) `t3b_mw.py`: same curves moved to
  Weierstrass form (Connell's map, checked on every point: 0 map errors), PARI ellrank generators (ranks 2-4 typical),
  all sum n_i G_i + torsion with |n_i| <= 3 (tau box |Re|, |Im| <= 7). Results: sign -1 (k = 17, 41, 97, 977, 2713, 2753,
  4561, 1241, 1513): 0 points of V34_k or W_k among 155,878 lattice points + the ratpoints points; sign +1 (73, 89, 113,
  5233, 697): also 0 (218,548 lattice points); k = 1 control: 352 + 336 points, all degenerate (t1 t2 = 0), as expected.
  So no falsifier, but the hunt has little power: the sign +1 twists, which the chain does not obstruct, give no points
  either (V34_k is of general type: a (Z/2)^2-cover of P^1 x P^1 branched along two (4,4) curves).
- 18:47 Trace step re-derived by hand and checked exactly (`trace_identity.py`, sympy): with S/conj(S) = rho*W^2,
  S1 = s1*rho, X = d*S1^2*W^2, the curve d*y^2 = S1^2 W^4 - s2^2 maps to Y^2 = X(X - M')(X + M'), M' = d*S1*s2, and
  X - M' = d*S1*Z2/conj(S), X + M' = d*S1*Z1/conj(S) identically; N(rho) = 1, so cor(delta_K(Q)) = (1, k*N(Z2), k*N(Z1))
  = (1, k, k) = A once N(Z1), N(Z2) are squares and N(S) in k*Q*^2; E_{M'} = E_m over K (M'/m a square in K). C_A and
  C_B locally soluble at every bad place on 150/150 of the C4_d curves (`bsel_check.py`), so A, B in Sel^2 there.
- 18:50 Local constancy (the one quoted property, with Hilbert reciprocity, that the chain needs from Cassels' formula):
  40 C4_d curves, 889 places, 6 random points of C_A per place: constant everywhere, value = prod (2d/p)_4 on 40/40
  (`const_test.py`). Prior-art searches done (see below). First reviewer's verdict (rev_lawq.md) read only now, after
  the checks above: same verdict reached independently.
- 18:52 Theorem R, one-diagonal fibre, second run with a residue-class sampler at large p (`thmR_test.py 5 ... v34`):
  278 fibres of 10 k (now incl. 2753, 2713, 4561 with local points found everywhere), 770 admissible f (214 with
  |f| > 1), 0 violations. Lemma images seen: at 2 only f in +-Q_2*^2 (lemma (a)); at every l | s1^2+s2^2 only squares
  (lemmas (b), (c)); odd v_q(f) admissible at q | s1 only for q = +-1 mod 8 (lemma (d)), 40+ such q seen.
- 18:55 C4_d, three-prime and two-large-prime k (67609 = 17*41*97, 110449 = 17*73*89, 50881 = 17*41*73, 602809 =
  617*977): own Cassels value = prediction on 120/120; A in the PARI image on 0/73 (product -1), 7/47 (+1);
  ratpoints (next item) on these: 0/73 with product -1, 7/7 PARI-image cases and 3 more with product +1.
- 18:56 Elementary form of the trace class (derived here): for E_m, m = D*k, C_A(Q) != 0 iff some rho in Q(i)* has
  Im(pi^2 rho^4) in -D*Q*^2 (put z3 + i z2 = q(1+i)*pi*rho^2). Ratpoints on y^2 = -D*Im(pi^2 (x+i)^4), H = 3000
  (`c4d_elem.py`), on the 376 C4_d records: points on 0 of 209 with product -1; on 30 of the 31 where PARI found A in
  the image (product +1); on 0 of 136 others. A third method, using neither Cassels' formula nor PARI's descent,
  agrees with C4_d.
- 18:55 Convention test on a curve that is not a congruent-number curve, y^2 = x(x - 31)(x + 10) (rank 1, Sel^2 of
  dimension 5): the matching "conic omitting z_i <-> b_i" gives 1 on 6/6 tests, every other matching fails or is
  non-constant (`conv_test_gen2.py`; the wider scan `conv_test_gen.py` timed out on curves whose PARI points are not
  2-saturated, so it is not counted).
- 18:56 Report final. Total compute about 45 min at nice 10, every job under 5 min.
