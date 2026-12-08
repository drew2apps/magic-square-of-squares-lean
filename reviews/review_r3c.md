> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report of review_r3c, the separate hostile AI review (8 December 2026) of R3c (Demjanenko–Manin over ℚ(i) for the degenerate class; push3_cm1 and heights.md), copied from the conductor's reports folder (`reports/review_r3c.md`; sha256 b75fecf2265251b6…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/r3c/](checks/r3c/README.md). Its finding 1 is applied in `degenerate_dm/heights/heights.md`; its MUSTs 2–3 are discharged for the 108 fibres and the ρ-interval by the later work (`certify/`, `harden/`), reviewed by rev010_A. `boxK8.log` (146 KB) of its programs is not committed (sha256 c73ad9524a0d880b…). Its verdicts are an AI review's, not a person's.

# Hostile review of R3c (uniform Demjanenko-Manin for the degenerate class, push3_cm1 + heights.md)

Written with Claude (an AI model). Reviewer's own code in `<workspace>/next/push3/review_r3c/`. Nothing
sent or pushed. Tier D. Times UTC, 8 December 2026. Hard stop 08:20.

## VERDICT (final, 06:47 UTC)
**Holds with gaps. No FATAL error found.** The reduction R3c is correct: Psi_c is bounded on Y(Qbar), at a real
point alpha G + T one has (Psi_1, Psi_i) = (Im(beta^2), -Re(beta^2)) h(G), hence N(alpha - (1+i)/2) <= C0*/h(G), and on
a rank-1 fibre where G generates S(Q(i)) mod torsion, C0* < (5/2) h(G) leaves only the 8 degenerate points. Every
identity, the 16-candidate step, the whole |a|, |b| <= 8 box, Chan's (2.3) and the lower bound h(G) >= (1/2) log(c_h/2)
were re-derived with my own code and hold (the box even extends to |a|, |b| <= 10); my independent archimedean code
reproduces the claimed archimedean sups on 16 fibres (r up to 200, any rank, incl. Pell-type); and at 7 informative algebraic points on 3 fibres (fields of degree 8 and 12; the authors had none, all theirs had
Psi = 0 by Galois) the global value 8 Psi_c splits as (my g_oo) + (an exact rational combination of log p) that
matches the claimed non-archimedean pattern every time. **But nothing is proved about C0*:** the archimedean sup is
sampled, the non-archimedean sups are a sketch (p = 2 not done), and a UNIFORM theorem needs an archimedean bound valid
for all tau at once, which per-fibre interval arithmetic cannot give. So H1 is proved on no fibre yet, and the uniform
statement is a well-supported conjecture with an explicit, plausible path to a per-fibre proof.

## Findings
1. **MUST (C0* is an estimate, not a bound).** Both reports are hedged correctly in places ("NOT done", "If proved"),
   but heights.md's TOP SUMMARY says "<= 0.93 for every tau" and cm1's 4b/R5' read as if only bookkeeping remained.
   Replacement for the first sentence of heights.md TOP SUMMARY:
   > **Estimate, not a theorem:** sampling gives sup|g_oo^(1)| = |4h(G) - 2 log c_h| (at t^4 = 1) and
   > sup|g_oo^(i)| = 2 log((s1+s2)/|s1-s2|) (as t -> 0, oo) on all fibres sampled, and a proof SKETCH gives
   > g_p = 0 unless p | c_h (c = 1) or p | ab (c = i), with |g_p| <= 2 v_p log p. IF these hold, C0(1) = h(G)/2,
   > C0(i) <= (1/2) log(s1 + s2), and C0*/h(G) <= 0.770 (maximum over all 737 primitive tau with r <= 60, any
   > rank, attained at 2+i; independent review `reports/review_r3c.md`). None of the three local statements is proved.
2. **MUST (uniformity needs a parametric archimedean bound).** heights.md F4/F9 propose "interval arithmetic on Y(C)".
   That certifies one fibre at a time (enough for the 108 fibres), not all tau. A uniform theorem needs
   sup_{Y_tau(C)} |g_oo^(c)| <= 5 log c_h - 5 for every tau, i.e. control of g_oo on a one-parameter family
   (t = r/s in (1, oo)) that degenerates as r/s -> 1, -> oo and -> 1 + sqrt 2 (ab -> 0, where the c = i sup
   2 log((s1+s2)/|s1-s2|) is unbounded in the real parameter and is only bounded by log c_h because s1, s2 are coprime
   integers). Replacement for F9's last sentence: "A per-fibre certified sup (interval arithmetic, with local
   expansions at the 16 degenerate pairs, at t = 0, oo where the c = i sup sits, and at the 16 branch points) closes
   the 108 fibres; the uniform theorem needs an analytic bound for g_oo uniform in the real parameter r/s, which
   nobody has."
3. **MUST (non-archimedean sups: sketch only).** F8 (a)-(d) is a plausible Berkovich argument but the edge lengths at
   p | c_h (v vs v/2), the identification of eps, the cluster pictures at p | ab and p | s1 s2, and all of p = 2 are
   unverified. My 5 global tests are consistent with it (see 3a below) but test only 2 fibres (2+i, 4+i) and the primes
   2, 3, 5, 7, 17, 23. Say so where the per-place sups are stated ("modulo the standard theory (and the p = 2 sketch)"
   should read "modulo a sketch at every bad prime, and nothing at p = 2").
   3a. *Evidence for the pattern (new).* Non-archimedean remainders, identified exactly by lindep: 2+i quadratic point
   c = i: -2 log 7; 2+i cubic point c = 1: -(8/3) log 5, c = i: +2 log 7; 4+i quadratic point c = i: 2 log 7 - 2 log 23;
   4+i cubic point c = 1: -(8/3) log 17, c = i: 2 log 23 - 2 log 7; 7+4i quadratic c = i: 2 log 23 - 2 log 89; 7+4i
   cubic c = 1: -(8/3)(log 5 + log 13), c = i: 2 log 89 - 2 log 23. Primes dividing 2 s1 s2 always 0; c = 1 only
   p | c_h; c = i only p | ab; every value inside the claimed range. Recipe for such points (the authors had none):
   w - p(t) through 6 (resp. 5) of the 12 Q(i)-points of H over t in {0, +-1, +-i, oo} leaves a quadratic (resp.
   cubic) residual; lift to Y over a field of degree 8 (resp. 12); PARI's ellheight over nfinit of that field works.
4. **SHOULD (generator condition, per fibre).** cm1 justifies "G generates E_n(Q) mod torsion" by "ellsaturation to
   200 plus the height ratio h(P_tri)/h(G) = 4". The height ratio says nothing about saturation; primes > 200 need an
   argument. Replacement: "E_n(Q) = Z Q' + E[2] (Q' = half triangle point): p-saturation for p <= 200 by `ellsaturation`;
   for every p >= 3 by Chan (2.9) = BST: an index k has k^2 <= hhat(Q')/((1/4) log D - (1/2) log 2) <= 4.01 on the 108
   fibres. Over Q(i): p-saturation in E_n(Q) implies pi-saturation in E_n(Q(i)) for every odd Gaussian prime pi | p
   (if Q' in pi L then Q' in pi L cap conj(pi) L = pL, and 2Q' in pE_n(Q)); pi = 1 + i by `ellisdivisible` (equivalently:
   x(G+T) is not a square in Q(i) for all T in E[2], the 2-isogeny criterion; checked on 11 fibres in review_r3c)." The
   uniform statement keeps "where G generates" as a hypothesis; it is not checkable uniformly, and where it fails the
   box must be redone with the true generator (alpha in lambda^-1 Z[i]).
5. **SHOULD (C0(1) = h(G)/2 needs a sign).** 8 C0(1) <= |4h(G) - 2 log c_h| + 2 log c_h equals 4h(G) only if
   4h(G) >= 2 log c_h. True on all 737 primitive tau with r <= 60 (min 0.0013 at 29+12i, `r_signscan.py`) but not
   proved; Chan (2.3) only gives 4h(G) - 2 log c_h >= -2 log 2. Replacement: "C0(1) <= h(G)/2 + max(0, -delta)/4,
   delta = 4h(G) - 2 log c_h in [-2 log 2, (2/3) log 2]; delta > 0 on all 737 tau with r <= 60."
6. **SHOULD (simpler proof of R3c(a)).** The Jac(H)-torsion route (C1, `hside_symbolic.py`) is not needed: the two
   polynomial identities give div F_c = 2 Z_c directly (re-checked symbolically here; the sign +2 Z_c checked by
   boundedness of g_oo near all 16 degenerate pairs on 9 fibres, max 0.33 vs > 49 with the other sign). Replacement
   for the proof of (a): "By D1, 8 Psi_c(y) = sum_tau chi(tau) hhat(Q_tau(y)), a Weil height for 2 Z_c up to O(1);
   2 Z_c = div(F_c) with F_c explicit (D3), so 8 Psi_c = sum_v g_v with each g_v continuous on the compact Y^an_v and
   g_v = 0 for almost all v. The torsion of pi_H*(B_c) in Jac(H) (C1) is then a consistency check."
7. **SHOULD (wording of R3c(b) for ab < 0).** Harmless: in the ab-model (defined over Q) a real point gives
   y = (R1, conj R1) in Y(Q(i)) for either sign of ab, and then (Psi_1, Psi_i) = (Im beta^2, -Re beta^2) h(G) exactly as
   cm1 states; heights.md C2' uses the e0-model partner kappa - conj(R1) for ab < 0 and gets the opposite signs. Add one
   line to R3c(b): "use y = (R1, conj R1) in the ab-model; for ab < 0 the e0-model partner kappa - conj R1 only flips
   the signs".
8. **Not reviewed:** the Mordell-Weil sieve (cm1 step 4, the 2.68e10 bound) and the exact searches (step 2). cm1's 4b
   ("ANY explicit C0 closes the 108 fibres") depends on the sieve being right.

## Scope (item f)
If C0* < (5/2) h(G) were certified, what is proved is: **for every primitive tau with rank E_n(Q) = 1 and S(Q(i)) =
Z[i] G + E[2] (G = half triangle point), the only sigma with Z1 Z2 in e0 Q(i)*^2 are the degenerate ones** (class e0
only). Not covered: (i) the other classes e != e0 (law A says they do not occur, but law A is a per-fibre Selmer
computation, unproved in general); (ii) rank >= 2 fibres (about 60%: 43 + 16 + 1 of the 97 decided tau with r <= 22):
there (Psi_1, Psi_i) at real points is (Re, Im) of a complex quadratic form beta^T A beta in beta in C^rank, which has
isotropic vectors, so no box follows; (iii) rank-1 fibres where G does not generate. Contribution to the full problem:
on a rank-1 fibre with law A computed (r <= 30 and the other fibres of review_closure), R3c + certified C0* closes
F_tau completely (every sigma), with no law B and no Fermat step; such closures add to
cong's Corollary F (10% of fibres) and moon_dm (r <= 13). It does NOT remove the gap of the conditional closure
(review_closure.md finding 1: hypothesis (3') for EVERY non-special tau), because it needs law A on the fibre and says
nothing at rank >= 2; and everything stays conditional on the corner law (Lean only for m <= 1000).

## What I checked (own code, all in `next/push3/review_r3c/`)
| item | result |
|---|---|
| (a) R1 map, degenerate images, P_tri = -2G, conj G = iG, kappa = (1+i)G + (0,0) | TRUE, exactly on 11 fibres and identically in t (`r_fibre.py`, `r_symG.py`, `r_wash.py`) |
| (a) chi-sum identity 8 Psi_c = sum chi hhat(Q_tau), psi-terms cancel | TRUE (expansion by bilinearity; used in all global tests) |
| (a) both F_c identities, div on H | TRUE symbolically (`r_identities.py`); sign by boundedness on 9 fibres |
| (a) real-point formulas | TRUE (Hermitian pairing <l P, m P> = Re(l conj m) hhat(P)); sign note, finding 7 |
| (a) B_c^H torsion | not re-done (superseded by F_c, finding 6) |
| (b) logic bounded => box; direction; generator | correct; generator per fibre OK with finding 4; rank-1 essential |
| (c) PARI = lim h(x(2^k P))/4^k = Chan's hhat; over nfinit(a^2+1) 2x absolute | TRUE (`r_norm.py`) |
| (c) Chan (2.3), (2.9), Lemma 2.3, hypotheses; C3 | TRUE (source read; hypotheses hold for P_tri = 2Q') |
| (d) archimedean sups | reproduced to 1e-6 on 16 fibres (r <= 200, incl. Pell-type 29+12i, 70+29i, 169+70i) (`r_ginf.py`); targeted probes on 3 fibres: no excess (`r_ginf_probe.py`) |
| (d) non-archimedean pattern | consistent at 7 informative global points on 2+i, 4+i, 7+4i (finding 3a, log); not proved |
| (e) |a|,|b| <= 8 box, 1,156 cases | TRUE (`r_boxK.py`, own PARI code, cross-checked on 4 fibres); |a|,|b| <= 1 also in sympy; extended to |a|,|b| <= 10 (1,764 cases, degree <= 884): TRUE |
| (f) scope | above |

## Log
- 06:11 start; read push3_cm1.md (verdict, R1, R3, R3c), heights.md, prompt_3.md, push3_cong.md Thm 1(d), NOTE2.md,
  review_closure.md.
- 06:18 (a) identities, own code. `r_identities.py` (sympy): w^2 = F8 for w = e0 y1 y2 t^2; w^2 - ab^2 t^4 =
  -M^2 (t^4-1)^2; P^2 - F8 = (M c_h/ab)^2 (t^2-1)^4 with P = (c_h^2 t^2 - 2M^2(1+t^4))/ab; P(+-1) = ab. All TRUE
  (so div F_i, div F_1 on H are as stated: zeros/poles only over t^4 = 1 resp. t = +-1, none at t = oo).
  `r_wash.py` (sympy): my own coding of Washington's quartic->cubic map for v^2 = ab(s1^2 - s2^2 x^4) (u = x - 1,
  q = ab) satisfies the E_W equation identically, and x' = X - 2 ab s2^2, y' = Y + (a1 X + a3)/2 lands on
  S: y^2 = x^3 + 4n^2 x identically (n = ab s1 s2). kappa = image of (1:1:-q) = (4M^2, 4M^2 c_h), a Q(t)-point.
  `r_fibre.py` (exact PARI over Q(i), 11 fibres incl. ab < 0 and ab > 0: 2+i, 4+i, 5+4i, 8+3i, 12+5i, 22+19i,
  31+10i, 3+2i, 7+2i, 6+i, 9+4i): with G := image of (x, y) = (i, +1), the 8 degenerate points are exactly
  x=1+ -> O, x=1- -> (1+i)G+T1, x=-1+ -> (1+i)G, x=-1- -> T1, x=i+ -> G, x=i- -> iG+T1, x=-i+ -> iG, x=-i- -> G+T1
  (T1 = (0,0)); image of P_tri under (x,y) -> (2ix, (2i-2)y) is exactly -2G; kappa = (1+i)G + T1; conj(G) = iG
  exactly (ab-model, which is defined over Q). (1+i)-divisibility, by MY criterion (P in (1+i)S(Q(i)) iff x(P) is a
  square in Q(i), from the 2-isogeny S -> S' with kernel (0,0) and S' ~ S over Q(i) via u = (1+i)/2): x(G+T) is
  a non-square for all four T on all 11 fibres. **All of R1 confirmed.**
  Note (not an error): for ab < 0 the real points live on the e0-model, which is a Q(i)-twist of the ab-model; then
  R2 = kappa - conj(R1) and Psi_c changes sign. Only |Psi_c| enters the box, so R3c(b) holds up to sign; the
  report's R3c(b) should say "Psi_1 = +-Im(beta^2) h(G), Psi_i = -+Re(beta^2) h(G) (sign = sign(ab))", as heights.md
  C2' does.
- 06:22 (c) Chan arXiv:2004.03331 (fetched): h(P) = h(x(P)), hhat = lim h(nP)/n^2 (footnote: sometimes with an extra
  1/2); Lemma 2.1 (gcd(num x(2P), D) = 1 for non-torsion P in E_D(Q)); (2.1) for x >= D; (2.3) -2 log 2 <=
  hhat(2P) - h(2P) <= (2/3) log 2 (from (2.1) + Lemma 2.1; P in E_D(Q) non-torsion; D squarefree); Lemma 2.3
  |hhat - h| < log D + 4.6 for ALL P in E_D(Qbar); (2.9) hhat(P) >= (1/4) log D - (1/2) log 2 for non-torsion
  rational P, "first given in" Bremner-Silverman-Tzanakis (11). heights.md B1 quotes all of this correctly.
  Hypotheses for C3: P_tri = 2Q' with Q' in E_n(Q) (x(P_tri) - e_i all squares), on E_D x(P_tri) = c^2/(4m^2) >= D,
  gcd(c, 2m) = 1, c^2 >= 4m^2: all hold, so hhat(G) = hhat(Q') >= (1/2) log(c/2), c = c_h = (r^2+s^2)^2. CONFIRMED.
  `r_norm.py`: PARI ellheight = lim h(x(2^k P))/4^k (Chan's normalisation, twice Silverman's), and over nfinit(a^2+1)
  it returns exactly 2x the absolute value (4 fibres). Chan (2.3) on P_tri: hhat(P_tri) - h(x(P_tri)) = 0.208, 0.326,
  0.112, 0.229 on 2+i, 4+i, 8+3i, 31+10i (inside [-1.386, 0.462]).
- 06:24 (d) archimedean, own code (`r_ginf.gp`, `r_ginf.py`): lambda_oo(P) = Re(z eta(z)) - 2 log|sigma(z)| (PARI
  normalisation, Delta-term dropped since sum chi = 0), validated by the duplication law lambda(2P) = 4 lambda(P) -
  2 log|2y| to 1e-55 and by periodicity; Y(C) parametrised by t and 4 sheets via my map; sign of log|F_c| fixed by
  boundedness near the degenerate pairs (+log|F_c|: max 0.21 vs 156 with the other sign: div F_c = +2 Z_c confirmed).
  Grid |t| in [1e-3, 1e3] (24 x 24 x 4 sheets, 12 x 12 on 2+i) + Nelder-Mead from the 6 best samples:
    c = 1: sup|g_oo| = 0.208077 (2+i), 0.325985 (4+i), 0.007601 (12+5i), 0.212721 (22+19i), 0.228932 (31+10i),
           0.306696 (37+10i), each attained at t = +-1 and EQUAL to the claimed |4h(G) - 2 log c_h| to 1e-6.
    c = i: 3.891820 on 2+i, attained as t -> oo, equal to the claimed 2 log((s1+s2)/|s1-s2|) = 2 log 7.
  So the authors' archimedean sampling is reproduced by independent code. It is still sampling, not a bound.
- 06:27 (d) c = i archimedean sup, own code, 6 fibres: 3.891820 (2+i), 2.379168 (4+i), 10.952927 (12+5i), 0.592819
  (22+19i), 3.631352 (31+10i), 2.668808 (37+10i), all attained as t -> oo and all equal to the claimed
  2 log((s1+s2)/|s1-s2|) to 1e-6 (`ginf_*.log`, `ginf_*.json`).
- 06:30 **(d) Informative global test (new; the authors had none).** The authors' test points all had Psi = 0 by
  Galois. I used a NON-hyperelliptic quadratic point of H: on 2+i the function w - p(t), p = -12i t^4 + (-7/2-7i/2)t^3
  + (-7/2+7i/2)t + 12i, passes through six Q(i)-points of H (one over each t in {0, 1, -1, i, -i, oo}), so its residual
  zeros are the quadratic pair (-168+168i)t^2 + 49i t + (168+168i) = 0 (t t' = -i: Galois acts on this point through
  the automorphism t -> -i/t of H, which swaps the two factors of Y and forces Psi_1 = 0 but not Psi_i). Lifted to
  y = (R1, R2) in Y(L), [L:Q] = 8 (`r_global.gp`, `r_global2.py`, all exact in PARI; heights by ellheight over nfinit(L)
  divided by 8):
      8 Psi_1(y) = 0 (Galois),   8 Psi_i(y) = -0.704362709897.
  Archimedean part with MY g_oo, averaged over the 8 complex embeddings: +3.187457588213. Remainder (non-archimedean
  total) = -3.891820298111, and lindep against (log 2, log 3, log 5, log 7) gives exactly **-2 log 7 = -2 v_7(ab) log 7**:
  primes 2, 3 (| s1), 5 (| c_h) contribute 0, and p = 7 | ab contributes the extreme value the authors claim for
  c = i. |8 Psi_i| = 0.70 <= 4 log(s1+s2) = 7.78. **The local decomposition and the non-archimedean pattern of
  heights.md E2/F8 pass a test at a point where the local terms are non-zero and the global value is not forced.**
  (Log times before 06:33 were first written as estimates and corrected to `date -u` at 06:33.)
- 06:32 (d) **Second informative point, a CUBIC point of H** (degree-12 field L; w - p(t) through five Q(i)-points,
  p = 12i t^4 - (7i/2)t^3 - (7/2)t^2 + (7i/2)t - 12i - 7/2, residual 48t^3 - (48i+7)t^2 + (14i-48)t - (48i+7)):
      c = 1: 8 Psi_1 = -4.278363253513 (NON-zero), avg g_oo = +0.013471179645, non-arch = -(8/3) log 5 exactly
             (lindep [3,0,0,8,0]); only p = 5 | c_h contributes, inside [-2 v_5(c_h) log 5, +] = [-6.44, 6.44].
      c = i: 8 Psi_i = +0.671164580740, avg g_oo = -3.220655717370, non-arch = +2 log 7 exactly (p = 7 | ab only).
  |8 Psi_1| = 4.28 <= 4h(G) = 6.65; |8 Psi_i| = 0.67 <= 4 log 7 = 7.78. Primes 2 and 3 (| s1 s2) contribute 0 at
  both points, as heights.md claims. Files `global_quad_2_1.log`, `global_cubic_2_1.log`.
- 06:32 (e, partial) `r_box16.py` (own sympy code, independent of `step3_symbolic.py`): |a|, |b| <= 1, all four T
  (36 cases): identically real exactly for alpha in {0, 1, i, 1+i}, T in {O, (0,0)} (the 8 degenerate points); the
  other 28 have N(x) - 1 numerator of degree 4..12, non-zero, with NO rational root at all. So the 16-candidate step
  of R3c(c) is confirmed uniformly in tau. `r_symG.py`: conj(G) = iG, image of P_tri = -2G and kappa = (1+i)G + (0,0)
  hold identically in t.
- 06:32 `r_signscan.py`: over all 737 primitive tau with r <= 60 (any rank), 4h(G) - 2 log c_h > 0 (min 0.0013 at
  29+12i), so the claimed archimedean value |4h(G) - 2 log c_h| never needs the absolute value there, and the claimed
  bound C0*/h(G) is at most 0.7700 (attained at 2+i) on all 737.
- 06:37 **(e) The |a|, |b| <= 8 box re-checked with my own PARI code** (`r_boxK.gp`, `r_boxK.py`; my map, my group
  law over Q(i)(t), my reality test: numerator of N(x_D) - 1 in Q[t], rational roots by nfroots). First cross-checked:
  the generic x_D(alpha G + T)(t) specialised at t = r/s equals the per-fibre exact value on 2+i, 4+i, 5+4i, 8+3i
  (96 values, 0 mismatches, `r_boxK_xcheck.py`). Result K = 8 (1,156 cases, 110 s): identically real exactly the 8
  degenerate (alpha in {0,1,i,1+i}, T in {O,(0,0)}); every other numerator is non-zero (imaginary part identically 0
  as it must be), max degree 580 (the authors also report 580), **no rational root t > 1 in any case**. Also K = 1
  and K = 3 (sympy and PARI agree). CONFIRMED (`boxK8.log`, `boxK8_summary.json`).
- 06:36 (d) third informative point: quadratic point of H on 4+i (ab = 161 = 7*23 > 0, c_h = 17^2, s1 s2 = 15*8):
  8 Psi_1 = 0 (Galois), 8 Psi_i = -0.746324176689, avg g_oo = +1.632843957059, non-arch = 2 log 7 - 2 log 23 exactly
  (lindep): both p | ab contribute, with opposite signs, each at its claimed extreme |2 v_p(ab) log p|; p = 2, 3, 5
  (| s1 s2) and 17 (| c_h) contribute 0. Consistent with heights.md F8.
- 06:38 (d) archimedean sups on Pell-type and small fibres (`ginf_29_12.log`, `ginf_70_29.log`, `ginf_5_2.log`):
  c = 1: 0.001311 (29+12i), 0.000225 (70+29i), 0.042999 (5+2i), each = claimed |4h(G) - 2 log c_h| (attained at
  t^4 = 1); c = i: 14.478430, 18.003925, 7.427144 (t -> oo) = claimed 2 log((s1+s2)/|s1-s2|). On the Pell-type
  fibres (s1 - s2 = +-1) the c = 1 sup is tiny and the grid never exceeds it, so the claimed formula is not an artefact
  of a large value at t = +-1.
- 06:38 (d) 4+i cubic point (degree-12 field): c = 1: 8 Psi_1 = -7.501586436405, avg g_oo = 0.053649147745,
  non-arch = -(8/3) log 17 exactly (p = 17 | c_h only); c = i: 8 Psi_i = 0.670383049913, non-arch = 2 log 23 - 2 log 7.
  |8 Psi_1| = 7.50 <= 4h(G) = 11.66.
- 06:39 (d) targeted probes (`r_ginf_probe.py`: near the 16 branch points, t^4 = 1, t -> 0, oo at |t| = 1e+-4, 1e+-6,
  all sheets, plus 150 random Nelder-Mead starts): c = 1 on 2+i, 8+3i, 12+5i: largest |g_oo| = claimed sup to 1e-15.
- 06:40 findings 1-8, scope and the check table written at the top. Running: c = i probes, K = 10 box, 7+4i global
  tests (c_h = 5^2 13^2, ab = -23*89, M = 2^3*3*7*11: many bad primes at once).
- 06:41 (d) 7+4i (c_h = 5^2 13^2, ab = -23*89, M = 2^3*3*7*11): quadratic point: 8 Psi_i = -0.730882572064,
  non-arch = 2 log 23 - 2 log 89; cubic point: 8 Psi_1 = -11.091114799258, avg g_oo = 0.040584587131, non-arch =
  -(8/3)(log 5 + log 13) exactly; 8 Psi_i = 0.671273660940, non-arch = 2 log 89 - 2 log 23. Primes 2, 3, 7, 11 (| M)
  contribute 0; for c = 1 only 5, 13 (| c_h), for c = i only 23, 89 (| ab). 7 informative global points on 3 fibres
  now, all consistent with heights.md F8 and with the claimed C0 (|8 Psi_1| <= 0.66 * 4h(G) at worst).
- 06:41 (d) c = i probes: 3.891820 (2+i), 5.377638 (8+3i), 10.952927 (12+5i) = claimed sup, excess 0.
  Launched archimedean runs on 7 more fibres up to r = 200 (rank not restricted; Pell-type 169+70i).
- 06:45 (e) K = 10 (own PARI code, 1,764 cases, 483 s, degree <= 884): only the 8 degenerate points are real for
  any tau. With the generator condition, H1 therefore follows from C0* < 110 h(G) (|beta| < 10.5 lies inside
  |a|, |b| <= 10). (cm1's "N(beta) <= 56.25 inside |a|, |b| <= 8" is correct but conservative: N(beta) < 72.25 is
  also inside.)
- 06:44 (d) archimedean on 7 more fibres (r up to 200): 101+40i, 150+7i, 200+199i, 17+8i, 41+2i, 99+70i, 169+70i:
  c = 1 sups 0.054498, 0.147993, 0.009095, 0.149372, 0.153655, 0.340511, 0.000039; c = i sups 6.932551, 0.375245,
  0.020050, 4.716885, 0.392429, 1.478243, 21.529419: all equal to the claimed formulas to <= 5e-6.
- 06:47 final verdict written. All jobs finished.

## Scripts (all `<workspace>/next/push3/review_r3c/`, written by the reviewer, run with `python3 -I`)
`r_identities.py` (F_c identities, sympy) | `r_wash.py` (quartic -> S map, kappa, sympy) | `r_fibre.gp`, `r_fibre.py`
(exact per-fibre structure, `r_fibre.json`) | `r_symG.py` (conj G = iG, P_tri = -2G, kappa identically in t) |
`r_norm.py` (PARI normalisation, Chan (2.3)) | `r_ginf.gp`, `r_ginf.py` (own archimedean g_oo; `ginf_*.log/json`) |
`r_ginf_probe.py` (targeted probes; `probe_*.log`) | `r_quadpts.py`, `r_cubicpts.py` (informative points on H) |
`r_global.gp`, `r_global2.gp`, `r_global.py`, `r_global2.py` (global 8 Psi_c over degree-8/12 fields, lindep;
`global_*.log`) | `r_signscan.py` (sign of 4h(G) - 2 log c_h, C0*/h(G) over 737 tau) | `r_box16.py` (sympy box,
K = 1, 2; `box16_K*.json`) | `r_boxK.gp`, `r_boxK.py`, `r_boxK_xcheck.py` (own PARI box K = 1, 3, 8, 10;
`boxK*.log`, `boxK*_summary.json`). Authors' code was read only to compare (`cm1/step1_run.py`, `cm1/step3_symbolic.py`).
