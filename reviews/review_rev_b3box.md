> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report of rev_b3box, the separate hostile AI review (23 December 2026, 09:43–10:18 UTC) of the box form of a "Theorem 108-M4a" for the non-CM curve M4a (the research report `b3box`), copied from the research reports folder (`reports/rev_b3box.md`; sha256 b8a218e3a04bbcfd…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/rev_b3box/](checks/rev_b3box/README.md). Its MUST M1–M6 and SHOULD S1–S8 are applied word for word: the row "The M4a box (surface W)" of `LEDGER.md` (section "The surface W, continued") is the review's own accepted wording, with M1–M5, S1, S2 and S8, and its findings 2, 4 and 5 (the 2-primary torsion, the 2-saturation and the exceptional set E for every τ) are the reviewer's own results, tier D, labelled as such; all in the integrator's note at the head of `history/surface_w_2026-12-23/m4a_box/b3box.md`. Tier D; not read by a person.

# rev_b3box: hostile review of reports/b3box.md ("Theorem 108-M4a", box form)

Written with Claude (an AI model). Hostile reviewer REV_B3BOX, 23 December 2026 (UTC). Tier D: an AI-written review
with the reviewer's own PARI code in `<workspace>/next/rev_b3box/`. Nothing else was changed; nothing sent
or pushed. Nothing here has been read by a person.

## VERDICT (final, 10:18 UTC)
**No FATAL error in the mathematics. One proposed LEDGER sentence is false as written, and the coverage claim
overstates. The reduction is sound in structure. Its only real gap is the one b3box names: no constants. The
exceptional set E, open in b3box, is closed here for every tau (one 2-adic caveat).**

| # | Claim | Verdict |
|---|---|---|
| 1 | P_M = 2H; M(K)/tors = Z G+ + Z H; torsion Z/2 x Z/2 | P_M = 2H TRUE but tautological. "M(K)/tors = Z G+ + Z H on 1,269 fibres" FALSE as written: only 92 of the 1,269 have both twists of proved rank 1. Now proved uniformly here (given G+- generate): M(K) = Z G+ + Z H + E[2] for every tau. Torsion: 2-part proved for every tau; odd part needs v2(rs) >= 2 or the computed 2-adic type |
| 2 | index of G+- is 1 on 667 rank-1 twists | OVERSTATED: what is proved is "no prime <= 100 divides the index" (ellsaturation(E, [G], 100)); rechecked to 1000 on 11 |
| 3 | uniform exact box, abs(alpha), abs(beta) <= 7 | REPRODUCED with independent code and model: 32 of 113 coefficient pairs (all corners), 128 cases, degree up to 304 |
| 4 | bounded functions, real-point formulas, E, the gap | SOUND in structure; every involution identity checked exactly. The bounds are per fibre: C(tau) exists but is never computed. Psi'_AD is not needed. E is now closed for every tau. The "gap" cannot be removed by any M-pairing, but after E it is no longer needed |
| 5 | coverage 51/13 of 64 | COUNTS REPRODUCED (10 fibres re-ranked, 10/10 agree). "Close" is WRONG: only 7 lie in the scope of the written argument, and none is closed |

### Findings that go beyond b3box (tier D, own code)
1. **P_M = 2H is immediate.** For any K-rational Weierstrass point W of C_A, 2W ~ pi^*(1) = (1,1) + (1,-1). With my
   origin at W1 (the root of L1): mu = -6(t+i)^2 ab, which is b3box's up to sign; E[2] lies in M(K(t)); P_M = G+ - G-'
   (`rb.py`, `t1.py`).
2. **The 2-primary torsion of M(K) is E[2] for every tau** (t not in {0, +-1}) (`tors4*.py`).
   - T1 or T2 in 2M(K) would need +-2t(t^2-1)(t^4-6t^2+1) in Q^2. That maps to y^2 = x^3 - 16x, rank 0.
   - T0 in 2M(K) would need Q16(t) = P8a(t)P8a(-t) in Q^2. That maps to Y^2 = S4(v), with v = t^2 + 1/t^2 and
     S4 = v^4 - 8v^3 + 248v^2 - 928v + 1168: Jacobian of conductor 24, rank 0, 8 points, so v is in {+-2, 6, oo}.
3. **Odd torsion.**
   - Both twists have additive reduction at 2 for every tau: v2(c4, c6, Delta) = (6, 9, 16 + 2 v2(rs)), as in
     RANKSTONES S1.
   - Odd torsion of E(Q_2) therefore injects into Phi_2, of order <= 4. So there is no 5-torsion for any tau.
   - There is no 3-torsion unless the type at 2 is IV or IV*. That is excluded when v2(rs) >= 2 (potentially
     multiplicative, so type I_n*).
   - Computed: type I_n*, c_2 in {2, 4} on 2,628 curves (r <= 80). Q-torsion is Z/2 on 5,860 curves (r <= 120).
4. **2-saturation for every tau** (`sat2.py`, `sat3.py`). G+ + T in 2M(K) would need, depending on T:
   - T = O: +-2(t^4 - 6t^2 + 1) in Q^2. This has no 2-adic point.
   - T = T0: +-Q16 in Q^2. Q16 > 0 on R, and the + sign is case 2.
   - T = T1, T2: +-(t^3 - t) in Q^2. Rank 0.

   H + T and G+ + H + T cannot be 2-divisible, because the index of Z G+ + Z G-' in M(K)/tors divides 4. So once G+-
   generate the two Q-groups, M(K) = Z G+ + Z H + E[2] for every tau.
5. **E closed uniformly** (`efast.py`, `ecurve2.py`, `eknown.py`, `ell1.py`).
   - Parametrise the real locus by X = (1 + i th)/(1 - i th), th in Q u {oo}.
   - p in C_A(K) has psi_A in an eigenspace of conjugation mod torsion iff psi_A -+ conj(psi_A) = T. T1 and T2 are
     impossible by conjugation. T0 needs 4-torsion, which finding 2 excludes; odd T is excluded by finding 3.
   - T = O means Im x(psi_A) = 0. Over Q[t, th] this factors as
     (th-1)(th+1)(2t th + t^2-1)((t^2-1)th + 2t) R4, with R4 = (t^2+1)^8(th^4+1) + c(t) th^2 and
     2(t^2+1)^8 - c = -1024 t^4(t^2-1)^4.
   - So (th + 1/th)^2 < 0: R4 has no real point.
   - The four sections X = +-i, (tb/t)^2, -(t/tb)^2 lie on C_A(K) only if:
     - for +-i: +-t(t^2-1)(t^4-6t^2+1) in Q^2. With z = t - 1/t this maps to y^2 = z^3 - 4z, rank 0.
     - for the other two: +-(t^4-6t^2+1) in Q^2. Conductor 32, rank 0, 4 points each.

     In both cases t is in {0, +-1, oo}.
   - Hence E has no non-degenerate real point, for every primitive tau. The 3-torsion caveat of finding 3 applies when
     v2(rs) = 1.
   - Checked per fibre on all 7,158 primitive tau with r <= 188: exactly these four X, for T = O only, none on C_A(K) or
     C_B(K). This reproduces b3box's 9 fibres.
6. **Psi'_AD is not needed.** When exactly one of alpha1 alpha2, beta1 beta2 vanishes, D_AB alone bounds the remaining
   coordinate. So the fibrewise sign computation (s, s') = (1, 1) carries no weight.
7. **No combination of the M-pairings removes E.**
   - Among the 16 pairings <psi_X, psi_Y>, at real points the bounded ones reduce to D_AB, alpha1 alpha2 h+, beta1 beta2 h- and Psi'_AD.
   - On E = {alpha1 = beta2 = 0} these are all multiples of the one indefinite form beta1^2 h- - alpha2^2 h+.
   - Maps Z -> M through a connector factor isogenous to M (not checked) would be extra. All of this is now moot,
     since E is closed directly.

## FATAL / MUST / SHOULD (exact replacement text)
**FATAL: none** for the mathematics. The LEDGER sentence in M1 is false as written and must not enter the ledger.

- **M1** (claim 1, verdict item 2 and the LEDGER "Lattice" item).
  - Replace "M(K)/tors = Z G+ + Z H, 2-saturated on 1,269/1,269 fibres" with: "On all 1,269 fibres computed,
    <G+, H> + E[2] is 2-saturated in M(K) and M(K)_tors = E[2]. It is all of M(K) on the 92 fibres where both twists
    have proved rank 1 (G+- p-saturated for p <= 100)."
  - Replace "M(Q(i))/tors = Z G+ + Z H on all 1,269 fibres computed" likewise.
- **M2** (claim 2). Replace "index exactly 1" / "index of G+- is 1" with: "the index of G+- in M4a^{+-ab}(Q)/tors has
  no prime factor <= 100 (PARI ellsaturation; <= 1000 rechecked on 11 twists). Index 1 is not proved. It needs a
  lower bound for the canonical height (Cremona-Siksek) and saturation up to the resulting index bound."
- **M3** (per-fibre box, verdict item 3). Add: "within the sublattice <G+, H> + E[2], which is all of M(K) only on the
  92 fibres with both ranks 1".
- **M4** (claim 4, "bounded for every tau"). Replace with: "for each tau, bounded on Z(Qbar) by a constant C(tau). The
  argument gives no value of C(tau), uniform or per fibre."
- **M5** (coverage, verdict item 6). Replace "M4a or any M6 twist at rank mu - 1: 51" and "Neither: 13 ... no route"
  with: "51 meet a rank hypothesis (some M4a or M6 twist of proved rank mu - 1); none is closed. In the scope of the
  written reduction (both M4a twists rank 1): 7. One M4a twist only (needs an unwritten ellipsoid variant): 27. M6 only
  (needs an O(sqrt h) input): 17. No proved rank hypothesis: 13. Several of these have undecided ellrank bounds, and
  the bounds vary between ellrank runs."
- **M6** (E). Replace "E computed exactly on 9 fibres" and "Not proved: E for general tau" with finding 5 above,
  including its 3-torsion caveat.

- **S1.** Drop Psi'_AD from the side condition. Use "C_D + C-+^2/h-+ < 64 h+-" with D_AB only.
- **S2.** "E'' has positive rank" does not show that the class of B_AD - B_BC is non-torsion. Write: "its class lies in
  E''(K) (x) Q; whether it is torsion was not computed."
- **S3.** eps_A = eps_B = +1 and (s, s') were found on 60 fibres. Compute them once over Q(i)(t); the isomorphisms are
  K(t)-rational.
- **S4.** "h(G+-) >= c log N, routine from the closed forms" is not routine. The naive-canonical difference is
  O(log abs(Delta)), about 3 log N, the same order as h. It needs the local heights of G+- at the bad primes.
- **S5.** Record ellrank effort and seed. Example: 34+11 has M4a+- of proved rank 2 here, against wildA's (0, 2).
- **S6.** Numerator degree is about 6.2 (alpha^2 + beta^2), about 1,500 at a box of 11. A box of 11-15 is likely
  feasible and would relax the threshold to C < 12h-16h.
- **S7.** For v2(rs) = 1, run Tate's algorithm at 2 by 2-adic classes, to exclude type IV/IV* and so 3-torsion for
  every tau.
- **S8.** Call "P_M = 2H exact over Q(i)(t)" what it is: "immediate, since 2W ~ pi^*(1)".

## LEDGER wording I would accept (tier D)
"**B3 for M4a, box form (tier D, AI-written, not reviewed by a person).**

*Lattice (every primitive tau).*
- P_M = 2H, where H = [W - (1,1)] for a K-rational Weierstrass point W of C_A (immediate), and P_M = +-(G-' - G+).
- M(K)[2^oo] = E[2].
- G+ + T is not in 2M(K) for any T in E[2].
- Odd torsion: no 5-torsion; no 3-torsion if v2(rs) >= 2.
- Hence: if G+- generate M4a^{+-ab}(Q)/tors and (when v2(rs) = 1) M has no 3-torsion, then M(K) = Z G+ + Z H + E[2].

*Computed.*
- The index of G+- has no prime factor <= 100 on 667 twists of proved rank 1.
- Q-torsion is Z/2 for r <= 120.

*Bounded functions.* On the M4a subcover Z (genus 9), for each tau:
- D_AB has twice-principal class;
- B_AB and B_AC have 2-torsion classes (via X -> -X and X -> 1/X).

So all three are bounded on Z(Qbar) by constants C(tau), which are not computed.

*Exact box (every tau).* Over Q(i)(t), with psi_A = alpha G+ + beta G-' and abs(alpha), abs(beta) <= 7, N(X) = 1 holds
for some t not in {0, +-1} only on the two degenerate classes.

*Exceptional set (every tau, same torsion caveat).* No non-degenerate real point of C_A(K) has psi_A in an eigenspace
of conjugation modulo torsion.

*Conditional reduction.* Put C+- = sup abs(B_AB +- B_AC)/2 and C_D = sup abs(D_AB). On a fibre where both twists have
rank 1 with generators G+-, the real points of Z are only the degenerate ones if:
- C+- < 8 h+-, and
- C_D + C-+^2/h-+ < 64 h+-.

*Not proved.*
- Any value of C+- or C_D.
- h(G+-) >= c log N.
- Full saturation of G+-.
- The rank hypotheses: both twists rank 1 hold on 92 of 1,269 computed fibres, and on 7 of the 64 CM-even fibres
  with r <= 40.
- The one-twist and M6 variants."

## What would make "Theorem 108-M4a" a theorem
1. **Explicit constants, uniform in tau (the whole difficulty).**
   - Each of B_AB, B_AC, D_AB is a sum of local terms gamma_v over a finite set of places S(tau): infinity, 2, 3, and
     the primes dividing r s (r^2 - s^2) ab N P8+-.
   - B_AB is anti-invariant under the deck involution of the genus-1 connector C_AB, so its sup can be taken there
     (C_AC for B_AC). This is a genus-1 problem, not a genus-9 one.
   - Needed: explicit bounds sup abs(gamma_v) <= kappa_v ord_v(Delta) log q_v at the bad primes (component-group
     pairings), and a maximum-principle bound at infinity (as in c0sym's Lemma R_r). Then compare with
     h+- >= c log N.
   - Order of magnitude: kappa about 1/4 per pairing gives about 18 log N over K, against 8 h+ of about 48 log N. The
     margin is plausible, but nothing is computed. b3box's samples (sup abs(B) about 1.4-2.3 h) fit it.
2. **A proved lower bound h(G+-) >= c log N.** It comes from local heights of the closed-form points at the bad primes
   (S4).
3. **Tate's algorithm at 2 for v2(rs) = 1** (S7). This closes torsion, and with it E and the lattice, for every tau.
4. **The signs eps_A, eps_B over Q(i)(t)** (S3).
5. **The theorem stays conditional on (U).** Both M4a twists rank 1 with G+- generating holds on about 5% of fibres.
   The one-twist ellipsoid case (27 of the 64) and M6 (17 of the 64, with an O(sqrt h) direction) are not written.

## Files (`<workspace>/next/rev_b3box/`, `python3 -I`, cypari2)
| File | What |
|---|---|
| `rb.py`, `t1.py` | own model of C_A, origin at W1, own sqrt of the twist class, H, P_M, E[2], G+- over Q(i)(t) |
| `rbox.py` -> `rbox_7.log` | own uniform box, 32 pairs, 128 cases |
| `efast.py` -> `efast_1.log` | E per fibre, 7,158 fibres |
| `ecurve2.py`, `esym.py`, `esym2.py`, `eknown.py`, `ell1.py` | E uniformly: factorisation, R4 has no real point, the four sections |
| `tors4.py`, `tors4b.py`, `tors4c.py`, `torsQ.py`, `loc23.py` | torsion: 2-part for every tau, Q-torsion r <= 120, local types at 2 and 3 |
| `sat2.py`, `sat3.py`, `satchk.py` | 2-saturation for every tau; ellsaturation to 1000 |
| `invchk.py` | exact involution identities behind B_AB, B_AC |
| `covchk.py` -> `covchk.log` | ellrank recheck on 10 of the 64 fibres |
| `ecurve.py`, `t1b.py`, `t1c.py`, `t1d.py`, `s0.py` | first slow attempt, debugging, data summary (superseded) |

Memory note for the main session: nothing about the user was learned or used.

## Log
- 09:43 start (hard stop 14:30). Read b3box.md, b3lib.py, qt_box.py, job1.py, cov.py; rankstones summary.
- 09:58 Own model (`rb.py`: origin at the Weierstrass point W1, own sqrt of the twist class): Jac(C_A) = M over
  Q(i)(t) with mu = -6 (t+i)^2 ab (b3box's mu up to sign); E[2] in M(K(t)); 2H = P_M; P_M = G+ - G-' exactly (my sign).
  P_M = 2H is a tautology: [p - W1] for the hyperelliptic involution gives phi'(1,-1) = -phi'(1,1).
- 10:00 Own uniform box (`rbox.py`, 32 (alpha, beta) pairs incl. (+-7, +-7), (1, 7), (7, 1), (0, 6), (6, 0); 128 cases,
  numerator degree up to 304): no rational root t outside {0, 1, -1}; identically real only at the degenerate classes.
  Claim 3 reproduced on this subset with independent code.
- 10:01 E per fibre (`efast.py`, own reduction): on the real locus E-type points of C_A are the rational th with
  Im x(psi_A) = 0 (T = O) or |x(psi_A) - e0|^2 = f'(e0) (T = T0); T1, T2 are impossible. All 7,158 primitive tau with
  r <= 188: exactly the four X = +-i, (tb/t)^2, -(t/tb)^2, only for T = O, none on C_A(K) or C_B(K). Reproduces b3box's
  9 fibres and extends them.
- 10:03 Uniform closure of the four generic E roots (`eknown.py`, `ell1.py`): X = +-i lies on C_A(K) iff
  +-t(t^2-1)(t^4-6t^2+1) is a rational square; with z = t - 1/t this maps to y^2 = z^3 - 4z (rank 0, torsion 4), so only
  t in {0, +-1, oo}. X = (tb/t)^2 or -(t/tb)^2 lies on C_A(K) iff +-(t^4 - 6t^2 + 1) is a square: both quartics have
  Jacobian of conductor 32, rank 0, torsion Z/2 x Z/2, so only t in {0, +-1, oo}. Hence these four components never give
  a non-degenerate real point, for every tau. What remains of E uniformly: rational points on the residual plane curves
  (degree 4 in th for T = O after removing the four sections; degree 8 for T = T0); none with r <= 188.
- 10:04 Involution identities checked exactly (`invchk.py`): g_A(-X) = g_B(X); X^4 g_A(1/X) = g_C(X);
  (L1 L2)(-X) = (L1 L2)(X) (so the induced lift on C_AB is (X, y) -> (-X, y), fixed points over X = 0: acts as -1);
  X^2 (L3 L4)(1/X) = (L3 L4)(X) (lift on C_AC is (X, y) -> (1/X, y/X^2), fixed over X = +-1); g_A(-1)/g_A(1) =
  ((t-i)/(t+i))^4. The B_AB, B_AC torsion-class arguments stand (fibrewise constants).
- 10:02 job1 data: of 1,269 fibres only 92 have both M4a twists of proved rank 1; torsion [2,2] and no 2-defect on all.
- 10:08 Uniform E curves (`ecurve2.py`): Im x(psi_A) = 0 on the real locus factors over Q[t, th] as
  (th - 1)(th + 1)(2t th + t^2 - 1)((t^2 - 1) th + 2t) R4, with R4 = (t^2+1)^8 (th^4 + 1) + c(t) th^2 and
  2(t^2+1)^8 - c(t) = -1024 t^4 (t^2-1)^4, so (th + 1/th)^2 = -1024 t^4 (t^2-1)^4/(t^2+1)^8 < 0: R4 has no real point
  for t not in {0, +-1}. The T = T0 curve (degree 8 in th, 32 in t) needs a point of order 4 in M(K).
- 10:10 Uniform 2-primary torsion (`tors4*.py`): T1, T2 in 2M(K) needs +-2 t(t^2-1)(t^4-6t^2+1) in Q^2 (maps to
  y^2 = x^3 - 16x, rank 0); T0 in 2M(K) needs Q16(t) = P8a(t) P8a(-t) in Q^2, i.e. Y^2 = S4(v), v = t^2 + 1/t^2,
  S4 = v^4 - 8v^3 + 248v^2 - 928v + 1168 (Jacobian conductor 24, rank 0, 8 points: v in {+-2, 6, oo}). Hence
  M(K)[2^oo] = E[2] for every primitive tau, and the T0 case of E is empty for every tau.
- 10:12 Uniform 2-saturation (`sat2.py`, `sat3.py`): G+ + T in 2M(K) needs, for T = O: +-2(t^4 - 6t^2 + 1) in Q^2 (not
  2-adically soluble); T = T0: +-Q16(t) in Q^2 (Q16 > 0 on R; +Q16 as above); T = T1, T2: +-(t^3 - t) in Q^2 (rank 0).
  So [M(K)/tors : Z G+ + Z H] = 1 for every tau once G+- generate M4a^{+-ab}(Q)/tors.
- 10:13 Saturation of G+- to 1000 on 11 rank-1 twists (`satchk.py`): ratio 1 (index has no prime factor <= 1000).
- 10:14 Coverage recheck (`covchk.py`, own ellrank, effort 1-2) on 10 of the 64 fibres (6 of the 51, 4 of the 13):
  classification agrees on 10/10; the bounds themselves differ between runs (ellrank is randomised), e.g. 34+11 M4a+-
  proved rank 2 here (wildA (0, 2)), 28+9 M6+ (2, 4) here vs (4, 4).
- 10:16 Q-torsion of both twists is Z/2 for all 2,930 primitive tau with r <= 120 (`torsQ.py`). Local data (`loc23.py`,
  1,314 fibres r <= 80): both twists have additive reduction of type I_n* at 2 (n = 8, 10, ..., growing with v2(rs)),
  c_2 in {2, 4}. Additive reduction at 2 with c_2 a power of 2 kills all odd torsion, so odd torsion is trivial wherever
  that type holds (a uniform proof needs Tate's algorithm at 2 by 2-adic classes, as in RANKSTONES S1).
