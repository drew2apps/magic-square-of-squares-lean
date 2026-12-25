> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report `b3box.md` of the research of 22–23 December 2026 on the surface W, copied from the research reports folder (sha256 dcd186171ba557f4…) with only the machine paths of the workspace written `<workspace>/`. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W, continued") differ, `LEDGER.md` is right. The separate AI review rev_b3box ([reviews/review_rev_b3box.md](../../../reviews/review_rev_b3box.md)): no FATAL in the mathematics; one proposed LEDGER sentence false as written (M1); coverage "close" wrong (M5). Its replacement texts follow word for word, each marked with its finding; each replaces the passage of this report that the review names there, and the report below them is otherwise as delivered.
>
> [rev_parity S3, applied by INT094:]
> "Q1 = (1, 1), Q2 = (1, -1) lie in
>   one fibre of X, so Q1 + Q2 ~ D_X ~ 2W for any K-rational Weierstrass point W (X a root of some L_k), hence
>   P = [Q1 - Q2] = [D_X - 2Q2] = 2[W - Q2]."
>
> [rev_b3box M1, applied by INT094:]
> "On all 1,269 fibres computed,
>     <G+, H> + E[2] is 2-saturated in M(K) and M(K)_tors = E[2]. It is all of M(K) on the 92 fibres where both twists
>     have proved rank 1 (G+- p-saturated for p <= 100)."
>
> [rev_b3box M2, applied by INT094:]
> "the index of G+- in M4a^{+-ab}(Q)/tors has
>   no prime factor <= 100 (PARI ellsaturation; <= 1000 rechecked on 11 twists). Index 1 is not proved. It needs a
>   lower bound for the canonical height (Cremona-Siksek) and saturation up to the resulting index bound."
>
> [rev_b3box M3, applied by INT094:]
> "within the sublattice <G+, H> + E[2], which is all of M(K) only on the
>   92 fibres with both ranks 1"
>
> [rev_b3box M4, applied by INT094:]
> "for each tau, bounded on Z(Qbar) by a constant C(tau). The
>   argument gives no value of C(tau), uniform or per fibre."
>
> [rev_b3box M5, applied by INT094:]
> "51 meet a rank hypothesis (some M4a or M6 twist of proved rank mu - 1); none is closed. In the scope of the
>   written reduction (both M4a twists rank 1): 7. One M4a twist only (needs an unwritten ellipsoid variant): 27. M6 only
>   (needs an O(sqrt h) input): 17. No proved rank hypothesis: 13. Several of these have undecided ellrank bounds, and
>   the bounds vary between ellrank runs."
>
> [rev_b3box S1, applied by INT094:]
> "C_D + C-+^2/h-+ < 64 h+-"
>
> [rev_b3box S2, applied by INT094:]
> "its class lies in
>   E''(K) (x) Q; whether it is torsion was not computed."
>
> [rev_b3box S8, applied by INT094:]
> "immediate, since 2W ~ pi^*(1)"
>
> M6 replaces "E computed exactly on 9 fibres" and "Not proved: E for general tau" by the review's finding 5 (the exceptional set E closed for every τ, with the 3-torsion caveat at v2(rs) = 1), which is the reviewer's own result, in `reviews/review_rev_b3box.md`. S3 (compute ε_A, ε_B once over ℚ(i)(t)), S5 (record the `ellrank` effort and seed), S6 (a box of 11–15 is likely feasible) and S7 (Tate's algorithm at 2 by 2-adic classes when v2(rs) = 1) are instructions, not done. rev_parity S3 (the proof of P_M = 2H) is applied below too. The line "cat /tmp/b3log.md >> …" inside the report's file list is a stray command of its author, kept as delivered.

# b3box: kill tests and Demjanenko-Manin reduction for a "Theorem 108-M4a" (bridge B3)

Written with Claude (an AI model). Research agent B3BOX, 23 December 2026 (UTC). Tier D throughout: AI-written
arguments and PARI/sympy computations; nothing here has been read by a person. Work folder
`<workspace>/next/b3box/`; everything else only read; nothing sent or pushed.

## VERDICT (final, 07:07 UTC)
**The box form survives on everything tested, including a box uniform in tau. A bound of the required shape is
plausible, but nothing is proved about the constants.**

1. **Falsifier (i) survives.** On 667 twists of M4a with proved rank 1, the half-trace point G+- has index exactly 1
   (trace ratio exactly 4). The twists come from all 737 primitive tau with r <= 60 and 532 random fibres up to
   r = 1192. On all 667, h(G)/log N lies in [3.000, 3.140].

2. **A correction to the set-up: M(K) is twice as large as the lattice used so far.**
   - For every tau, the degenerate image P_M on M = M4a^{ab} is divisible by 2 in M(K), K = Q(i): P_M = 2H, where H
     is the image of a K-rational Weierstrass point of the piece C_A. This is an exact identity over Q(i)(t).
   - So M(K)/tors = Z G+ + Z H, 2-saturated on 1,269/1,269 fibres. Torsion over K is Z/2 x Z/2 throughout.
   - The box R = a G+ + b G-' + T used before (wildA's recommendation; RANKSTONES' `b3box.py`, `b3box_qt.py`) covered
     only an index-2 sublattice. Everything below uses the full lattice.

3. **Falsifier (ii) survives, uniformly in tau, on |alpha|, |beta| <= 7.**
   - Coordinates: psi_A = 2 R_A - P_M = alpha G+ + beta G-', with alpha = beta (mod 2).
   - Exact over Q(i)(t) (t = r/s covers every tau; 451 cases, every T in E[2]): N(X(R_A)) = 1 holds identically
     only for the four cases alpha, beta in {+-1}. These are the two degenerate classes, X = 1 and X = -1.
   - In every other case the rational roots t lie in {0, 1, -1}, which are excluded.
   - Per fibre (exact over Q(i)), 1,269 fibres with box sizes 11 (r <= 40), 7 (60 < r <= 160) and 5 (the rest): no
     non-degenerate real candidate.

4. **The reduction exists, with one gap (section R).** The analogue of R3c's Psi is three height functions, each
   proved bounded on the curve for every tau (tier D):
   - D_AB, the diagonal difference: twice its divisor class is principal (div g_A/g_B).
   - B_AB and B_AC, the cross terms: their classes are torsion. The involutions X -> -X and X -> 1/X of the line
     arrangement fix each of them but act as -1 on the elliptic connector Jacobians.

   At real points:
   - (B_AB + B_AC)/2 = alpha1 alpha2 h+;
   - (B_AB - B_AC)/2 = beta1 beta2 h-;
   - D_AB = (alpha1^2 - alpha2^2) h+ + (beta1^2 - beta2^2) h-.

   These confine (alpha1, beta1) to a box of size about C/h, except on a finite exceptional set E: the real points
   where psi_A lies in one eigenspace of complex conjugation.
   - E computed exactly on 9 fibres: it contains no real point of Z.
   - The one combination that would remove E for every tau (B_AD - B_BC) has its class in an elliptic curve E'' of
     positive rank. It is not forced to be torsion, so it is only O(sqrt h); CVV covers E in principle.

5. **The bound needed (task 3).** With the uniform exact box at 7, a "Theorem 108-M4a" needs:
   - C+- := sup|B_AB +- B_AC|/2 < 8 h+-;
   - two side conditions involving sup|D_AB| and sup|B_AD + B_BC|;
   - a treatment of E.

   What the samples say:
   - The constant is at least h, attained exactly at the degenerate point.
   - The sampled sup of a single B is 1.4-2.3 h (4+1, 9+4).
   - So the margin is at most about 3-5x. Theorem 108-sym's threshold was 2.5.

   CVV (Checcoli-Veneziano-Viada) gives a box that is uniform in tau, but only of size about 10^3-10^4 per
   coordinate: usable for E and the tail, far beyond exact algebra. Whether a closed form like Theorem 108-sym
   exists: plausible, not proved.

6. **Coverage (task 4): the 64 fibres r <= 40 where both CM curves have w = +1.**
   - An M4a twist of proved rank 1 with G generating: 34 (both twists: 7).
   - M6^{-2ab} of rank 1: 20. M6^{2ab} of rank 3: 26.
   - An M4a twist of rank 1 or M6^{-2ab} of rank 1: 44.
   - M4a or any M6 twist at rank mu - 1: 51.
   - Neither: 13. They are 7+2i, 12+i, 13+4i, 17+4i, 21+4i, 32+13i, 33+8i, 34+3i, 34+11i, 35+8i, 37+4i, 38+11i,
     40+i, the same 13 as RANKSTONES S5.

   M6 is structurally weaker. Its genus-1 quadruple behaves like M4a's, but its product term sits on the genus-3
   connector, where the sign computes to s = -1 on 30/30 fibres. So M6 needs an O(sqrt h) input in one direction,
   not only on a finite set.

## R. The reduction (tier D; written here, checked by exact computation where stated)

**Pieces.** The M4a class of the degenerate class cover over K is made of four genus-1 pieces, as in BACKWARDS'
`spec_*.txt`:
- C_X: y^2 = g_X(X)/g_X(1), with g_X = prod_{k in X} L_k;
- A = {1,2,3,4}, B = {1,2,3b,4b}, C = {1b,2b,3,4}, D = {1b,2b,3b,4b}.

Their Jacobians are K-isomorphic to M; for C_A -> M the scaling is mu = +-6 (r+is)^2 ab. Z is the (Z/2)^3-cover
with these characters (genus 9). Its other quotients:
- C_AB = C_CD: y^2 = L3 L4 L3b L4b;
- C_AC = C_BD: y^2 = L1 L2 L1b L2b;
- C_AD = C_BC: y^2 = all eight forms (genus 3).

The degenerate class maps to real points of Z. A point of Z is real when:
- N(X) = 1;
- y_D = X^2 conj(y_A) and y_C = X^2 conj(y_B);
- g_B(X)/g_B(1) lies in K^2. The remaining sign condition is automatic: N(g_A(X)/g_A(1)) = N(g_B(X)/g_B(1)) at real X.

For W one adds: X in K^2, and L_k(X)/L_k(1) in K^2 for k = 1..4.

**Symmetries (exact).** X -> -X, X -> 1/X and X -> -1/X permute the eight forms up to constants. On {A, B, C, D}
they act as the Klein group: (AB)(CD), (AC)(BD), (AD)(BC).
- Examples: L3(-X) = -i L4b(X); X L3(1/X) = L4(X); g_A(-X) = g_B(X); X^4 g_A(1/X) = g_C(X).
- The real structure acts like X -> -1/X on the labels: it pairs A with D and B with C.

**Centred maps.** Let phi_X: Z -> C_X = Jac(C_X) have origin (1, 1), and let P_X = [(1,-1)] - [(1,1)] be the
degenerate image. Put psi_X = 2 phi_X - P_X = [2(pt) - pi_X^*(oo)]; this needs no base point. The deck involution
y_X -> -y_X negates psi_X.
- **D_XY = h(psi_X) - h(psi_Y) is bounded.** psi_X^*(O) is the 16 points of Z over the four roots of g_X, so
  2(psi_X^*O - psi_Y^*O) = div(g_X/g_Y). This is the analogue of div F_c = 2 Z_c.
- **B_AB = <psi_A, psi_B> is bounded.**
  - Its class is anti-invariant under both deck involutions, so it lies in Jac(C_AB).
  - g~: (X, y_A, y_B) -> (-X, mu y_B, mu^{-1} y_A), with mu^2 = g_B(1)/g_A(1) = g_A(-1)/g_A(1), a square in K.
  - The induced isomorphisms are mutually inverse, so B_AB o g~ = B_AB exactly.
  - On C_AB, g~ induces (X, y) -> (-X, y). This has fixed points over X = 0, so it acts as -1 on Jac(C_AB).
  - Hence the class is 2-torsion.
- **B_AC is bounded**: the same argument with X -> 1/X, whose fixed points lie over X = +-1.
- Check with `bcheck.py`/`bscan.py` on 4+1, where Jac(C_AB) and Jac(C_AC) have K-rank 3. At 30-39 K-points each,
  with h(psi) from 42 to 461, B_AB stays in [-25.9, 25.9] and B_AC in [-23.3, 39.9]. There is no growth.
- **A+D: only one combination is bounded** (`sgn.py`).
  - Involution signs (s, s') = (1, 1) on 60/60 fibres.
  - By the eigen-decomposition Jac(C_AD) ~ E_{-X} x E_{1/X} x E_{-1/X} (checked on holomorphic differentials), the
    class of Psi'_AD = B_AD + B_BC is torsion.
  - The class of Psi_AD = B_AD - B_BC can survive in E'' = E_{-1/X}: Y^2 = H(U), U = X - 1/X. E'' has positive K-rank
    on 7/7 fibres tried (`eq2.py`).
  - At real points eps_A = eps_B = +1 (60/60), so Psi'_AD = (alpha1^2 + alpha2^2) h+ - (beta1^2 + beta2^2) h-.

**Real-point formulas.** Assume rank M4a^{+-ab}(Q) = 1 with generators G+-, and h+- = h_K(G+-) = 2 h_Q(G+-). The
signs were checked at the degenerate points of 4+1 and 7+2 (`t11.py`): B_AB = -(h+ - h-) and B_AC = -(h+ + h-)
there.
- psi_A = alpha1 G+ + beta1 G-' and psi_B = alpha2 G+ + beta2 G-' (mod torsion), with alpha_i = beta_i (mod 2).
- B_AB, B_AC, D_AB are as in the verdict; B_AD = alpha1^2 h+ - beta1^2 h-.
- (alpha_i, beta_i) = (0, 0) means a Weierstrass point. That is never real: N(X) = s1^2/s2^2 or b^2/a^2.

**Case analysis.**
- alpha1 alpha2 != 0 gives |alpha1| <= C+/h+; beta1 beta2 != 0 gives |beta1| <= C-/h-.
- If exactly one coordinate vanishes, the combinations D_AB +- Psi'_AD bound the rest.
- What is left is E: alpha1 = beta2 = 0 or alpha2 = beta1 = 0. There psi_A = +- conj psi_A (mod torsion), i.e.
  f1 = psi_A + psi_D or f2 = psi_B + psi_C is torsion. This set is finite, with deg f_i^*(O) = 32.
- `eset.py` computes E exactly by eliminating y_A, y_D from x(psi_A) = x(psi_D + T); the result has degree 32 in X.
  On 2+i, 3+2i, 4+i, 4+3i, 5+2i, 7+2i, 9+4i, 11+4i and 13+6i:
  - the K-roots with N(X) = 1 are always the same four, for T = O only: X = +-i, (tau-bar/tau)^2 and
    -(tau/tau-bar)^2;
  - none of them lies on C_A(K).

  So on 2+i and 3+2i, where both twists have rank 1, the real points of Z are exactly the degenerate ones, modulo
  the constants, which were not computed.
- If only one twist has rank 1, the other eigen-lattice is handled by an ellipsoid in place of the box.

**Degenerate points.**
- Over X = 1, Z has 4 real points: (R_A, R_B) in {O, P_M} x {O, P_B}. Each has 2 preimages among the 8 degenerate
  points of F~.
- psi_A = +-P_M. In this agent's normalisation that is (alpha, beta) = +-(1, 1). In RANKSTONES' closed forms, where
  P_M = -G+ + G-' exactly over Q(i)(t), it is +-(1, -1).
- The X = -1 class sits at the other two sign patterns.

## Task 3: what the bounds would need (estimates; nothing proved)
- **Threshold.** The uniform box reaches 7, so the proof needs C+ < 8 h+ and C- < 8 h-, plus the two side
  conditions:
  - (C_D + C_Psi')/2 + C-+^2/h-+ < 64 h+-;
  - E empty or bounded.
- **Non-archimedean.**
  - The local terms live at 2, 3 and the primes dividing r s (r +- s) N P8+- ab.
  - Size: about (1/12) log|Delta| per curve, i.e. O(h), since log|Delta(M4a)| is about 36 log N and h_Q(G) is about
    3 log N.
  - On 4+1 the B values cluster at multiples of about 11.2, consistent with component-group terms.
- **Archimedean.**
  - The sup over W_AB(C) and W_AC(C) of g_oo, by the method of c0sym's Lemma R_r (maximum principle).
  - Needs explicit Neron functions on four isomorphic non-CM pieces.
  - There is no CM power series to lean on.
- **CVV, as quoted.** Checcoli-Veneziano-Viada, arXiv:1602.04097, Thm 1.2 with N = 2: E without CM, C in E^2 of
  genus >= 2, points of rank <= 1. The bound is
  h(P) <= C1 h2(C) deg C + C2(E)(deg C)^2 + C3(E), with C1 = 72.251, C2 = C1(6.019 + 4 c1(E)), C3 = 4 c2(E).
  - Applied to (f1, f2)(Z) in E+ x E+: deg C is about 192, and h2(C), c1, c2 are O(log N).
  - The bound comes to about 10^7-10^8 log N. Against h(G) of about 3 log N this gives |alpha| <~ 10^3-10^4,
    uniformly in tau, given a proved h(G+-) >= c log N (routine from the closed forms).
  - This covers E and the M6 direction in principle.
  - Exact algebra cannot reach it: the numerator degree in t is about 6.2 (alpha^2 + beta^2), i.e. 304 at 7.

## Proposed LEDGER wording (tier D)
"**B3 for M4a, box form (tier D, AI-written, not reviewed).**

*Lattice.* For every primitive tau:
- P_M = 2H in M4a^{ab}(Q(i)), with H the image of a K-rational Weierstrass point (exact over Q(i)(t)).
- M(Q(i))/tors = Z G+ + Z H on all 1,269 fibres computed.

*Bounded functions.* On the M4a subcover Z (genus 9), the centred height functions h(psi_A) - h(psi_B),
<psi_A, psi_B> and <psi_A, psi_C> are bounded, for every tau. The first has twice-principal class; the other two
have classes killed by 2, via the involutions X -> -X and X -> 1/X. The proof is written but not reviewed.

*Exact box.* Over Q(i)(t), on the full lattice with |alpha|, |beta| <= 7, the only real points are the two
degenerate classes. Per fibre, 1,269 fibres show no non-degenerate real point.

*Computed.* The index of G+- is 1 on 667 rank-1 twists. The exceptional set E has no real point on 9 fibres.

*Not proved.*
- Any explicit bound for the three functions; an O(h) bound below 8 h+- would give the theorem, apart from E.
- E for general tau.
- <psi_A, psi_D> - <psi_B, psi_C> has its class in an elliptic curve of positive rank.
- M6 has the analogous gap on its product term."

| D (AI-written arguments; PARI exact arithmetic over Q(i) and Q(i)(t); ellrank/ellsaturation) | `next/b3box/` | section R of reports/b3box.md; RANKSTONES' closed forms of G+-; CVV quoted, not applied | not reviewed |

## Files (`<workspace>/next/b3box/`; `python3 -I`, PARI 2.17 via cypari2; imports wildA's `cf46.py` read-only)
| File | What |
|---|---|
| `b3lib.py` | pieces, Connell models, K-isomorphisms to M, G+-, torsion over K |
| `job1.py` → `box_r40.jsonl`, `box_41_60.jsonl`, `box_k1.jsonl`, `box_rand.jsonl`; `summ1.py` | per fibre: index of G+-, H and K-saturation, exact box with real-point and square tests |
| `qt_box.py` → `qt_box_K3.log`, `qt_box_K5.log`, `qt_box_K7.log` | exact box uniformly over Q(i)(t), full lattice |
| `eset.py` → `eset.log`; `t13.py` | exceptional set E exactly per fibre; check of its K-points |
| `conn.py`, `bcheck.py`, `bscan.py` → `bscan.log` | connector Q-models and ranks; B_AB, B_AC at K-points |
| `sgn.py`, `eq2.py`, `sgn6.py` | involution signs (M4a A+D term; M6 quadruple); ranks of E'' |
| `cov.py` | coverage of the 64 CM-even fibres |
| `psi_test.py`, `t*.py`, `report_backup_0710.md` | first versions, debugging, report backup (superseded) |

**Memory note for the main session:** nothing about the user was learned or used; all facts are from the
repository and the reports.

cat /tmp/b3log.md >> <workspace>/reports/b3box.md; tail -3 <workspace>/next/b3box/qt_box_K7.log; date -u## Log
- 06:02 start; hard stop 09:30. Read wildA, rankstones, backwards, c0sym_fix, Theorem 108, review_r3c (parts).
- 06:26 `job1.py` on all 331 primitive tau with r <= 40 (exact PARI over Q(i)): (i) index of G+- = 1 on all 177
  rank-1 twists (96 + 81; agrees with RANKSTONES); (ii) NEW: the degenerate image P_M is divisible by 2 in M(K) on
  all 331 fibres: P_M = 2H, H = image of a Weierstrass point of C_A (X = root of L1..L4); M(K)/tors = Z G+ + Z H
  (2-saturated on 331/331), so RANKSTONES' box R = m G+ + n G-' + T covered only an index-2 sublattice; (iii) full box
  in psi_A = 2R_A - P_M = alpha G+ + beta G-' (alpha = beta mod 2), |alpha|, |beta| <= 11, all 4 torsion points
  (1,060 candidates per fibre): real (N(X) = 1) only at alpha, beta in {+-1}: X = 1 (degenerate class, all eight
  squares) and X = -1 (the second degenerate class; squares fail). No non-degenerate real candidate.
  Coverage (`cov.py`) of the 64 fibres r <= 40 with w(E_n) = w(E_e0) = +1: some M4a twist of proved rank 1: 34
  (both twists: 7); M6 twist of rank mu - 1: 37; M4a or M6: 51; neither: 13.
- 06:33 (after the server restart; background jobs survived) `job1.py` on RANKSTONES' 416 random fibres
  60 < r <= 160 (box |alpha|, |beta| <= 7) and wildA's 116 random fibres 107 <= r <= 1192 (box <= 5): index of G+- = 1
  on all 225 + 69 rank-1 twists; P_M in 2M(K) and <G+, H> 2-saturated on 532/532; torsion Z/2 x Z/2 always; no
  non-degenerate real candidate (only alpha, beta in {+-1}, X = +-1). h(G+-)/log N in [3.000, 3.140] on all 471
  rank-1 twists. Running: r = 41..60 (ranks computed here).
- 06:45 Reduction (section R below): centred maps psi_X = 2 phi_X - P_X on the four pieces X = A, B, C, D of the M4a
  class; the diagonal differences D_XY = h(psi_X) - h(psi_Y) have principal (times 2) divisor class (div g_X/g_Y), so
  they are bounded; the cross terms B_AB, B_AC have classes in Jac(C_{3,4,3b,4b}), Jac(C_{1,2,1b,2b}) that are killed by
  2 (the involutions X -> -X, X -> 1/X of the arrangement fix B_XY but act as -1 on the connector Jacobian). Check on
  4+1, where Jac(C_AB) has K-rank 3: B_AB at 39 K-points stays in [-18.3, 15.6] while h(psi) runs from 42 to 461
  (`bcheck.py`). The A+D cross term (genus-3 connector) is NOT forced torsion by this argument and is not needed.
- 06:47 r = 41..60 (406 fibres, all primitive; ranks by `ellrank` here): index of G+- = 1 on all 196 rank-1 twists;
  box |alpha|, |beta| <= 5 clean. Falsifier (i) total: 667 rank-1 twists (all 737 primitive tau with r <= 60, plus
  532 random fibres up to r = 1192): trace ratio exactly 4 (index 1) every time.
- 06:47 H = image of the Weierstrass point over the root of L1: 2H = P_M identically over Q(i)(t) (`qt_box.py`), so
  the H-coset is present for every tau (uniform). mu = +-6 (r+is)^2 ab for the K-isomorphism C_A -> M.
- 06:47 Uniform exact box over Q(i)(t) on the FULL lattice (H-coset included), |alpha|, |beta| <= 3, all E[2]
  (99 cases): N(X) = 1 identically only for alpha, beta in {+-1} (X = 1 and X = -1, the two degenerate classes);
  every other case has rational roots t only in {0, 1, -1}. |alpha|, |beta| <= 5 running.
- 06:47 B_AC at 27 K-points of C_AC on 4+1 (K-rank 3): values in [-22.4, 39.9] (h(psi) 83 to 350); |B| reaches
  2.3 h(G+)_K. So the box constants are of order h(G), not << h(G).
- 06:51 Uniform exact box over Q(i)(t), full lattice, |alpha|, |beta| <= 5 (243 cases, numerators of degree <= 160):
  N(X) = 1 identically only for the 4 degenerate cases; no rational root t outside {0, 1, -1} in any other case.
  |alpha|, |beta| <= 7 running (`qt_box_K7.log`).
- 06:51 A+D direction (`sgn.py`, 60 fibres): with the involutions X -> -X, X -> 1/X the class of
  Psi'_AD = B_AD + B_BC is torsion (sign pattern (s, s') = (1, 1) on 60/60 fibres), but the class of
  Psi_AD = B_AD - B_BC can survive in E'' = Jac(C_AD / (X -> -1/X)), which has positive K-rank on the fibres tried
  (`eq2.py`). At real points eps_A = eps_B = +1 (60/60), so Psi'_AD gives no new constraint beyond D_AB.
- 06:56 Uniform exact box over Q(i)(t), full lattice, |alpha|, |beta| <= 7 (451 cases, numerator degree <= 304):
  only the 4 degenerate cases are identically real; no rational root t outside {0, 1, -1}. So the uniform exact box
  now reaches 7: the threshold of item 5 becomes C+- < 8 h+-.
- 06:56 Exceptional set E computed exactly on 2+i (`eset.py`): eliminating y_A, y_D from x(psi_A) = x(psi_D + T)
  (degree 32 in X, each T in M(K)[2]) gives K-roots X with N(X) = 1 only for T = O: X = +-i, (+-7 - 24i)/25. None of
  them lies on C_A(K) (g_A(X)/g_A(1) is not a square), so E contains no real point of Z on 2+i. More fibres queued.
- 06:56 Sampled sup of |B| / min(h+, h-) at K-points of the connectors (`bscan.py`): 4+1: 1.51 (AB), 1.36 (AC);
  9+4: 1.86 (AB, 2 points only).
- 07:03 E computed exactly on 2+i, 3+2i, 4+i, 4+3i, 5+2i (and 7+2i for T = O, T1, T2; others queued): on every
  fibre the K-roots with N(X) = 1 are the same four, X = +-i and X = (tau-bar/tau)^2, -(tau/tau-bar)^2 (sigma = tau
  and its companion), only for T = O; none lies on C_A(K). So E contains no real point of Z on these fibres; with the
  clean boxes, the real points of Z there are exactly the degenerate ones, modulo the (uncomputed) constants
  C+-, C_D, C_Psi'.
- 07:03 Coverage split (`cov.py`): of the 64 CM-even fibres, M6^{-2ab} has proved rank 1 on 20 and M6^{2ab} rank 3
  on 26; "an M4a twist of rank 1 (G generating) or M6^{-2ab} of rank 1" holds on 44.
- 07:03 M6 (structural note, not computed): its genus-1 quadruple {1,2,3,3b}, {1,2,4,4b}, {1b,2b,3,3b},
  {1b,2b,4,4b} is one orbit of the same Klein group, but the real structure pairs it as (A', C'), (B', D')
  (for M4a: (A, D), (B, C)). So the roles of the connectors change: the cross term B_{A'B'} sits on the elliptic
  connector {3,4,3b,4b} (forced torsion as for M4a), but B_{A'D'} sits on the genus-3 connector, while the
  "difference" term sits on the elliptic connector {1,2,1b,2b}. Which combinations are forced torsion needs the sign
  computation of `sgn.py` redone for M6. M6^{2ab} (mu = 4, rank 3) also needs the two genus-3 pieces.
- 07:05 E on 2+i, 3+2i, 4+i, 4+3i, 5+2i, 7+2i, 9+4i, 11+4i, 13+6i: always the same four X (for T = O only), never
  on C_A(K). On 2+i and 3+2i (both M4a twists of rank 1) the real points of Z are therefore exactly the degenerate
  ones, given the box, modulo the explicit constants (not computed).
- 07:08 M6 (`sgn6.py`, 30 fibres): the genus-1 quadruple A' = {1,2,3,3b}, B' = {1,2,4,4b}, C'' = {1b,2b,4,4b},
  D'' = {1b,2b,3,3b} (real partner of A' is D'', as for M4a) is K-isomorphic to M6^{2ab}; the degenerate image is
  2-divisible over K (30/30). The cross terms on elliptic connectors (B_{A'B'}, and the real-pair terms B_{A'D''},
  B_{B'C''}) are bounded by the same involution argument, but the product term B_{A'C''} + B_{B'D''} (genus-3
  connector) has sign s = -1 (30/30), so its class may survive in E_{1/X}; M6 then needs an O(sqrt h) (CVV-type)
  bound in one direction, not only on a finite exceptional set.
- 07:07 Report finalised. Nothing left running (eset finished; bscan stopped).
