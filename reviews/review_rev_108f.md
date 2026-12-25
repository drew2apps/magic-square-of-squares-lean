> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report of rev_108f, the separate hostile AI review (23 December 2026, 09:43–10:55 UTC) of Theorem 108-f (surface W) and Theorem P2 (the research reports `b1_108f` and `p2proof`), copied from the research reports folder (`reports/rev_108f.md`; sha256 4e4212572b47cf4d…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/rev_108f/](checks/rev_108f/README.md). Its SHOULD-1..5 are applied word for word: SHOULD-4 and SHOULD-5 in `LEDGER.md` (section "The surface W, continued", row "Theorem 108-f and Theorem P2 (surface W)"), all five in the integrator's notes at the head of `history/surface_w_2026-12-23/degenerate_f/b1_108f.md` and `p2proof.md`, each naming the passage it replaces. Tier D; not read by a person.

# rev_108f: hostile review of Theorem 108-f (surface W) and Theorem P2

Written with Claude (an AI model). Hostile reviewer rev_108f, 23 December 2026 (UTC, 09:43 to 10:55). Tier-D review;
nothing here has been read by a person. Own code is in `<workspace>/next/rev_108f/` (`python3 -I`; cypari2,
sympy, python-flint). Only c0sym's archimedean evaluator `geval` and its bound modules (`smallrho`, `general`,
`largerho`, in `next/c0sym/v2`) were imported, read-only. Nothing in the repository or in any other agent's folder was
changed. Nothing was sent or pushed.

## VERDICT (final, 10:55 UTC)
**Theorem P2: HOLDS (tier D).** No FATAL, no MUST; four SHOULDs (one wrong sign in a displayed formula).
- Results confirmed: sup over Y_f(C_2) of |g_2^(1)| = (2 v_2(rs) + 4) log 2; the pointwise |g| formula of
  Lemma P2-5; g_2^(i) = 0.
- Lemma P2-3 re-proved by an explicit reduction that can be checked by hand. It needs no PARI `elllocalred` and no
  map to W^2 = U^3 - 4U.
- The involution, the linear parts and the masses (-8 trd([c]~ alpha): -16 for c = 1, 0 for c = i) were re-derived.
  NA-3 at p = 3 (Lemma P2-7): the identity sigma rho sigma^-1 = h o rho^-1 was checked by hand, and so was the
  centraliser argument.
- **19 informative points**, all on my own family of points, with my own Jacobian map and my own per-place sign
  prediction:
  - v = 4 to 7;
  - X over Q(i), over Q(zeta8), and over a field in which 2 splits;
  - 6 points have Psi_i != 0.
- On all 19, the c = 1 coefficient of log 2 is exactly the predicted signed value: 2 to 12, -7/2 at an X with
  v_2(X - beta2) = 5/4, and 0 = (5 - 5)/2 at a split place.
- The c = i coefficient of log 2 is 0 on all 19.
- The sign is **g_2^(1) = +2 G0 o pi**, not -2 G0 o pi as Lemma P2-5 displays (SHOULD-1).

**Theorem 108-f: HOLDS (tier D)**, under its per-fibre generator hypothesis, which is not known for infinitely many τ.
No FATAL, no MUST. The checks:
- Lemma F4: exact (sympy).
- Transport (F2, F3, P2-0): confirmed at 19 non-real points with a Jacobian map independent of B1's. The argument of
  P2-0 also survives if delta depends on τ, so "no additive constant" is robust.
- K = 8 box: re-done with my own map and group law on 11 random and edge (alpha, T); Lemma F1's table was reproduced.
- Proposition F6: re-certified on my own 1,638 balls, with minimum margin 340.1 (SHOULD-4).
- Generator hypothesis on 10 fibres: saturation to p <= 60, the (1+i)-test and the torsion all pass.
- b1_108f's "torsion by `elltors`" was never run by its code. I ran it on all 151 fibres (SHOULD-5).
- BST/Chan (2.9) is in the source and in PARI's normalisation.
- No circularity with Theorem 108-sym.

## 1. Findings

**FATAL:** none. **MUST:** none.

**SHOULD-1 (sign in Lemma P2-5; cosmetic for the sup, wrong as displayed).**
- What is wrong: p2proof writes "g_2^(1) = -2 G0 o pi ... (labelling y+ -> S(c))" and, in the proof (iii), "label
  k+ = pi(y+)". Here y+ is *defined* in P2-4 (linear part +1, mass -16). That pi(y+) = zeta_{+S(c), 2^-v} is
  asserted, not proved.
- What the data show: with s = 2eta/(ab(X - beta2)) and S(c) = 1 mod 8, the value of the c = 1 log 2 coefficient is
  **+2 G0** on all 19 points. Of these, 16 are on the sheet s = -1 mod 2 and 4 are on s = +1; the split point has one
  place of each.
- Replace in Lemma P2-5:
  > g_2^(1) = 2 eps G0 o pi, with one sign eps in {+1, -1} independent of the point: eps = -1 if
  > pi(y+) = zeta_{S(c), 2^-v} and eps = +1 if pi(y+) = zeta_{-S(c), 2^-v}. The proof does not decide which; the
  > global identity decides it: eps = +1 (rev_108f, 19 points, sign of s computed at each 2-adic place).
- In (iii), replace "label k+ = pi(y+)" and "m/8 = -2" by:
  > pi(y+) = k_eps in {k+, k-}, so Delta(G0 o pi) = -eps 8 (delta_{y+} - delta_{y-}) and g = 2 eps G0 o pi.
- The sup, the attaining set and the |g| formula are unchanged.

**SHOULD-2 (S5, S6 are classical; cite or prove them exactly).**
- *S5.* Replace the Engler–Prestel pointer by a proof of the case used:
  > Let K be complete, and let L1, L2 be extensions of degree n with the value group of K and with K-isomorphic
  > separable residue extensions of degree n. Write the residue field of L1 as k(theta~), with theta~ a simple root of
  > an irreducible g~ of degree n, and lift g~ to a monic g over O_K. By Hensel's lemma g has a root theta_j in each
  > L_j over theta~. Then [K(theta_j) : K] = n = [L_j : K], so L_j = K(theta_j) = K[x]/(g).

  Note on "unramified": over a non-discrete value group, e = 1 together with a separable residue extension does not
  exclude defect. The proof must use f = [L : K], which P2-3(c) gives through the stability S3(d).
- *S6* is two facts:
  - (i) for x of type II to IV, the points of Y^an over x are the extensions of |.|_x from C(X) to C(Y), with H(y)
    the completion (Berkovich's description of non-rigid points; section pointer, not checked);
  - (ii) Neukirch, *Algebraic Number Theory*, Ch. II, (8.3): L (x)_K K_v = prod_{w|v} L_w for L/K finite separable,
    and Ch. II, (9.1): in a Galois extension these w are conjugate (the "fibre = one orbit" used in P2-3(b)).
- With these, P2-4(b)'s H(zeta_D) (x)_{H(xi)} H(zeta'') = H(zeta_D) x H(zeta_D) is immediate, since H(zeta_D)/H(xi)
  has degree 2 and is separable.

**SHOULD-3 (replace P2-3(a)'s PARI step by the hand reduction).** Add to Lemma P2-3:
> *Direct proof of (a).* On D': y^2 = 1 + x'^4, put
> - x' = x0 + (1+i)z with x0^4 = 3 + 2i;
> - A0^2 = 4 + 2i = 1 + x0^4;
> - A(z) = A0 + 2(1+i)(x0^3/A0) z + 2i u z^2, with u = x0^2 (7 - i)/(5 A0);
> - y = A(z) + 2 A0 w.
>
> Then the coefficients of 1, z, z^2 in f(x0 + (1+i)z) - A^2 vanish identically. The equation becomes
> w^2 + (A/A0) w = b3 z^3 + b4 z^4, with b3 = 2i(1+i) x0 (-7 + i)/(50 A0^2) and b4 = (u^2 - 1)/(4 + 2i). Here
> u^2 = (199 - 32i)/125. So v_2(b3) = 1 + 1/2 + 1/2 - 1 - 1 = 0 and v_2(b4) = 1 - 1 = 0, and A/A0 = 1 mod m.
> The reduction w^2 + w = b3~ z^3 + (square) has genus 1. So zeta_{x0, 2^-1/2} is the genus-1 point of D', and
> xi_X = zeta_{3+2i, 1/4}, which contains X' = lambda^2 X (|lambda^2 - 1| = 2^-v).

This removes PARI from P2. The values were checked in a degree-16 field (`as_reduce.py`: one prime over 2, e = 8,
f = 2; B_0 = B_1 = B_2 = 0 exactly, v_2(B_3) = v_2(B_4) = 0).

**SHOULD-4 (F6's margin is subdivision-dependent).**
- On my own 1,638 balls the G-region minimum is 340.13 (rho in [0.1414, 0.1437]), against B1's "341.5".
- Replace "margin >= 341" (b1_108f F6, the LEDGER wording of both reports and p2proof section 4) by "margin > 340".
  On rev_108f's subdivision (SR 516, G 389, LR 733 balls) the minimum is 340.1.
- Not load-bearing: P2 needs only (2w + 4) log 2 - (L + log 2) <= log 2 of it.

**SHOULD-5 (an unrun check is claimed).**
- What is wrong: b1_108f verdict 2 says "torsion over Q(i) = E[2] by `elltors`". No script in `next/b1/` calls
  `elltors` (`grep`).
- I ran it: `rev_108f/tors151.py` gives Z/2 x Z/2 on all 151 rank-1 fibres with r <= 40.
- Replace the claim by "(`elltors` over Q(i), run by rev_108f `tors151.py`: [2,2] on all 151)".
- Also add to the LEDGER row that the (1+i)-test and the torsion test are what make E(Q(i)) = Z[i]G_f + E[2] follow
  from E(Q) = Z G_Q + E[2]. The argument for an odd prime π dividing the index uses torsion = E[2] (no odd torsion
  over Q(i)); for π = 1 + i it uses the (1+i)-test.

**Remarks (no change needed).**
- **P2-3(b):** |iota-image|: |1/c - c| = 2^-5/2 <= 1/4. R(2^-1/2) = max(2^-5/2, 2^-2, 2^-7/2, 2^-2) = 1/4. Both
  correct.
- **P2-4:** A^2 = id, and A has the 4 fixed points x^2 = kappa. Hence A = [-1] + beta_A and h~A~ is a translation.
  The masses are: c = 1: N(2) + N(-2) = 8, Delta g = -16 delta_{y+}; c = i: N(1 + [i]~) - N(1 - [i]~) = 0.
  Degree check: d^+ + d^- = 4 = deg Q_tau = Y.(graph of A + cB) = 2 + 2. Correct.
- **P2-5:** |beta2 - beta1| = 2^-(v+1), |c - beta2| = 1/2, the radius of eps(zeta_{c,1/4}) is 2^-(v+1), and k+- has
  radius 2^-v (the n >= 2 terms are smaller since v > 2). The formula only needs c mod the disc D(3+2i, 1/4), because
  |g| saturates at v_2(X - c) >= 2. Correct.
- **P2-7 (p = 3):** sigma rho sigma^-1 (t, y) = (-it, -y) = h o rho^-1, checked by hand. rho^2 has a fixed point and
  order 2, so eps^2 = -1 (in characteristic 3 the unique involution of Aut(E~, O) is -1). alpha commutes with eps
  and alpha^2 = -1, so alpha = +-eps. Correct. In my points, the log 3 coefficients for c = 1 are -4..2 and stay
  inside +-2 v_3(s1 s2); for c = i they are 0.
- **F2/F3/P2-0:** P2-0's Laplacian argument needs only Q'_tau o Phi = psi_* Q_tau + delta_tau with constants
  delta_tau (translations fix zeta). F3's sum chi K_tau = 0 is exact. With my independent map (base point at infinity
  of w^2 = 2a^2 x^4 + 2b^2, R = phi(P) - phi(O_f), which is Galois-invariant because phi^sigma = phi + (0,0)), all 19
  remainders are exact log-combinations, residual 1e-11 to 1e-15.
- **F5 and BST:** Chan (arXiv:2004.03331) (2.1) and (2.9) were read in the source. His normalisation
  hhat = lim h(nP)/n^2 has no factor 1/2, which is PARI's (checked numerically). D must be squarefree and positive;
  D = core|ab| is. x(G_Q) = c_h/m^2 >= D and h = log c_h (c_h > |ab| = m^2 D). Correct.
- **F6's derivation re-done:** X + B2 < (2 sqrt2 T - 2)L - 4 sqrt2 T log 2. The c_f(rho) bound holds because
  |b| >= 1, a(1 - rho) = 2 min(s1, s2) >= 6 and c_h >= 25. The threshold increases in L. Using max(X_1, X_i) makes
  F6 insensitive to the c-swap and to Lemma S. Correct.
- **Box:** N(beta) < 72.5 forces Re alpha, Im alpha in [-7, 8], so the box [-8, 8]^2 x E[2] (1,156 cases) is enough.
  Strictness matters at Re alpha = 9 and at Re alpha = -8, where N(beta) = 72.5.
- **16-candidate box:** used by neither theorem's proof. The per-fibre count with B2 = (2w + 4) log 2 is 150 of 151
  (only 2+i fails), as p2proof says.

## 2. Scope (item 3)
- **Exact hypotheses of 108-f:**
  - τ = r + is with r > s > 0, gcd(r, s) = 1 and r - s odd;
  - E_e0(Q(i)) = Z[i]G_f + E[2], which per fibre is equivalent to: ellrank [1,1] for E_D, D = core|ab|; G_Q saturated
    at all primes (BST index bound plus `ellsaturation`); no element of G_f + E[2] (1+i)-divisible; torsion over
    Q(i) = E[2].
- **What rests on PARI:**
  - `ellrank`: full rational 2-torsion, so the descent uses no class groups;
  - `ellsaturation`, `ellisdivisible` over Q(i), `elltors` over Q(i);
  - the exact Q(t) algebra of the box;
  - P2-3's `elllocalred` model, which SHOULD-3 makes unnecessary.
  - Heights (`ellheight`) enter only measurements, never proofs.
- **What rests on quoted theorems:**
  - S1–S4, as for NA-1..3 (reviewed in rev010_A);
  - S5 and S6 (classical, SHOULD-2);
  - Chan (2.1) and (2.9) (BST);
  - c0sym's archimedean lemmas (R_r, SR, G, LR, tails, Lemma S, Lemma N for every rho). These were reviewed in
    rev_c0sym, fixed in c0sym_fix (v2 is what cert_f imports), and re-run here on another subdivision.
- **Circularity:** none.
  - 108-f uses from 108-sym only its local functions and bounds (X_c(rho) for all rho in (0, 1), NA-1..3), never its
    conclusion; 108-sym does not use 108-f.
  - P2 uses only the f-side set-up and the point identity F2.
  - The measurements test F2 independently.
- **For the end goal:** nothing new is excluded. Both theorems are per-fibre conditional. 124 of 331 fibres with
  r <= 40 are closed by neither CM curve. The other classes and the corner law are untouched.

## 3. LEDGER wording I would accept (tier D)
"**Theorem 108-f (surface W).**
- Statement: let τ be primitive with E_e0(Q(i)) = Z[i]G_f + E[2] (G_f the image of (i, N) on D_f:
  2v^2 = b^2 + a^2 x^4; this implies rank E_e0(Q) = 1). Then every σ with Z3 conj(Z4) a square in Q(i) has
  conj(σ)/σ in {±1, ±i}, so the f = 1 points of F_τ are the 8 degenerate points.
- Inputs:
  - the K = 8 box over Q(t) (PARI exact algebra, 1,156 cases);
  - transport to Theorem 108-sym's functions for (s1, s2) -> (b, a) at ρ_f = |b|/a, with c = 1, i exchanged
    (Lemmas F2–F4, P2-0);
  - c0sym's archimedean bounds (v2);
  - NA-1..3 at odd p, with p = 3 by Lemma P2-7;
  - **Theorem P2:** sup over Y_f(C_2) of |g_2^(1)| = (2 v_2(rs) + 4) log 2 and g_2^(i) = 0. The genus-1 point of
    y^2 = 1 + x^4 over C_2 is zeta_{x0, 2^-1/2} with x0^4 = 3 + 2i, by an explicit reduction; there are two points
    over it with masses -16 and +16 (c = 1) and 0 (c = i); g_2^(1) = 2 G0 o π on the conic η = x^2 v1 v2;
  - hhat(G_f) >= (1/2) log c_h - log 2 (Chan (2.1));
  - the ball-arithmetic threshold, margin > 340.
- Per fibre: the hypothesis holds on 151 rank-1 E_e0 fibres with r <= 40. Together with Theorem 108-sym's 108 this
  closes 207 of 331.
- Measured: the global identity at 40 + 19 informative points (p2proof, rev_108f). Every log 2 coefficient matches
  P2-5, including its sign and the values 2v - 2, -7/2 and a split place; c = i gives 0.

| D (AI-written proofs resting on quoted theorems: S1–S4 as for NA-1..3, S5 (Hensel), S6 (extensions of valuations;
Neukirch II.8.3, II.9.1), Chan (2.1), (2.9); PARI exact algebra, 2-descent ranks, saturation, `ellisdivisible`,
`elltors`; ball arithmetic in AI-written code) | `next/b1/`, `next/p2proof/`, `next/rev_108f/` | AI-reviewed
(rev_108f, holds; SHOULD-1..5 to apply) |"

## 4. Own informative points (`pts.log`, `summ.py`)
Columns: fibre (v); m (lines through (1, 4c_h) on the conic); field degree; per place |g| and the sign of s mod 2;
prediction +2G0, weighted by place; measured log 2 coefficient for c = 1; the same for c = i; Psi_i.

| fibre (v) | m | n | places |g|, sgn s | pred (+2G0) | c = 1 | c = i | Psi_i |
|---|---|---|---|---|---|---|---|
| 2+i (4) | 2i | 16 | 6, - | -6 | -6 | 0 | -6.417 |
| 2+i (4) | -2+4i | 16 | 3, - | -3 | -3 | 0 | 1.649 |
| 2+i (4) | -2/3 | 16 | 2, - | -2 | -2 | 0 | 0 |
| 2+i (4) | -2 | 16 | 4, - | -4 | -4 | 0 | 0 |
| 4+i (5) | 2 | 16 | 2, + | 2 | 2 | 0 | 0 |
| 4+i (5) | -2/3 | 16 | 4, - | -4 | -4 | 0 | 0 |
| 4+i (5) | -2+4i | 16 | 5, - | -5 | -5 | 0 | -2.830 |
| 4+i (5) | -2 | 16 | 6, - | -6 | -6 | 0 | 0 |
| 4+i (5) | 2i | 16 | 8, - | -8 | -8 | 0 | 0.002 |
| 8+i (6) | 2i | 16 | 10, - | -10 | -10 | 0 | 8.349 |
| 8+i (6) | 2 | 16 | 4, + | 4 | 4 | 0 | 0 |
| 8+i (6) | -2/3 | 16 | 6, - | -6 | -6 | 0 | 0 |
| 8+i (6) | -2+4i | 16 | 7, - | -7 | -7 | 0 | -3.219 |
| 16+i (7) | 2i | 16 | 12, - | -12 | -12 | 0 | 0 |
| 16+i (7) | 2 | 16 | 6, + | 6 | 6 | 0 | 0 |
| 2+i (4) | -3 + i sqrt7 (2 = PP') | 32 | 5, + ; 5, - | 0 | 0 | 0 | 0 |
| 2+i (4) | -18 + 2(1+i) sqrt2 (Q(zeta8)) | 32 | 7/2, - | -7/2 | -7/2 | (not printed) | - |
| 2+i (4) | p2proof's X = 193/49 + 158/7 i, both sheets | 16 | 3, +- | -+3 | -+3 (with my code) | 0 | +-0.082 |

- The Q(zeta8) row comes from a profiled run whose output was printed to stdout only (`pts_profiled.log`).
- The remaining attempts gave no value:
  - 4 timed out at 600 s (slow `ellheight` over degree 32: two split points on 2+i, and Q(zeta8) at m = -30 and
    m = -22);
  - 1 split point on 4+i was killed;
  - 1 failed a 1e-9 check on an embedding (Q(zeta8), m = -46);
  - 2 failed because x^4 - X is reducible (m = 0 on 2+i and 4+i).
- The odd-prime coefficients stay inside NA-3's bounds throughout: c = 1 at p | s1 s2, c = i at p | c_h. Examples:
  -4 log 5 at 2+i (extreme) and -1 log 17 at 4+i.

## 5. Files (`<workspace>/next/rev_108f/`)
| file | what |
|---|---|
| `as_reduce.py`, `.log` | explicit reduction at zeta_{x0, 2^-1/2}, x0^4 = 3+2i (Lemma P2-3) |
| `mypts.py`, `scan2.py`, `scan3.py`, `scan4.py`, `runpts2.sh`, `runpts4.sh`, `pts.log`, `pts.err`, `summ.py`, `cmp_ref.py`, `cmp_ref2.py`, `pts_profiled.log` | own informative points, sign prediction, comparison with p2proof |
| `mybox.py`, `mybox.log` | own K = 8 box cases over Q(zeta8)(t); Lemma F1 table |
| `myF6.py`, `myF6.log` | F6 on own subdivision; tails |
| `mygen.py`, `mygen.log`, `picks.txt`, `tors151.py`, `tors151.log` | generator hypothesis on 10 fibres; elltors on 151 |
| `F4check.py` | Lemma F4 (sympy) |

## Log
- 09:43 start; read b1_108f.md, p2proof.md and NONARCH_PROOFS.md.
- 09:55 Lemma P2-3 re-proved by an explicit reduction (`as_reduce.py`).
- 10:00 own box (`mybox.py`): 11 cases, roots only t in {0, +-1}; Lemma F1 table reproduced.
- 10:03 own points started. 2+i, X = -49 + 2i: -6 log 2 - 2 log 3 (c = 1) and -4 log 5 (c = i), with sign +2G0.
- 10:05 BST/Chan (2.9) read and normalisation checked. 10:08 own F6 (min 340.1). 10:09 generator test on 10 fibres;
  elltors on 151.
- 10:10 F4 (sympy).
- 10:07 to 10:45 points: 15 over Q(i), 1 split, 1 over Q(zeta8); all agree with +2G0. The d = 7 points with large
  heights were killed after 600 s.
- 10:55 final report.
