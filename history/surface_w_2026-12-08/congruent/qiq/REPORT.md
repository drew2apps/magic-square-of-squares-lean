> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push3_qiq.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 c90e92ee193c3a9a…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. One more change: the parenthesis after `E[2]` in "E[2] over Q(i)" is escaped with a backslash (2 times), so that Markdown does not read it as a link; it renders the same. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right.

# Push 3, prompt 2 (push3_qiq): elliptic Q(i)-quotients of the sigma-model as a second global filter

Written with Claude (an AI model). Tier D: nothing here has been read by a person. No novelty claimed. Nothing sent,
pushed or committed. Work folder: `<workspace>/next/push3/qiq/`. Times UTC, appended as work proceeds.

## VERDICT (final, 06:38 UTC; hard stop 07:00 per coordinator)
**H is not established. The brief's kill test is NOT formally triggered but comes within two curves:** on
{55+52i, 65+48i} (both root numbers -1, passes push3_cong's filter and (D1); kappa = (1,1,1,1) on both fibres) 10 of the
12 quotients E_12, E_34, E_13, E_14, E_23, E_24 (both fibres) carry VERIFIED non-torsion points (on the curve or a
2-isogenous one); the last two (E_13 and E_24 on F at 65+48i) have root number -1 over Q(i), hence odd 2^oo-Selmer corank
(2-parity theorem for curves with a 2-isogeny), and Simon reports a lower bound 1 for both, but no non-torsion point
could be extracted in the time left. If Sha is finite, H in the brief's six-quotient form is dead on this configuration.
What survives is a weaker, partly new filter (E'_1234) and a precise statement of what blocks the rest (Sha[2] over Q(i)).**
1. **Structure (proved, Tier D, every formula checked numerically):** the sigma-model is right (Z3 = (bU^2 + iaV^2)/(1+i),
   Z4 = (aU^2 - ibV^2)/(1-i)). Every Zj is linear in X = (U/V)^2, so the brief's decomposition is too coarse:
   **Jac X_kappa ~ 15 elliptic curves x one genus-2 Jacobian over Q(i)** (each genus-2 piece y^2 = c Zj Zk Zl(x^2) is
   bielliptic, Jac ~ E'_S x E''_S; the genus-3 piece is E'_1234 x J''_1234). Under X = iX' the products Z1Z2 and Z3Z4 become
   rational, so exactly four pieces are (twists of) base changes from Q: E_12 (Theorem 1(d)); **E_34 ~ E_ab^(f),
   E_ab: y^2 = x(x - a^2)(x + b^2)**, rank over Q(i) = rank E_ab^(f)(Q) + rank E_ab^(-f)(Q); **E'_1234 ~ G^(2ef),
   G: y^2 = x(x^2 + 2a^2b^2 x + N^8 - 4m^2a^2b^2)**, rank = rank G^(2ef)(Q) + rank G^(-2ef)(Q); J''_1234 (rank = rank
   Jac H_c^(2)(Q) + rank Jac H_c^(-2)(Q), not computable here). The other 12 (mixed E_jk, E'_S, E''_S) are not Q-curves
   (a_pi != a_pibar); conj(E_13[c]) = E_23[ic], conj(E_14[c]) = E_24[ic], conj(E'_123[c]) = E'_123[ic].
2. **E_34 = push3_cong's Theorem T** (F_tau = E_ab^(-1)): found independently, same criterion, same kills.
   **New: Theorem E1234** (G^(+-2ef) of rank 0 and Jac D(Q(i))_tors = (Z/2)^2 exclude the pair (e, f) on F_tau), and
   **Proposition (computed, not proved for all tau): for ef = 1, G^(-2) has the point x = -(N^4 - 2m ab)** (infinite order on
   300/300 random fibres), so E'_1234 is blind on the class (1, 1).
3. **Kill rates.** 156 violations (r, p <= 1500), 48 after Theorem 1(d): Q-reducible quotients exclude 14 (E_34 6,
   E'_1234 10, overlap 2), **8 of them new beyond push3_cong (its 42 -> 34)**. Both-odd survivors of push3_cong (J1000):
   E'_1234 kills **0 of 314** random ones (295 are class (1,1)) and **11 of 140 (7.9%)** random ones with (g, g') != (1, 1)
   (11,916 such both-odd pairs), i.e. about 0.4% of the 221,829 both-odd survivors.
4. **Non-Q-curve quotients cannot be decided by 2-descent here.** Own complete 2-descent over Q(i) (`qiq/sel2.py`,
   validated on congruent-number curves and by parity: bound = (1 - w)/2 mod 2 on 354/354 curves) gives bounds 2 to 11 on
   every one of the 354 non-Q quotients of the 34 remaining violation survivors; none is 0. A control curve of PROVED
   rank 0 (E_34 at 76+51i, f = 17) also has Q(i)-Selmer bound 6: these families carry systematic Sha[2]. Deciding the
   w = +1 ones (bounds 2 or 4 on several pairs) needs a Cassels-Tate pairing / second descent over Q(i).
5. **Chabauty over Q(i):** the four "genus-2 pieces" split, so they are not Chabauty targets; their 2-Selmer bounds over
   Q(i) are >= 4 anyway (113 pieces). The only unsplit genus-2 piece, J''_1234, is the remaining Chabauty candidate;
   its rank could not be computed.

## Log
### 04:08 Start
Read prompt_2.md, push2_joint.md (head), push2_aprime.md (R3b gcd form), scratch/cong_viol.py, z34_check.py.
- PARI 2.17.4 `ellrank` does NOT accept curves over nfinit(t^2+1) ("incorrect type in checkell over Q").
- Network: Simon's site blocked (403). But the installed Sage package ships Simon's `ell.gp` (2011 version,
  `/usr/local/lib/python3.13/dist-packages/sage/ext_data/pari/simon/ell.gp`, GPL, no system()/extern calls, read
  before use); its `bnfellrank` (2-descent over number fields) is used for the mixed pairs, read through PARI `read`.

### 04:30 Step 1 (sigma-model verified; Jacobians; Q-reductions)
- **sigma-model (verified, `qiq/step1_verify.py`):** with A = tau^2 - i conj(tau)^2 = b(1 - i), B = tau^2 + i conj(tau)^2
  = a(1 + i): Z1 = s1 U^2 + s2 V^2, Z2 = s1 U^2 - s2 V^2, **Z3 = (b U^2 + i a V^2)/(1 + i), Z4 = (a U^2 - i b V^2)/(1 - i)**,
  Z3 Z4 = [ab(U^4 + V^4) + i(a^2 - b^2) U^2 V^2]/2 (a^2 - b^2 = 4 s1 s2). 0 mismatches against the definitions on 200
  random (tau, sigma) with V = conj U; the gcd lemma kappa(x + iy) = core(g) 2^[x/g even] checked on 2,000 random
  square-norm z (0 mismatches). For normalised tau, sigma (r - s, p - q odd) the 2-power never occurs, so
  kappa1 = core(gcd(a,t2) gcd(b,t1)), kappa2 = core(gcd(b,t2) gcd(a,t1)), kappa3 = core(gcd(a',s2) gcd(b',s1)),
  kappa4 = core(gcd(b',s2) gcd(a',s1)) (primes: sigma-fibre); kappa1 kappa2 = g, kappa3 kappa4 = g' on all 156 pairs.
- **Jacobian (verified):** for C: Y^2 = al x^4 + be x^2 + ga, Jac C = y^2 = x(x^2 - 2 be x + be^2 - 4 al ga); C maps to the
  2-isogenous E': Y^2 = X(X^2 + be X + al ga) by X = ga/x^2 (so C(K) is read off E'(K)). Point counts of the six C_jk
  against their Jacobians at split primes p <= 109 (both embeddings of i): 1,422 comparisons, 0 mismatches
  (`step1b_jac.py`).
- **E_34 is a twisted base change (proved; a_p-checked):** over Q(zeta_8) put x = zeta_8 x'; C_34 becomes the rational
  quartic (f/2)(ab(1 - x'^4) - 4 s1 s2 x'^2), and x' -> -x' (acting as -1 on the Jacobian) is the descent cocycle of
  Q(i, sqrt 2)/Q(i). Hence Jac C_34 ~ (base change of) E_ab^(f) with **E_ab: y^2 = x(x - a^2)(x + b^2)** (note b^2, N^2, a^2
  is an arithmetic progression of squares, difference 2 s1 s2), and
  **rank E_34(Q(i)) = rank E_ab^(f)(Q) + rank E_ab^(-f)(Q).** Checked: #C_34(F_p) = #E_ab^(f)(F_p) at every split p
  tested (incl. p = 5 mod 8, where the twist by 2 matters).
- **E_12** = Theorem 1(d) curve (rank over Q(i) = 2 rank E_{core(e m)}(Q)).
- **Mixed E_13, E_14, E_23, E_24 are NOT Q-curves (proved per curve):** a_pi != a_pibar at some split p <= 41 on all 48
  random (tau, class) tested (an isogeny to the conjugate curve would force equality). Galois structure (derived):
  conj(Z1) = Z1, conj(Z2) = Z2, conj(Z3)(X) = i Z3(-X) and conj(Z4)(X) = i Z4(-X) up to squares (X = x^2), and
  Z1(-X) = -Z2(X); so conj(E_13[c]) = E_23[i c], conj(E_14[c]) = E_24[i c] (E_jk[c] := Jac(y^2 = c Zj Zk)). Ranks
  of the mixed curves therefore need a descent over Q(i).
- **Correction to the setup (new, simple):** every Zj is a linear form in X = (U/V)^2, so each piece y^2 = c prod_{j in S} Zj
  of X_kappa is y^2 = G(x^2) and has the extra involution x -> -x. The four "genus-2 Jacobians" are therefore NOT simple
  over Q(i): Jac(y^2 = c Zj Zk Zl(x^2)) ~ E'_jkl x E''_jkl with E'_jkl: y^2 = c Zj Zk Zl(X) (cubic) and E''_jkl:
  Y^2 = c X Zj Zk Zl(X) (quartic); the genus-3 piece splits as E'_1234 (y^2 = c Z1Z2Z3Z4(X), genus 1) x a genus-2
  Jacobian J''_1234 (Y^2 = c X Z1Z2Z3Z4(X), degree 5). So Jac X_kappa ~ 15 elliptic curves x one genus-2 Jacobian over
  Q(i), not 6 + 4 genus-2 + genus-3. Moreover E'_1234 is a base change: X = i X' turns Z1Z2Z3Z4 into the rational
  quartic (s1^2 X'^2 + s2^2)(b X' + a)(a X' - b)/2.

### 04:30 Step 2 (rank machinery)
- E_12, E_34, E'_1234: PARI `ellrank` over Q on the Q-reductions (sum of the two twists).
- Mixed curves: Simon's `bnfellrank` over Q(i) (`qiq_lib.simon_rank`; upper bound = Selmer 2-rank output minus
  dim E[2]\(Q(i)); when E[2]\(Q(i)) = Z/2 this is the 2-isogeny bound dim Sel^phi + dim Sel^phi' - 2). Caveat: at primes
  >= 30 Simon's local test is randomised (MAXPROB = 60 tries before declaring non-solubility; error probability per
  declaration about 2^-60), so its upper bounds are not certified. Validation against the Q-reductions on 11 small
  (tau, class) pairs: consistent on every case run (Simon's upper bounds are often weaker, e.g. (3,2), 17, E_34:
  Simon [1, 3], Q-reduction [1, 1]).
- Load: the machine is shared (load average about 9 on 2 cores), so Simon runs at about 70 s to several minutes per
  curve for r around 500.

### 04:30 Step 3a: E_12 and E_34 on the 48 survivors (`qiq/step3_e34.py`, `step3_e34.json`)
Survivor list rebuilt: 156 pairs, 48 survive Theorem 1(d), 36 with root number -1 on both sides (matches the brief).
**E_34 has PROVED rank 0 on some fibre for 6 of 48** (3 unordered pairs, both orientations): the fibres
(tau, f) = (76+51i, 17) and (1281+292i, 161), both with E'(Q(i))_tors = (Z/2)^2 and **C_34(Q(i)) EMPTY** (listed through
the torsion of E', `step3b_points.py`). So these configurations are excluded outright:
{76+51i, 1047+644i}, {76+51i, 1281+292i}, {1016+775i, 1281+292i}.
28 of 48 have E_12 and E_34 of proved positive rank (explicit points from ellrank) on BOTH fibres; the kill test
then rests on the mixed quotients (and the extra quotients above).

### 04:35 Checks of the splitting and of E'_1234 (`step1c_split.py`, `step1d_curveS.py`)
- Genus-2 pieces split: #C_S(F_p) = p + 1 - a_p(E'_S) - a_p(E''_S) for all four |S| = 3 pieces: 104 tests, 0 mismatches.
- E'_1234 over Q(i) = base change of Jac D, **D: y^2 = (e f/2)(s1^2 X^2 + s2^2)(b X + a)(a X - b)** over Q: 26 a_p tests,
  0 mismatches. So rank E'_1234(Q(i)) = rank Jac D(Q) + rank Jac D^(-1)(Q). D has the four Q(i)-rational Weierstrass
  points X = +-i s2/s1, -a/b, b/a, so D(Q(i)) = Jac D(Q(i))_tors as a set; if that torsion is (Z/2)^2, D(Q(i)) is
  exactly the four points with y = 0 (some Zj = 0: degenerate), and no W-point exists on that fibre with that (e, f).
- E'_S (y^2 = c prod_{j in S} Zj(X)) and E''_S (X -> 1/X) are cubic models with full 2-torsion over Q(i); Weierstrass
  models checked by 212 point counts, 0 mismatches.
- Galois structure of the extra quotients: conj(E'_123[c]) = E'_123[i c] (likewise 124), conj(E'_134[c]) = E'_234[c]
  (same for E''). E'_123[c] is the twist by c(1 - i) of the base change of F: y^2 = (s1^2 X^2 + s2^2)(b X + a) (over Q),
  so its rank is the "2-dimensional (D4) part" of rank F over Q(i, sqrt(c(1 - i))); not reducible to ellrank over Q.

### 04:35 Step 3b: E'_1234 on the 48 survivors (`step3e_e1234.py`, `step3f_e1234_points.py`)
**E'_1234 has PROVED rank 0 (Q-reduction, ellrank upper bounds 0 + 0) on some fibre for 10 of 48**, coming from three
fibres: (1478+1447i, ef = 21049 = 7*31*97), (1016+775i, ef = 20447 = 7*23*127), (1264+1031i, ef = 2737 = 7*17*23);
on all three Jac D(Q(i))_tors = (Z/2)^2, so D(Q(i)) = 4 Weierstrass points, all degenerate. Excluded:
{112+15i, 1478+1447i}, {448+157i, 1478+1447i}, {1416+679i, 1478+1447i}, {1047+644i, 1264+1031i}, {1016+775i, 1281+292i}.
**Combined with E_34: 14 of the 48 ordered survivors (7 of 24 unordered pairs) are excluded by a rank-0 Q-reducible
quotient.** Remaining: 17 unordered pairs.

### 04:40 Closed forms (sympy, `step1e_sym.py`)
- Z1Z2Z3Z4(iX) = (s1^2 X^2 + s2^2)(bX + a)(aX - b)/2 (identity checked symbolically).
- Jac D = twist by 2ef of **G: y^2 = x(x^2 + 2a^2b^2 x + N^8 - 4 m^2 a^2 b^2)** (m = s1 s2; the quadratic has
  discriminant -16 m^2 N^4, so full 2-torsion over Q(i) only). So rank E'_1234(Q(i)) = rank G^(2ef)(Q) + rank G^(-2ef)(Q).

### 04:40 Mixed quotients on the smallest remaining candidate {182+75i, 638+439i}; root numbers
- Simon (viaisog), F at 182+75i: E_13 (class 1393 = 7*199): rank in [1, 11]; E_14 (class 199): [0, 12]. Each took
  about 135 s under load. The 2-isogeny bounds are far from 0 (many bad primes), so this route proves nothing small.
- Root numbers over Q(i) (PARI `ellrootno` on the nf curve) of all 15 quotients on both fibres of {182+75i, 638+439i}:
  F at 182+75i: w = -1 for E_13, E_24, E'_123, E''_123, E'_124, E'_134, E''_234, E'_1234; w = +1 for E_12, E_34, E_14,
  E_23, E''_124, E''_134, E'_234. F at 638+439i: w = -1 for E_34, E_23, E_24, E'_123, E''_123, E'_124, E''_134, E'_234,
  E'_1234; w = +1 for E_12, E_13, E_14, E''_124, E'_134, E''_234. (E_12, E_34 have proved rank 2 or so; the w = +1
  non-Q-reducible ones are the only places where a rank-0 proof could come from.)
- Over the 17 remaining pairs: 354 distinct non-Q-reducible quotient curves, 168 with w = +1. Since 04:39 two workers
  try to PROVE rank 0 (Simon complete 2-descent, full 2-torsion) on the w = +1 curves E'_S, E''_S, interleaving pairs
  (`step4d_queue.py`, `wplus_w*.jsonl`).

### 04:42 What is uniform (statements; proofs are the derivations above, Tier D)
Notation: tau normalised, F_tau, X = (U/V)^2, a W-point gives x = sigma/conj(sigma) (N(x) = 1; x in {0, inf} or
x^4 = 1 means t1 t2 = 0, degenerate). Under X = i X' the products Z1Z2 and Z3Z4 become rational:
Z1Z2(iX') = -(s1^2 X'^2 + s2^2), Z3Z4(iX') = -(bX' + a)(aX' - b)/2. Hence exactly four pieces of Jac X_kappa are
(twists of) base changes from Q: E_12 (Theorem 1(d)), E_34, E'_1234 and the genus-2 J''_1234; the other 12 elliptic
quotients are not Q-curves (a_pi != a_pibar seen on every random case tested; conj(E'_123[c]) = E'_123[ic]).
- **Theorem E34 (new criterion, uniform).** Let E_ab: y^2 = x(x - a^2)(x + b^2). If E_ab^(f)(Q) and E_ab^(-f)(Q) both have
  rank 0, then C_34: y^2 = f[ab(x^4 + 1) + 4i s1 s2 x^2]/2 has finitely many Q(i)-points, all read off the torsion of
  E': Y^2 = X(X^2 + 2i f s1 s2 X + f^2 a^2 b^2/4) via X = (f ab/2)/x^2; if none of them has N(x) = 1 with x^4 != 1, the
  f-class f occurs at no non-degenerate W-point of F_tau. (For f = 1 the points x = +-1, +-i always lie on C_34, since
  Z3Z4(1) = tau^4; they are degenerate.)
- **Theorem E1234 (new criterion, uniform).** Let G: y^2 = x(x^2 + 2a^2b^2 x + N^8 - 4 m^2 a^2 b^2). If G^(2ef)(Q) and
  G^(-2ef)(Q) have rank 0 and Jac D(Q(i))_tors = (Z/2)^2, the pair (e, f) occurs at no non-degenerate W-point of F_tau.
- **Genus-2 piece:** J''_1234 = twist by i of the base change of Jac H_c, H_c: y^2 = (c/2) X (s1^2X^2 + s2^2)(bX + a)(aX - b),
  c = ef; since Q(i)(sqrt i) = Q(zeta_8), **rank J''_1234(Q(i)) = rank Jac H_c^(2)(Q) + rank Jac H_c^(-2)(Q)** (derived, not
  yet a_p-checked). This is the only genus-2 piece that does not split; it is the Chabauty-over-Q(i) candidate (Chabauty
  over K = Q(i) at a split p needs rank J''(Q(i)) <= 1; Siksek's restriction-of-scalars criterion allows rank <= 2).
  Its rank was not computed (PARI has no genus-2 2-descent).

### 04:42 Prior art (search done: 2 web searches + 1 fetch; not exhaustive)
- Siksek, "Chabauty for symmetric powers of curves", ANT 3 (2009); restriction-of-scalars / explicit Chabauty over
  number fields (Siksek; Balakrishnan et al., quadratic Chabauty over number fields, Israel J. Math.). Standard tools;
  nothing specific to this fibre found.
- Cain, "Gaussian integers, rings, finite fields and the magic square of squares", arXiv:1908.03236 (reformulates the
  problem over an abelian extension, Gaussian case); Auel and Singer, "The algebraic geometry of 3x3 magic squares of
  squares", arXiv:2609.09351 (genus 1, 5, 17, 49 curves in special sections, splittings over Q(i), Q(i, sqrt 2); no
  Chabauty or Weil restriction in the part read). Neither treats the sigma-model quotients above, as far as read.
  No novelty is claimed.

### 04:47 Step 4 (sample) and checks
- J''_1234 = i-twist of base change of Jac H_c: point counts over F_p (split p, incl. p = 5 mod 8) 69 tests, 0 mismatches.
- **Random sample (`step5_sample.py`, stopped early for CPU):** random order of enum_1000.json (seed 2026); the first 100
  pairs that survive Theorem 1(d) on both sides (95 of them with g = g' = 1). **E_34 excludes 14 of 100** (rank 0 of
  E_ab^(+-f) proved; C_34(Q(i)) = {x = +-1, +-i} only, all degenerate, so f is impossible on that fibre); E'_1234 excludes
  0 of 100; no rank-0 case had a non-degenerate point of norm 1. (`step5b_classify.py`; the brief asked for 2,000; the
  machine load (about 15 on 2 cores, shared with other agents) allowed 100.)
- ellrank effort 4 on undecided Q-reducible twists (lower 0 < upper 2, w = +1): no change on the 4 tried (Sha[2]-type
  Selmer excess); stopped for CPU.
- Simon on w = +1 non-Q-curves (`step4d_queue.py`): no curve finished in 8 minutes of wall time (each worker got about
  10% of a core).

### 04:57 Rank table on the 48 survivors (Q-reducible quotients; ranks over Q(i) as [proved lower, upper]; `table48.md`)
E12 = Theorem 1(d) curve (2 x rank over Q), E34 = E_ab^(f) + E_ab^(-f), E1234 = G^(2ef) + G^(-2ef). kappa from the gcd form.

| tau | sigma | kappa (F_tau) | F_tau: E12 E34 E1234 | F_sigma: E12 E34 E1234 | status |
|---|---|---|---|---|---|
| 76+51i | 1047+644i | [7, 23, 1, 17] | [2,2] [0,0] [0,2] | [2,2] [1,1] [0,4] | EXCLUDED (F_tau: E34 rank 0, C34(Q(i)) empty) |
| 76+51i | 1281+292i | [161, 1, 127, 1] | [2,2] [2,2] [1,3] | [2,2] [0,0] [2,2] | EXCLUDED (F_sig: E34 rank 0, C34(Q(i)) empty) |
| 112+15i | 1478+1447i | [31, 1, 7, 97] | [4,4] [0,2] [1,5] | [0,4] [0,2] [0,0] | EXCLUDED (F_sig: E1234 rank 0, only Weierstrass pts) |
| 182+75i | 638+439i | [199, 1, 7, 1] | [2,2] [2,2] [1,3] | [2,2] [1,3] [1,1] | all 3 Q-reducible quotients proved positive on both fibres |
| 448+157i | 1478+1447i | [1, 31, 7, 97] | [2,2] [0,4] [1,3] | [0,4] [0,2] [0,0] | EXCLUDED (F_sig: E1234 rank 0, only Weierstrass pts) |
| 469+158i | 584+389i | [1, 73, 79, 1] | [2,2] [2,4] [1,5] | [2,2] [1,1] [0,4] | open |
| 569+522i | 611+434i | [1, 7, 1, 569] | [2,6] [1,1] [0,2] | [2,2] [1,1] [1,3] | open |
| 569+522i | 1365+334i | [1, 7, 569, 1] | [2,6] [1,1] [0,2] | [2,2] [2,2] [1,1] | open |
| 572+133i | 622+191i | [191, 1, 7, 1] | [2,2] [2,2] [0,2] | [2,2] [0,4] [1,3] | open |
| 572+133i | 1146+727i | [191, 1, 7, 1] | [2,2] [2,2] [0,2] | [2,2] [1,3] [2,2] | open |
| 584+389i | 469+158i | [79, 1, 1, 73] | [2,2] [1,1] [0,4] | [2,2] [2,4] [1,5] | open |
| 611+434i | 569+522i | [1, 569, 1, 7] | [2,2] [1,1] [1,3] | [2,6] [1,1] [0,2] | open |
| 611+434i | 1231+662i | [569, 1, 1, 7] | [2,2] [1,1] [1,3] | [2,2] [1,1] [1,1] | all 3 Q-reducible quotients proved positive on both fibres |
| 622+191i | 572+133i | [7, 1, 191, 1] | [2,2] [0,4] [1,3] | [2,2] [2,2] [0,2] | open |
| 625+208i | 638+439i | [199, 439, 1, 7] | [0,4] [2,2] [1,3] | [2,2] [1,3] [2,2] | open |
| 638+439i | 182+75i | [7, 1, 199, 1] | [2,2] [1,3] [1,1] | [2,2] [2,2] [1,3] | all 3 Q-reducible quotients proved positive on both fibres |
| 638+439i | 625+208i | [1, 7, 199, 439] | [2,2] [1,3] [2,2] | [0,4] [2,2] [1,3] | open |
| 789+340i | 1047+644i | [161, 1, 1, 17] | [4,4] [1,1] [1,3] | [2,2] [1,1] [0,4] | open |
| 839+182i | 1207+908i | [23, 1, 7, 73] | [2,2] [0,4] [1,1] | [2,2] [1,1] [1,3] | open |
| 881+504i | 1182+191i | [1, 991, 7, 1] | [0,4] [1,3] [0,4] | [2,2] [1,3] [1,1] | open |
| 983+68i | 1047+644i | [7, 23, 1, 17] | [2,2] [2,2] [2,2] | [2,2] [1,1] [0,4] | open |
| 1016+775i | 1281+292i | [161, 1, 1, 127] | [2,2] [2,2] [0,0] | [2,2] [0,0] [2,2] | EXCLUDED (F_tau: E1234 rank 0, only Weierstrass pts; F_sig: E34 rank 0, C34(Q(i)) empty) |
| 1047+644i | 76+51i | [1, 17, 7, 23] | [2,2] [1,1] [0,4] | [2,2] [0,0] [0,2] | EXCLUDED (F_sig: E34 rank 0, C34(Q(i)) empty) |
| 1047+644i | 789+340i | [1, 17, 161, 1] | [2,2] [1,1] [0,4] | [4,4] [1,1] [1,3] | open |
| 1047+644i | 983+68i | [1, 17, 7, 23] | [2,2] [1,1] [0,4] | [2,2] [2,2] [2,2] | open |
| 1047+644i | 1264+1031i | [17, 1, 7, 23] | [2,2] [1,1] [0,4] | [2,2] [1,1] [0,0] | EXCLUDED (F_sig: E1234 rank 0, only Weierstrass pts) |
| 1047+644i | 1275+1256i | [1, 17, 23, 7] | [2,2] [1,1] [0,4] | [2,6] [3,3] [0,2] | open |
| 1047+644i | 1440+1117i | [17, 1, 161, 1] | [2,2] [1,1] [0,4] | [2,6] [1,1] [1,3] | open |
| 1146+727i | 572+133i | [7, 1, 191, 1] | [2,2] [1,3] [2,2] | [2,2] [2,2] [0,2] | open |
| 1182+191i | 881+504i | [7, 1, 1, 991] | [2,2] [1,3] [1,1] | [0,4] [1,3] [0,4] | open |
| 1207+908i | 839+182i | [7, 73, 23, 1] | [2,2] [1,1] [1,3] | [2,2] [0,4] [1,1] | open |
| 1207+908i | 1211+1198i | [7, 73, 23, 1] | [2,2] [1,1] [1,3] | [2,2] [1,1] [0,2] | open |
| 1211+1198i | 1207+908i | [23, 1, 7, 73] | [2,2] [1,1] [0,2] | [2,2] [1,1] [1,3] | open |
| 1231+662i | 611+434i | [1, 7, 569, 1] | [2,2] [1,1] [1,1] | [2,2] [1,1] [1,3] | all 3 Q-reducible quotients proved positive on both fibres |
| 1231+662i | 1365+334i | [1, 7, 1, 569] | [2,2] [1,1] [1,1] | [2,2] [2,2] [1,1] | all 3 Q-reducible quotients proved positive on both fibres |
| 1264+1031i | 1047+644i | [7, 23, 17, 1] | [2,2] [1,1] [0,0] | [2,2] [1,1] [0,4] | EXCLUDED (F_tau: E1234 rank 0, only Weierstrass pts) |
| 1275+1256i | 1047+644i | [23, 7, 1, 17] | [2,6] [3,3] [0,2] | [2,2] [1,1] [0,4] | open |
| 1281+292i | 76+51i | [127, 1, 161, 1] | [2,2] [0,0] [2,2] | [2,2] [2,2] [1,3] | EXCLUDED (F_tau: E34 rank 0, C34(Q(i)) empty) |
| 1281+292i | 1016+775i | [1, 127, 161, 1] | [2,2] [0,0] [2,2] | [2,2] [2,2] [0,0] | EXCLUDED (F_tau: E34 rank 0, C34(Q(i)) empty; F_sig: E1234 rank 0, only Weierstrass pts) |
| 1365+334i | 569+522i | [569, 1, 1, 7] | [2,2] [2,2] [1,1] | [2,6] [1,1] [0,2] | open |
| 1365+334i | 1231+662i | [1, 569, 1, 7] | [2,2] [2,2] [1,1] | [2,2] [1,1] [1,1] | all 3 Q-reducible quotients proved positive on both fibres |
| 1416+679i | 1478+1447i | [31, 1, 679, 1] | [2,2] [1,3] [2,4] | [0,4] [0,2] [0,0] | EXCLUDED (F_sig: E1234 rank 0, only Weierstrass pts) |
| 1431+598i | 1454+941i | [727, 1, 7, 17] | [2,2] [1,3] [1,5] | [2,2] [1,3] [2,2] | all 3 Q-reducible quotients proved positive on both fibres |
| 1440+1117i | 1047+644i | [161, 1, 17, 1] | [2,6] [1,1] [1,3] | [2,2] [1,1] [0,4] | open |
| 1454+941i | 1431+598i | [7, 17, 727, 1] | [2,2] [1,3] [2,2] | [2,2] [1,3] [1,5] | all 3 Q-reducible quotients proved positive on both fibres |
| 1478+1447i | 112+15i | [7, 97, 31, 1] | [0,4] [0,2] [0,0] | [4,4] [0,2] [1,5] | EXCLUDED (F_tau: E1234 rank 0, only Weierstrass pts) |
| 1478+1447i | 448+157i | [7, 97, 1, 31] | [0,4] [0,2] [0,0] | [2,2] [0,4] [1,3] | EXCLUDED (F_tau: E1234 rank 0, only Weierstrass pts) |
| 1478+1447i | 1416+679i | [679, 1, 31, 1] | [0,4] [0,2] [0,0] | [2,2] [1,3] [2,4] | EXCLUDED (F_tau: E1234 rank 0, only Weierstrass pts) |

### 05:05 Coordinator update; overlap with push3_cong; isogeny-descent results
- Coordinator (05:00): hard stop moved to 07:00 UTC; priority = odd-root-number survivors (kill rate, kill test).
- **Overlap:** push3_cong's Theorem T uses F_tau: y^2 = x(x - b^2)(x + a^2) twisted by +-f. F_tau = E_ab^(-1) (x -> -x), so
  Theorem T and my Theorem E34 are the SAME criterion (same pair of curves {E_ab^(f), E_ab^(-f)}), found independently
  (here as the Q(i)-quotient E_34 of the sigma-model). Its 6 violation kills = my E_34 kills ({76+51i, 1047+644i},
  {76+51i, 1281+292i}, {1016+775i, 1281+292i}). push3_cong's survivor list (`next/push3/shared/survivors_after_cong.txt`)
  already has it applied. **New relative to push3_cong: E'_1234 (curve G) and the non-Q-curve quotients.**
- E'_1234 on the 42 violation survivors of push3_cong: kills {112+15i, 1478+1447i}, {448+157i, 1478+1447i},
  {1416+679i, 1478+1447i}, {1047+644i, 1264+1031i} (8 ordered; {1016+775i, 1281+292i} was already gone) -> **34 left**.
- Correction of a false alarm (04:58): Simon's `nfqp_soluble` reported C_34 "not soluble at 1+i" for (76+51i, 17) and
  (1281+292i, 161), but the quartic had non-integral coefficients (ab/2), which the routine does not allow; after
  scaling by 4 both curves are locally soluble at every prime < 5000. So the emptiness of C_34(Q(i)) there is global
  (rank 0 + torsion), not a missed 2-adic condition. Cross-check: a_pi(E') = a_p(E_ab^(f)) at 24 and 18 split primes.
- Simon 2-isogeny descent over Q(i) is much weaker than the true 2-Selmer bound: on E' for (76+51i, 17), whose rank
  over Q(i) is PROVED 0 via Q, it returns [0, 8]. On the w = +1 quotients of {182+75i, 638+439i}: E''_124 (199) [0, 8],
  E'_234 (7) [0, 6], E''_134 (1393) [0, 10] at 182+75i; E'_134 (1393) [0, 8], E''_124 (7) [0, 12] at 638+439i. So the
  isogeny route cannot prove rank 0 here; Simon's complete descent (pair enumeration) timed out (600 s). I am writing a
  linear-algebra 2-Selmer computation over Q(i) (`qiq/sel2.py`) for full-2-torsion curves.
- Running since 05:04: E'_1234 filter on all V1500 survivors + 1,000 random both-odd J1000 survivors (`step7_odd.py`).

### 05:11 Full 2-Selmer over Q(i) (`qiq/sel2.py`): works, but the Selmer groups are large
- Implemented the complete 2-descent over Q(i) for curves with full 2-torsion as linear algebra (K(S,2)^2, local images
  by sampling at the places over 2, split p (via Q(i) -> Q_p) and inert p (via the norm)). Validated: congruent-number
  curves over Q(i), n = 1, 2, 3, 5, 6, 7, 13, 34, 41: bound = 2 rank_Q exactly; n = 17: bound 2 (Sha[2] of E_17, as
  expected). All mixed E_jk are fed through their 2-isogenous curve E'_jk = Y^2 = X(X^2 + be X + al ga), which has full
  2-torsion over Q(i).
- **Result: every non-Q-reducible quotient tried has 2-Selmer rank bound 6 to 10 over Q(i)** (about 20 curves on the
  smallest remaining pairs). This is NOT evidence of positive rank: the Q-reducible test curve E_34 at (76+51i, 17),
  whose rank over Q(i) is PROVED 0 (PARI ellrank over Q, which uses the Cassels pairing: [r, R, s] = [0, 0, 2] for each
  twist, i.e. Sha[2] of dimension 2 each), also has Q(i)-Selmer bound 6. So these families carry systematic Sha[2];
  2-descent over Q(i) cannot prove rank 0 for the non-Q-curves. A Cassels-Tate pairing or second descent over Q(i)
  would be needed; neither is available here.
- Root numbers over Q(i) of the 8 mixed E_jk (both fibres) on the 17 remaining violation pairs: the number with w = -1 is
  always even (2, 4 or 6); no pair has all 8 with w = -1. So on every remaining pair at least two of the brief's six-
  per-fibre quotients have w = +1 (rank even). Kill test now running on the only pair whose Q-reducible quotients are
  ALL proved positive on both fibres AND which has 6/8 mixed w = -1: {1231+662i, 1365+334i} (`step9_points.py`).
- E'_1234 filter on the 42 V1500 survivors of push3_cong: 8 killed (as above); on random both-odd J1000 survivors: 0
  of the first 90 (running).

### 05:22 Odd-root-number survivors: E'_1234 kill rate, and why it is blind on the class (1, 1)
- `step7_odd.py` (stopped at 05:20): V1500 survivors of push3_cong 42 -> **8 killed**; random both-odd J1000 survivors:
  **0 of 314 killed** (0 of 628 fibre-sides with upper bound 0); 295 of the 314 have (g, g') = (1, 1).
- **Reason (new, checked):** for e f = 1 the curve G^(-2) (one of the two summands of E'_1234) always carries the
  rational point x = -Q1, Q1 = N^4 - 2 m ab (in the model -2y^2 = x(x^2 + 2a^2b^2 x + Q1 Q2), Q2 = N^4 + 2 m ab: the
  right side at x = -Q1 is -8 m^2 Q1^2); it is of infinite order on 300 of 300 random fibres (`step11_c1.py`). So
  E'_1234 has rank >= 1 on the class (1, 1), and the E'_1234 filter can only act on classes with ef != 1.
  (Observed: 545 of 590 (1,1)-sides have proved rank >= 1.) Running since 05:20: the same filter on 400 random
  both-odd J1000 survivors with (g, g') != (1, 1) (21,032 such survivors, 11,916 both-odd) (`step7b_non11.py`).

### 05:25 Full 2-Selmer bounds on ALL w = +1 non-Q-reducible quotients of the 17 remaining pairs (`step8_sel2.py`)
- 168 distinct curves (all w = +1; E'_S, E''_S directly, mixed E_jk via the 2-isogenous curve), each in < 1 s:
  rank bounds over Q(i): 2 (4 curves), 4 (31), 6 (65), 8 (43), 10 (25) (`sel2_w*.jsonl`; the bound-2 curves are
  E''_123 (119) and E'_123 (119) at 1047+644i for {983+68i, 1047+644i}, E'_124 (6937) at 1182+191i for
  {881+504i, 1182+191i}, E''_123 (391) at 1047+644i for {1047+644i, 1275+1256i}). **No bound 0 anywhere; best bound per pair: 2 on 3 pairs, 4 on 6, 6 on 7, 8 on 1.** So no remaining pair is
  closed by a rank-0 quotient at the level of 2-descent.
- **Parity validation (strong):** the bound must be = (1 - w)/2 mod 2 (Cassels-Tate pairing alternating, plus the
  2-parity theorem for curves with a 2-isogeny, Cesnavicius). Observed: 168/168 w = +1 curves have even bounds and
  60/60 w = -1 curves (`step8b_parity.py`) have odd bounds (3 to 11). This checks sel2.py and the root numbers together.
- Validation curves: E34 at (2+i, f = 1) rank 1: Selmer bound 1; E34 at (182+75i, 7) rank 2: bound 4; E34 at
  (76+51i, 17) proved rank 0: bound 6 (Sha[2] of dimension 6 over Q(i), consistent with PARI's s = 2 + 2 over Q for the
  two twists plus the isogeny).
- Reading: the w = +1 quotients with bound 2 (3 pairs) are rank 0 or 2; deciding needs the Cassels-Tate pairing on
  Sel^2 over Q(i) (a 4-descent), which is the precise missing tool for H.

### 05:27 All 354 non-Q-reducible quotient curves of the 17 remaining pairs: Selmer bounds; Chabauty candidates
- w = -1 curves: 186/186 odd bounds (3 to 11); w = +1: 168/168 even (2 to 10). Mixed E_jk bounds range 3 to 11.
- Genus-2 pieces C_S (|S| = 3; J(C_S) ~ E'_S x E''_S): smallest 2-Selmer rank bound of J(C_S)(Q(i)) over the 113
  distinct pieces is 4 (then 6, 6, 7, 7, ...). Chabauty over Q(i) (rank <= 1) or Siksek's restriction-of-scalars
  version (rank <= 2) therefore has **no certified candidate** among them; their true ranks may be lower (Sha[2]).
  The unsplit genus-2 piece J''_1234 (rank = rank Jac H_c^(2)(Q) + rank Jac H_c^(-2)(Q)) could not be computed (PARI 2.17
  has no genus-2 descent; eclib/mwrank in the installed passagemath fails with an NTL error).

### 05:29 E'_1234 on both-odd survivors with (g, g') != (1, 1) (`step7b_non11.py`, stopped at 140 for CPU)
**11 of 140 killed (7.9%)** (random sample, seed 909, of the 11,916 both-odd J1000 survivors of push3_cong with
(g, g') != (1, 1)); each kill is a fibre with G^(+-2ef) of proved rank 0 (ellrank, Cassels pairing included) and
Jac D(Q(i))_tors = (Z/2)^2. Killed pairs: (241+30i, 884+565i), (934+887i, 735+656i), (949+920i, 282+233i),
(340+233i, 447+148i), (949+476i, 95+2i), (95+2i, 851+84i), (124+19i, 678+619i), (867+488i, 447+148i),
(956+299i, 865+608i), (335+328i, 633+142i), (343+222i, 335+328i). Together with 0/314 on the (1, 1) class (blind,
see 05:22) the E'_1234 kill rate on the whole both-odd population is about 0.4% (11,916/221,829 of it is non-(1,1)).

### 05:29 Kill-test scan (`step12_kill_scan.py`, `step12b_kill_scan_D1.py`)
Root numbers over Q(i) of the 8 mixed E_jk (both fibres) on random both-odd J1000 survivors: number with w = -1 is
always even: {0: 8, 2: 51, 4: 80, 6: 48, 8: 13} of 200; among survivors that also pass (D1) (7,349 non-self pairs):
{0: 6, 2: 57, 4: 77, 6: 52, 8: 8} of 200. On the 4% with all 8 w = -1, every one of the brief's twelve quotients has
odd-type parity (E_12 = 2 x odd rank over Q; E_34 = sum of two twists), so if Sha is finite ALL TWELVE have positive
rank there, and the kill test (explicit points) would trigger once points are found. Running since 05:27: explicit
points on {55+52i, 425+416i} (all 8 mixed w = -1; passes D1; 55+52i is the last open T' fibre of push2_aprime).

### 05:37 Kill test on {55+52i, 425+416i} (kappa = (1,1,1,1) on both fibres; both-odd; passes D1) — in progress
- Caution found: Simon's viaisog lower bound "1" is NOT always backed by a returned non-torsion point (on E_13, E_23,
  E_24 at 55+52i it returned only (0,0)); so every claimed point is re-verified (ellisoncurve + ellorder = 0 over Q(i)),
  and for the mixed E_jk the search is run on the 2-isogenous curve E'_jk (full 2-torsion; same rank).
- F at 55+52i: E_12 rank 2 (ellrank points over Q), E_34 >= 1 (point), **E_13, E_14, E_23, E_24 each have a VERIFIED
  non-torsion point** (`kt_isog.jsonl`, `step13b_verify.py`). So all six quotients of the brief on this fibre have proved
  positive rank. F at 425+416i: E_12 rank 2, E_34 [1, 1]; mixed running.

### 05:45 Extended quotients on {55+52i, 425+416i}
Root numbers / full 2-Selmer bounds over Q(i) of E'_S, E''_S (kappa = (1,1,1,1), c = 1):
- F at 55+52i: E'_123 w +1 bound 4; **E''_123 w +1 bound 2**; E'_124, E''_124, E'_134, E''_134, E'_234, E''_234 all w -1
  (bounds 7, 5, 9, 7, 9, 7).
- F at 425+416i: E'_123 w +1 (8), E''_123 w -1 (7), E'_124 w -1 (7), E''_124 w +1 (4), E'_134 w +1 (4), E''_134 w +1 (6),
  E'_234 w +1 (4), E''_234 w +1 (6).
- E'_1234 has rank >= 1 on both fibres (class ef = 1, point x = -Q1 on G^(-2)).
- E''_123 at 55+52i (w = +1, Selmer bound 2: rank 0 or 2): Simon (viaisog, LIM3 = 6) found no point in 312 s; none of
  its 2-isogenous curves has full 2-torsion over Q(i), so the isogeny trick for a sharper Sel^2 does not apply with
  `sel2.py`. **If its rank is 0, the extended filter could still act on this configuration; deciding it needs the
  Cassels-Tate pairing over Q(i).**

### 06:02 Kill test moved to the smallest candidate {55+52i, 65+48i}
Scan of D1-passing both-odd survivors by size (`step12c_small.py`): the smallest pairs with all 8 mixed E_jk of root
number -1 are {55+52i, 65+48i}, {55+52i, 104+95i}, {55+52i, 216+65i}, {55+52i, 340+117i}, {65+48i, 340+117i},
{216+65i, 340+117i}. On {55+52i, 65+48i}: kappa = (1,1,1,1) on both fibres (so the four mixed curves on 55+52i are the
ones already given verified non-torsion points above); E_12: rank 2 (55+52i) and 6 (65+48i) over Q(i), explicit;
E_34: >= 1 on both (explicit points on E_ab^(-1) at 55+52i and E_ab^(+1) at 65+48i). Remaining: the four mixed curves
on 65+48i (running, `kt65_isog_*.log`). The 425+416i run was stopped (too slow at about 14% of a core per process).

### 06:27 Kill test {55+52i, 65+48i}: status
Verified (ellisoncurve + ellorder = 0 over Q(i)) non-torsion points, on the curve or on a 2-isogenous curve (rank is an
isogeny invariant):
| fibre | E_12 | E_34 | E_13 | E_14 | E_23 | E_24 |
|---|---|---|---|---|---|---|
| 55+52i | rank 2 (ellrank points) | >= 1 (point on E_ab^(-1)) | point (E') | point (Jac) | point (E') | point (E') |
| 65+48i | rank 6 (ellrank points) | >= 1 (point on E_ab^(+1)) | **none yet** (Simon claims lower bound 1 on E', partner and Jac but returns no non-torsion point) | point (E') | point (E') | **none yet** (Simon lower bound 1, no point returned) |
Root numbers over Q(i): all 8 mixed curves w = -1 (so, if Sha is finite, all have odd, hence positive, rank). So 10 of the
12 quotients of the brief carry proved positive rank; the last two are pending at the time of writing.

### 06:38 Final state of the kill test and of the runs
- {55+52i, 65+48i}: verified points for E_13, E_14, E_23, E_24 on 55+52i and for E_14, E_23 on 65+48i (`kt_isog.jsonl`,
  `kt_55_52_425_416_w*.jsonl`); E_13 and E_24 on 65+48i: three root shifts of the 2-isogenous curve, the isogenous
  partners and the Jacobian itself were tried (Simon viaisog, LIM3 = 5 or 6): Simon's lower bound is 1 each time, but
  every returned point is torsion. (Simon's lower bound alone is not accepted here: on 55+52i it also said 1 for E_13 with
  only (0,0) returned, and the point was then found on the isogenous curve.)
- Under the extended (15-quotient) reading the configuration is less clear: on 55+52i, E''_123 has w = +1 and Q(i)-Selmer
  bound 2 (rank 0 or 2), and E'_123 w = +1 bound 4; on 65+48i not computed. These are where a rank-0 proof (Cassels-Tate
  over Q(i)) could still revive a filter of this kind.
- Not done (time, CPU shared with other agents at load 7 to 15 on 2 cores): the brief's 2,000-pair sample (100 done before
  Theorem T existed; 314 + 140 after), every tuple of the fibre's local Selmer set (only the gcd-form tuple used), the
  genus-2 piece J''_1234, a Cassels-Tate pairing over Q(i).
- Files: `next/push3/qiq/` — `qiq_lib.py` (sigma-model, Jacobians, Q-reductions, Simon wrappers, torsion point lists),
  `sel2.py` (complete 2-descent over Q(i)), step*.py (each labelled), logs and JSON/JSONL outputs, `table48.md`.
- 06:36: remaining point searches stopped (E_13 on 65+48i via the Jacobian and via the isogenous partner: no point by then). No background processes of this agent left running.
