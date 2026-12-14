> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push2_ctp.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 6ad9b7961a56ddef…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. rev010_B SHOULD 10: for law A, round 16's M4-H supersedes this route's verdict (applied in `LEDGER.md`).

# Push 2, prompt 3 (push2_ctp): are the residual descent classes Sha? Cassels-Tate / Redei symbols

Written with Claude (an AI model). Tier D: no person has read any of this. No novelty claimed unless a search is
reported. Nothing sent, pushed or committed. Work folder: `<workspace>/next/push2/ctp/`. Times UTC,
8 December 2026. Appended as work proceeds; the verdict at the top is updated last.

## VERDICT (interim, 03:33; final version below if time allows)
**Kill test triggered: the route is dead for the classes it targets.** [rev010_B SHOULD 10, added by INT010: for law A, round 16's M4-H supersedes this verdict: if Schinzel's Hypothesis H holds, law A fails on the fake Selmer set of infinitely many fibres.] Every residual class (844 tested) is in the
phi-Selmer group of the genus-one quotient (E12 for law A, E34 for law B), so it is either the class of a rational
point (case (i)) or a Sha element (case (ii)). Case (i) occurs for a positive proportion: on r <= 150, at least 83 of
the 918 residual classes (9.0%) are classes of actual rational points of E12/E34 that do not lift to F_tau
(68 torsion: the class e = 1 of x = +-1; 15 non-torsion, explicit points, e.g. tau = 12 + i, g_A = 7*167,
x = 1943100/1743547 with C1 and C2 squares); 274 are proved case (ii) (rank of the quotient proved, generators
saturated); 561 are undecided (mostly odd-rank quotients whose generator was not found, where more case (i) is
expected). So no argument on E12 or E34 alone (2-descent, Cassels-Tate pairing, Redei symbols, higher descents) can
prove laws A, B uniformly. The classes are separated only by higher-genus pieces of F_tau, and no single one is
responsible: sometimes the genus-3 piece {C1C2 = sq, Wt = sq} (which contains the KMS curve y^2 = C1C2Wt), sometimes
E12 x E1w, sometimes a genus-5 piece {C1, C2, X}, and for 4 of 10 tested non-torsion classes and 3 of 8 torsion
classes ONLY the whole fibre F_tau (good primes < 400).

## Log
- 02:49 start (HARD_STOP 05:00). Read the brief, push_lawAB.md, review_closure.md finding 6, IDEAS.md, NOTE2.md,
  lawcrit.py, extra.py, goodimg.py, scratch/e12check.py. PARI 2.17.4 doc of ellrank (online manual): output
  [r1, r2, s, L], r1 <= rank <= r2, r2 = dim Sel_2 - dim E(Q)[2] - s, where s = rank of Sha[2]/2Sha[4] obtained from
  the 2-part of the Cassels pairing; r1 = r2 is impossible when Sha has 4-torsion. So ellrank's upper bound ALREADY
  includes the Cassels-Tate pairing on the 2-Selmer group (a "second descent" in effect).
- 03:05 **Weierstrass form of the two classes (derived here, checked).** With A = s1^2 - s2^2 = ab, B = 2 s1 s2,
  C = N^2 (a Pythagorean triple, A^2 + B^2 = C^2):
  E12 ~ Y^2 = X(X + A^2)(X + C^2) via X = A (y + ab(x^2-1))/2, and g_A = e/core|ab| = class of X (mod +-squares);
  E34 ~ Y^2 = X(X - B^2)(X + A^2) via X = (N^2 (y + N^2 x^2) + N^4 - 2A^2)/2, and g_B = f = class of X.
  So both classes are the Kummer map at the 2-torsion point (0,0) (connecting map of the 2-isogeny phi: E' -> E whose
  dual has kernel (0,0)); E34 is the quadratic twist of E12 by -1; both have torsion Z/4 x Z/2 (as in NOTE2). The
  phi-covering of class d: E12: d w^2 = (d + A^2 z^2)(d + C^2 z^2); E34: d w^2 = (d - B^2 z^2)(d + A^2 z^2).
  Unramifiedness: div(y + X) = 2(0, ab) - 2(inf+) on E12 and 2(i,2ab) + 2(-i,2ab) - 2(inf+) - 2(inf-) on E34 (even),
  as the brief says. Torsion classes: E12 gives {1, -1, core A} mod squares (core A = the class e = 1 of x = +-1);
  E34 gives {1, -1, core(2 s1 s2)} (x = +-1). `weier_check.py`: 4,180 F_p-point tests and 112 exact rational points
  of the quartics, 0 failures.
- 03:05 `classify.py` (r <= 150, every fibre with a non-zero A- or B-kernel of `lawcrit.crit(r, s, law5=False)`, read
  from `push/lawAB/crit_2_150_nolaw5.json`): for each residual class d (non-trivial element of the kernel span) on E12
  (A) resp. E34 (B): ellrank (effort 1), 2-saturation of the points found (ellsaturation, B = 3), torsion (elltors),
  image X(E(Q)) mod squares, everywhere-local solubility of the phi-covering (own p-adic code `ctplib.els`, all bad
  primes and infinity), point search on the covering (hyperellratpoints, H = 300). First pass, r <= 150:
  A: 527 classes = 67 (i-tors) + 4 (i) + 101 (ii, proved) + 355 undecided; B: 391 = 1 + 2 + 80 + 308.
  Every residual class tested was everywhere locally soluble on the genus-one quotient (it is in the phi-Selmer
  group), as expected from "F_tau's local images are contained in E12's".
- 03:06 **Case (i) occurs, with explicit points (rigorous: the point is on the curve, its class is computed exactly).**
  (12,1), A, g_A = 7*167 (e = 7*167 * core|ab| = 17 mod squares; killed on F_tau only by the good prime 37):
  x = t1/t2 = 1943100/1743547 makes C1 AND C2 squares (canonical height 16.56); C3, C4, Wt are not squares.
  (18,17), B, g_B = 17: t = (-31185820848, 31221856649), C3 and C4 squares (height 23.26); killed on F_tau by 29.
  (24,17), B, g_B = 7*17*41: t = (1502288231, 2237714385), C3 C4 square (height 19.19); killed on F_tau by 37.
  And the torsion class e = 1 (g_A = core|ab|, points x = +-1, which do not lift because Wt = 2) is a residual class
  on 67 of the 493 A-fibres with r <= 150 (12.7% of the A-classes): case (i) by the torsion points themselves.
- 03:12 **Which sub-system first separates the case-(i) classes** (`separate.py`: images of the class at good
  primes p = 1 mod 4, 17 <= p < 400, over the F_p-points of the sub-system; "first p" listed, "-" = none < 400):
  | fibre, class | E12 / E34 alone | x Wt (genus 3, contains KMS y^2 = C1C2Wt) | E12 x E1w {C1C2, C1Wt} | {C1,C2} resp. {C3,C4} | 3-form systems {C1,C2,X} resp. {C3,C4,X} | F_tau |
  |---|---|---|---|---|---|---|
  | (12,1) A, 7*167 | - | - | 37 | - | 37 (X = C3, C4, Wt) | 37 |
  | (18,17) B, 17 | - | - | - (E34 x E3w) | - | 29 (X = C1, C2), 41 (X = Wt) | 29 |
  | (24,17) B, 7*17*41 | - | - | - | - | - | 37 |
  So the genus-3 piece E12 x KMS ({C1 C2, Wt}) does NOT separate any of them below 400; E12 x E1w (Jacobian
  E12 x E1w x E2w) separates (12,1); (18,17) needs the 2-covering {C3, C4} of E34 plus one more form (genus 5);
  (24,17) is separated by no 3-form sub-system below 400, only by the whole fibre (37).
- 03:14 **Step 1 (identification of phi), written out.** E12: the quartic y^2 = C1C2 = X^2 + Y^2 with
  X = ab(x^2-1), Y = 2N^2 x has leading coefficient (ab)^2; with v = y + ab x^2 it becomes
  Y'^2 = (v^2 - k^2)(2kv + a^4 + b^4) (k = ab, x = Y'/(2kv + a^4 + b^4)), and y + X = v - k. Moving the root v = k to 0
  and scaling gives E_A: Y^2 = X(X + A^2)(X + C^2), X = A(y + X_q)/2, Y = A x (X + C^2) (inverse x = Y/(A(X + C^2))).
  So 2(y + X_q) = 4X/A, e = class of A X, and g_A = e/|A| = X mod +-squares: **the A-class is the Kummer map
  alpha(P) = x(P) at the 2-torsion point (0,0) of E_A** (Silverman-Tate's alpha; it is the connecting map of the
  2-isogeny E_A' = E_A/<(0,0)> -> E_A dual to E_A -> E_A'; the phi of the brief is that dual isogeny, its kernel is
  the image of E_A[2] in E_A', and the unramified double cover of the brief is the pull-back of
  x = d w^2). Degenerate points x = 0, inf go to (0,0) and O: class 1 (law A); x = +-1 go to the 4-torsion points
  (+-AC, ...) with class A (e = 1); (-A^2, 0) gives -1. E34: same with N^2 in place of ab (leading coefficient N^4);
  here y + X = (N^2 + ab)(v + N^2 - 2ab)^2/(2N^2 v + 2N^4 - 4a^2b^2) (the numerator's discriminant vanishes
  identically), N^2 + ab = 2 s1^2, so f = class of (2N^2 v + 2N^4 - 4a^2b^2), and E_B: Y^2 = X(X - B^2)(X + A^2) with
  g_B = alpha(P) = X. E_B is E_A twisted by -1 (roots 0, B^2, -A^2 vs 0, -A^2, -C^2 = shift of the negatives).
  Prior art for the family: E_A = Gamma_{A,C}: y^2 = x^3 + (A^2+C^2)x^2 + A^2C^2x of arXiv:2101.08163 (torsion
  Z/2 x Z/4, "pythapotent pairs"); Pythagorean-triple Legendre curves y^2 = x(x-a^2)(x-b^2) (Naskrecki,
  arXiv:1210.6933). Not claimed new.
- 03:14 All 844 residual classes tested for local solubility (every non-torsion class not already in the image of
  the points found) are everywhere locally soluble on E_A resp. E_B: **every residual class lies in the phi-Selmer
  group of the genus-one quotient** (0 failures). So each one is either case (i) (image of a rational point) or
  case (ii) (a non-trivial element of Sha(E')[phi]) - there is no third possibility.
- 03:15 More case-(i) classes from pass2 (points found on curves of the isogeny class, mapped back by the dual
  isogeny and 2-saturated): (25,16) A 7*167, (27,14) B 41, (29,18) A 117521, (40,29) B 23, (66,31) B 7*97,
  (74,43) A 23*103, (83,14) A 17*127. Separation (`sep_i_batch2.txt`, first good prime < 400):
  | fibre, class | first separating sub-systems |
  |---|---|
  | (25,16) A | {C1,C2,C3}, {C1,C2,C4}, F_tau: 37 (not E12 x KMS, not E12 x E1w, not {C1,C2,Wt}) |
  | (27,14) B | only F_tau: 89 (no 3-form sub-system below 400) |
  | (29,18) A | **E12 x KMS {C1C2, Wt}: 41**, E12 x E34: 41, {C1,C2,Wt}: 41 |
  | (40,29) B | **E34 x {Wt} (genus 3): 37**, {C3,C4,Wt}: 37 |
  | (66,31) B | only F_tau: 37 |
  | (74,43) A | only F_tau: 61 |
  | (83,14) A | E12 x E1w: 37, all {C1,C2,X}: 37 |
  No single quotient is responsible: sometimes the genus-3 piece E12 x KMS (= {C1C2, Wt}), sometimes E12 x E1w,
  sometimes a genus-5 piece {C1,C2,X}, and for 4 of the 10 case-(i) classes so far ONLY the whole genus-49 fibre
  separates (below 400).
- 03:16 Torsion class e = 1 (g_A = core|ab|; carried on E12 by x = +-1), 8 samples (`sep_tors8.txt`): separated by
  {C1, C2, Wt} (genus 5) at 29/37 on (9,4), (20,7), (44,21), (49,16), (52,33); by NO 3-form sub-system below 400 on
  (32,13), (48,13), (52,5) (only F_tau, at 53, 53, 61). Never by E12 x KMS {C1C2, Wt} or E12 x E1w. This is the
  class A' of prompt 2; on E12 it is torsion, so no descent or pairing on E12 can remove it.
- 03:29 Higher point-search effort on r <= 70 (`pass2.py ... 4`, whole isogeny class, `cls2e4_2_70.json`,
  `pass2e4_2_70.txt`): 183 residual classes = A 113 (i-tors 14, i 4, ii 35, undecided 60) + B 70 (i 5, ii 37,
  undecided 28). New: (10,7) A, g_A = 191 is case (i) (generator of height 42 found with effort >= 3).
  **On r <= 70, at least 23 of 183 residual classes (12.6%) are classes of rational points of the genus-one
  quotient (9 non-torsion + 14 torsion e = 1); among the 95 decided classes, 23 (24%).** The undecided ones are almost
  all on quotients of odd rank bound (rank 1 under the parity conjecture) whose generator was not found; those are
  exactly where further case (i) classes would sit, so 12.6% is a lower bound, not an estimate.
- 03:20 (side checks) `anrank.py` (support only): (10,7) B: conductor 9.0e9, ellrank [0,0], analytic rank 0;
  (13,10) A: ellrank [0,2], analytic rank 0 (L(E,1) = 3.049), so its class 191 is case (ii) assuming the numerical
  L-value (Kolyvagin); (9,4) A: analytic rank 1 = ellrank. `heeg.py` (ellheegner) on (19,16) A and (22,19) A did not
  finish in 250 s (conductors ~1e12): Heegner points are not a practical source of generators here.
- 03:33 Final tally after pass2 (whole isogeny class) and the effort-4 pass for r <= 70 (`tally.py`,
  `table_2_150.txt`, one line per residual class: case, ellrank bounds, s, r2min, points, proof):
  | side | r range | classes | i-tors | i | ii | undecided |
  |---|---|---|---|---|---|---|
  | A | 2-50 | 53 | 6 | 4 | 12 | 31 |
  | A | 51-100 | 171 | 19 | 4 | 41 | 107 |
  | A | 101-150 | 303 | 42 | 2 | 67 | 192 |
  | B | 2-50 | 40 | 0 | 4 | 22 | 14 |
  | B | 51-100 | 135 | 0 | 1 | 49 | 85 |
  | B | 101-150 | 216 | 1 | 0 | 83 | 132 |
  | all | <= 150 | 918 | 68 | 15 | 274 | 561 |
  Proof of the 274 case (ii): rank 0 from ellrank on the quotient itself (2-descent + 2-part of the Cassels pairing):
  179 (A 100, B 79); rank 0 = min of ellrank's r2 over the isogeny class: 67; rank 1 or 2 = r2, generators found and
  2-saturated: 28. The torsion share (class e = 1) does not decay (11%, 11%, 14% of the A-classes by range; in
  push_lawAB's run, e = 1 survives the bad primes on 214 of 18,281 fibres r <= 300). The non-torsion case (i) count
  falls with r only because generators get harder to find (conductors ~1e12 and up; Heegner too slow). Among the
  decided classes on quotients of positive rank, 15 of 43 (35%) are case (i).
  Analytic rank (support only, `anrank_even_40.txt`): on undecided quotients with even rank bound 2 the analytic rank
  was 0 in every case computed ((13,10), (17,16), (24,1) A; more in the file), i.e. their classes are Sha elements
  that the 2-part of the Cassels pairing does not see (Sha contains (Z/4)^2 there).
- 03:33 Separation, the other 5 non-torsion case-(i) classes (`sep_i_batch3.txt`): (10,7) A 191: E12 x KMS 29,
  E12 x E1w 37, E12 x E34 41; (85,52) A 4319 and 13361: only {C1,C2,C3}, {C1,C2,C4} (29); (137,22) A: E12 x E1w 37,
  {C1,C2,C3/C4} 29; (143,16) A: E12 x E1w 37. Summary over the 15 non-torsion case-(i) classes: separated by the
  genus-3 piece containing KMS ({C1C2,Wt} resp. {C3C4,Wt}) in 3; by E12 x E1w in 5; only by a genus-5 three-form
  system in 4 ((25,16), (85,52) x2 A; (18,17) B); only by the whole F_tau in 4 ((74,43) A; (24,17), (27,14), (66,31) B).
- 03:34 Step 3 (symbols, `symbols.py`, 289 decided non-torsion classes, 15 of them case (i)): no single feature
  and no XOR of two among: root number of the quotient, s > 0, quartic symbols (d/p)_4 multiplied over the primes
  p = 1 mod 4 of N, of W, of s1 s2, (2/q)_4 over q | d, the Jacobi symbol (core(A)/d | d) and the Legendre product
  of core(A)/d over q | d (resp. core(s1 s2)/d for B) separates (i) from (ii) better than "always (ii)" plus the
  root-number parity (best: A, root number alone, 124/130 vs baseline 120/130; B: nothing beats 154/159). As
  expected: whether a Selmer class comes from a point is not a symbol law, and since case (i) exists no symbol law
  can remove all residual classes.
- 03:35 `pass3.py` (2-isogeny Selmer groups Sel (alpha on E) and Sel' (alpha' on E/<(0,0)>) from local images,
  own code `selmer.py`; rank = dim Im alpha + dim Im alpha' - 2): every residual class lies in Sel (0 exceptions,
  a second, independent check of the 03:14 statement). CONDITIONALLY on rank = r2min (for r2min = 1: the parity
  conjecture / finiteness of Sha[2^inf]), the dimension count forces Im alpha = Sel, hence case (i), for 39 more
  A-classes (38 with r2min = 1, Sel' trivial, dim Sel = dim(torsion image) + 1); no B-class is forced either way;
  522 stay ambiguous. So: case (i) on r <= 150 is 83 classes proved + 39 conditional = 122 of 918 (13.3%).
  B torsion class (144,47) B, g_B = 47*97*191 (= core 2 s1 s2): separated only by {C3,C4,Wt} and F_tau (53).
- 03:35 Torsion share to r <= 1000 (`torsshare.py` on push_lawAB's crit_*_nolaw5.json): the class e = 1 (torsion,
  case (i)) is residual on 1,629 of the 17,217 fibres with a non-zero A-kernel (by r-hundreds: 12.3, 13.7, 11.3,
  10.1, 9.4, 8.7, 9.2, 9.6, 9.1, 8.5%); the B torsion class core(2 s1 s2) on 8 fibres only. (A slow decay is
  possible: the condition is (ab/p) = 1 at every p = 1 mod 4 of s1 s2 N W.)

## Deliverables

### Answer to the brief's questions
1. **Unramifiedness and phi (step 1): confirmed, and made explicit.** e = alpha on E_A: Y^2 = X(X + A^2)(X + C^2) and
   f = alpha on E_B: Y^2 = X(X - B^2)(X + A^2), alpha(P) = X(P) mod squares (A = s1^2 - s2^2, B = 2 s1 s2, C = N^2),
   the Kummer map at the 2-torsion point (0,0); the brief's phi: E' -> E12 is the dual of E12 -> E12/<(0,0)>.
   Torsion and degenerate points: classes 1 (x = 0, inf), -1 ((-A^2, 0)), A (x = +-1: e = 1) on E_A; 1, -1 and
   core(2 s1 s2) (x = +-1) on E_B. E_B is the -1 twist of E_A.
2. **Residual classes r <= 150 (step 2):** 918 classes (A 527 on 493 fibres, B 391 on 341 fibres; no law at 5).
   All are in the phi-Selmer group (everywhere locally soluble). Case (i): 68 torsion + 15 non-torsion PROVED
   (explicit points), 39 more conditional (rank = r2min); case (ii) PROVED for 274 (rank of the quotient proved
   by ellrank on the curve or its isogeny class, generators 2-saturated); 522 undecided (generators not found).
   Full per-class table: `ctp/table_2_150.txt`; JSON with images of E(Q): `ctp/cls_merged_2_150.json`,
   conditional pass `ctp/cls3_2_150.json`.
3. **Proof used for (ii):** rank 0 by 2-descent + 2-part of the Cassels pairing (PARI ellrank) on the quotient
   (179) or on an isogenous curve (67); rank 1-2 with saturated generators (28). No separate Cassels-Tate
   computation was needed beyond PARI's; undecided even-bound cases checked analytically had analytic rank 0
   (Sha with 4-torsion), support only.
4. **Symbol rule (step 3): none found** (single symbols and pairs, see 03:34); and none can exist as a uniform law
   on E12/E34, because of case (i).
5. **Kill test: triggered.** Case (i) is a stable positive proportion in the computed range (>= 9% proved, about
   13% with the conditional ones; the torsion class alone is 8.5-13.7% of the A-residual fibres in every range of
   r up to 1000). The obstruction lives on the higher-genus part of F_tau, and not on one fixed quotient: the genus-3
   piece {C1C2 = sq, Wt = sq} (whose Jacobian is E12 x Jac(KMS), KMS: y^2 = C1C2Wt) separates 3 of 15 non-torsion
   classes; the genus-3 piece E12 x E1w ({C1C2, C1Wt}; the 2-coverings {C1 = sq, Wt = sq} of E1w joined with
   E12, i.e. {C1, C2, Wt}, separate the same ones and more) 5 of 15; some need a genus-5 system {C1, C2, C3 or C4}; 4
   of 15 non-torsion and 3 of 8 torsion classes are separated by no 3-form sub-system below p = 400, only by F_tau.

### LaTeX-ready statements (Tier D; nothing here has been read by a person)
```latex
\begin{lemma}[the pair classes are $2$-isogeny Kummer classes]
Let $\tau=r+is$ be primitive with $r-s$ odd, $\tau^2=s_1+is_2$, $s_1s_2(s_1^2-s_2^2)\neq0$, and put
$A=s_1^2-s_2^2=ab$, $B=2s_1s_2$, $C=s_1^2+s_2^2=N^2$, so that $A^2+B^2=C^2$. Let
$E_{12}\colon y^2=C_1C_2$ and $E_{34}\colon y^2=C_3C_4$ (affine in $x=t_1/t_2$) and $X_q=A(x^2-1)$. Then
$(x,y)\mapsto\bigl(\tfrac A2(y+X_q),\ A\,x\,(\tfrac A2(y+X_q)+C^2)\bigr)$ is a birational map
$E_{12}\to E_A\colon Y^2=X(X+A^2)(X+C^2)$ (inverse $x=Y/(A(X+C^2))$), and
$(x,y)\mapsto\bigl(X,\,C\,x\,X\bigr)$ with $X=\tfrac12\bigl(N^2(y+N^2x^2)+N^4-2A^2\bigr)$ is a birational map
$E_{34}\to E_B\colon Y^2=X(X-B^2)(X+A^2)$ (inverse $x=Y/(CX)$); $E_B$ is the quadratic twist of $E_A$ by $-1$.
For every rational point $P$ with $y+X_q\neq0$,
\[ e(P)\equiv A\cdot X(P),\qquad f(P)\equiv X(P)\qquad\text{in }\mathbb Q^\times/\pm\mathbb Q^{\times 2}, \]
so $g_A=e/|A|$ and $g_B=f$ are the values of the Kummer map $\alpha\colon E(\mathbb Q)\to\mathbb Q^\times/\mathbb Q^{\times2}$,
$\alpha(P)=X(P)$, $\alpha((0,0))=$ the product of the other two roots, attached to the $2$-torsion point $(0,0)$.
\end{lemma}
\begin{proof}[Sketch]
$C_1C_2=X_q^2+(2N^2x)^2$ has leading coefficient $A^2$. With $v=y+Ax^2$:
$x^2=(v^2-A^2)/(2Av+a^4+b^4)$ and $y+X_q=v-A$; translate $v=A$ to $0$ and scale, using
$2A^2+a^4+b^4=(a^2+b^2)^2=4C^2$. For $E_{34}$ put $v=y+N^2x^2$; then
$y+X_q=2s_1^2\,(v+N^2-2A)^2/(2N^2v+2N^4-4A^2)$ because $N^4-A^2=B^2$, and $N^2+A=2s_1^2$.
\end{proof}

\begin{proposition}[residual classes are Selmer classes, and some are classes of points; computer-assisted]
For every primitive $\tau$ with $0<s<r\le150$, $r-s$ odd, every non-trivial class $g_A$ (resp.\ $g_B$) allowed by the
bad-prime criterion lies in the Selmer group of $\alpha$ on $E_A$ (resp.\ $E_B$). At least $83$ of these $918$ classes
are $\alpha(P)$ for a rational point $P$ of $E_A$ or $E_B$ (none of which lifts to $F_\tau$): the class $g_A=|A|$
(i.e.\ $e=1$, $P$ of order $4$, $x=\pm1$) in $67$ cases, $g_B=\mathrm{core}(2s_1s_2)$ in one, and $15$ classes of
points of infinite order, e.g.\ $\tau=12+i$, $g_A=7\cdot167$, $x=1943100/1743547$, where $C_1$ and $C_2$ are squares.
At least $274$ are not of this form (non-trivial elements of $\mathrm{Sha}(E')[\phi]$).
\end{proposition}

\begin{corollary}
No argument that uses only the genus-one quotient $E_{12}$ (resp.\ $E_{34}$) -- a descent of any depth, the
Cassels--Tate pairing, or Redei-type symbols attached to it -- can prove law A (resp.\ law B) for all $\tau$.
\end{corollary}
```
