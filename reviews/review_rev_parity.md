> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report of rev_parity, the separate hostile AI review (23 December 2026, 09:43–10:18 UTC) of the parity laws R6, R4, R5, the lower bound for M4a, the half-trace points, the link and the parity consequence (the research report `rankstones`), copied from the research reports folder (`reports/rev_parity.md`; sha256 bb2d27c159687f37…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/rev_parity/](checks/rev_parity/README.md). Its MUST M1–M3 and SHOULD S1–S7 are applied word for word: M1–M3, S2, S3 and S7 in `LEDGER.md` (section "The surface W, continued", row "The parity laws R6, R4, R5 and the M4a lower bound (surface W)"; M2 with one correction, said there), all in the integrator's note at the head of `history/surface_w_2026-12-23/parity/rankstones.md` (S3, which concerns `b3box`, in that of `history/surface_w_2026-12-23/m4a_box/b3box.md`). Its finding F-TOOL (PARI 2.17.4 `ellrootno(E, 2)` at large 2-adic valuations) is stated in that row as a caveat on a tool; no report to PARI's authors has been made from this repository. Tier D; not read by a person.

# rev_parity: hostile review of RANKSTONES S1, S1b, S2, half-trace points, the link, and the parity consequence

Written with Claude (an AI model). Hostile-review agent REV_PARITY, 23 December 2026 (UTC). Tier D: AI-written
review, own code (PARI 2.17.4 via cypari2, sympy); nothing here has been read by a person. Work folder
`<workspace>/next/rev_parity/`; everything else read only; nothing sent or pushed.

## VERDICT (final, 10:18 UTC)

| # | Claim | Verdict |
|---|---|---|
| 1 | S1, R6 for every primitive tau, sign entirely at 2 | **HOLDS.** Every step re-derived; the one table row is transcribed correctly and is not even needed (table-free replacement below). |
| 2 | S1b, R4 and R5 | **HOLDS, with one cited input**: the KD rows (C_Delta, C6, C4) = (0, >=6, 2) at 2 for M4c, M4e (no table-free route: no quadratic twist of M4c/M4e is good at 2). M4b's row can be removed like M4a's. |
| 3 | The link and the multiplicities | Q(i)-Jacobians: **PROVED** (exact, re-derived from the corner forms; I extend it to all four genus-1 pieces of each class and to the second degenerate class). Q-multiplicities: lower bounds (2, 2) for M4a (and M4c, M4e), (>= 2, >= 2) for M6 now **PROVED** (conjugation orbits of exact pieces); exact values, M6's extra two copies and its (4, 2) split: **COMPUTED only** (BACKWARDS, at most 143 fibres). |
| 4 | S2 for M4a (rank >= 1 on both twists, every tau) | **HOLDS** (G+- on the curves; x(2G+-) denominators; Res(n+-, N) = 2^40 3^4; Nagell-Lutz correctly applied). |
| 5 | Half-trace points; P_M = 2H; M(Q(i))/tors = Z G+ + Z H | Identities **HOLD EXACTLY up to the sign of P**, but the three stated signs are mutually inconsistent (SHOULD). P_M = 2H is a one-line formal fact. Z G+ + Z H: computed only (not proved; spot check consistent). |
| 6 | Consequence: no fibre parity-blocked (2-parity theorem) | **HOLDS, more robustly than stated** (needs only that the Q(i)-multiplicities of M4a and M6 have even sum, not the (2, 2, 4, 2) split), but "parity-blocked" must be defined and the dependence on computed multiplicities stated (MUST). |

**No FATAL finding.** Three MUST items (wording/scope), seven SHOULD items, and one tool finding of independent
value: **PARI 2.17.4 `ellrootno(E, 2)` is wrong at very large 2-adic valuations** (details in F-TOOL).

## What was re-derived and tested (all own code)

- **Link** (`rp_link.py`, `rp_census.py`, `rp_link2.py`): the eight corner forms derived from scratch as linear forms
  in X; Jacobians via Cremona's invariants. Among all 210 genus-1 pieces (|S| = 3, 4), each of M4a, M6, M4b, M4c, M4e
  has exactly four, each exactly isomorphic over Q(i)(r, s) to the closed form (equal j; twist ratio a square: 1, -1,
  ((r+is)/(r-is))^4, (a/b)^2, -(a/b)^2). Conjugation orbits: M4a, M6, M4c, M4e: two pairs each; M4b: four fixed pieces.
  Second degenerate class (normalisation at X = -1, `rp_kappa2.py`): every ratio prod L_k(-1)/L_k(1) over these pieces
  is a square in Q(i)(r, s) (1, -1, ((r-is)/(r+is))^4, (b/a)^2, -(b/a)^2), so **R4, R5, R6 hold verbatim for kappa0'**.
- **Resultants** (`rp_res.py`): c4, c6, Delta of all ten curves refactored; 20 irreducible factors; all 190 homogeneous
  resultants. Every pair involving a factor of Delta has only the primes 2, 3 (F1, F4 confirmed and strengthened);
  primes > 3 occur only between c4/c6 cores of different curves or c6 cores, which the proofs never use. All factors
  irreducible, so Delta != 0 for every primitive tau with rs(r^2 - s^2) != 0.
- **Congruences** (`rp_cong.py`, residues mod 2^5 and 3^4): P16, R16, Q16, T16, Yb = 1 (mod 16); Z8+-, P8+-, ab = 1 or 9
  (mod 16); Uc, Ue = 3 (mod 16), Wc, Ve = 9 (mod 16); v3(Uc) = v3(Ue) = 1, v3(Wc) = v3(Ve) = 2 exactly; all other cores,
  P8+-, ab, N are 3-units. (F2, F3, F6 confirmed; "3 | Ve" is in fact v3(Ve) = 2.)
- **KD table** (arXiv:2303.07883 source, Appendix A, Notation A.1): row (C_Delta >= 4, 3, 2): +1 iff c6' = 3 (mod 4);
  rows (0, >=6, 2): c4' = 1 (4): +1 iff c4' + 4c_{6,4} = 5 or 9 (16); c4' = 3 (4), C6 != 4: -1. RANKSTONES' transcription
  and reduced triples (4+2k, 3, 2), (0, 5+k, 2), (0, 7+2k, 2), M4b (4+2k, 3, 2) are correct. Against PARI on 4,000
  constructed curves in these rows (C_Delta 4..39, C6 6..49, m 0..4, non-minimal models; `rp_kdrows2.py`): 0 mismatches.
  Here c4' = -81 Uc = -81 (ab)^2 Ue = 13 (mod 16), so in fact **w2 = -1 for all four of M4c^+-, M4e^+-** (explicit).
- **Per-prime audit** (`rp_w.py`, `rp_special.py`, `rp_w23.py`): ellrootno(E, p) and elllocalred at every bad prime for
  all ten curves. Full audit: 6,000 adversarial fibres (r, s <= 3000: small, v2(rs) up to 10, v2(rs) = 1, r = 2^k,
  r = 3^k, high 3-adic valuation of r +- s, r - s = +-1, s > r, negative r) and 2,706 special fibres (a = +-1 and
  b = +-1 Pell families, s = 1, r - s = 1, r or s = 2^k, 3^k, N prime): **0 violations** of R6, R4, R5, of every
  per-prime claim (odd-p products, 3-adic pairs, M4c/M4e good at 3, 2-adic pairs, M6+ split, M6- w2 = -1, the k = 1 row
  rule). Local audit at 2 and 3 only: 20,000 tau with v2(rs) up to 299, v3 up to 150, |r|, |s| up to 10^90: 143
  "violations", **all M4c 2-adic pairs at PARI-bug valuations** (F-TOOL); everything else holds.
- **Table-free checks of the 2-adic signs** (`rp_cong.py`, `rp_sel.py`, `rp_m4b2.py`): Tate's algorithm only
  (elllocalred): M4a^{eps ab} twisted by 2 eps is good at 2 when v2(rs) = 1 (393/393), M4b has a good 2u-twist
  (393/393), M6^{+2ab} split I_n with Tamagawa n, M6^{-2ab} and M4a (k >= 2) of type I_n* (1,228/1,228). Monsky
  (2-Selmer parity, no root numbers): on 40 fibres with v2(rs) = 1, 2, 3 the parities of s2 of the M4a pair and the M6
  pair equal the predicted (-1)^{...} with 2-adic pairs (-1, +1): 40/40.
- **Half-trace** (`rp_half.py`, `rp_cov.py`, `rp_halfnum.py`): G+ on M4a^{ab}, G- on M4a^{-ab}: exact. x(2G+) =
  3 n'_+/(4 (r-s)^2 (r+s)^2 N^4), x(2G-) = 3 n'_-/(16 r^2 s^2 N^4), Res(3 n'_+-, N) = 2^40 3^4 (as claimed). Own
  construction of the degenerate point: the 2-covering map pi(X, y) = (3H/(4y^2), 27 g6/(8y^3)) (g6 = Jacobian of
  (g, H)/12, syzygy checked) gives pi(1, 1) = [2Q1 - D_X] = [Q1 - Q2] = P exactly. Exact over Q(i) on 40 fibres:
  P = +-(G-' - G+), and whenever P = G-' - G+: P + P^c = -2G+, P - P^c = 2G-' (G-' = phi(G-), phi(x, y) = (-x, iy)).
  P is in 2M(K) on 30/30; full 2-torsion over K. G+- has height ratio 1 to a saturated generator on 7/7 rank-1 twists.
- F5: P8- = (Re F)^2 + (Im F)^2 exactly; Im F = -2rs a; Res(Re F, Im F) = 2^10. Confirmed.

## Findings

### FATAL: none.

### MUST
- **M1 (consequence, S1 and SUMMARY 1).** "Parity-blocked" is used without definition and "with the even
  multiplicities (2, 2, 4, 2)" overstates what is needed and what is proved. Replace the Consequence paragraph by:
  > **Consequence (given the link).** By Monsky's 2-parity theorem over Q, w(E/Q) = (-1)^{s_2(E)} with
  > s_2 = dim Sel_2(E/Q) - dim E(Q)[2]; so for every tau an odd number of M4a^{+-}, M6^{+-} have odd 2^infinity-Selmer
  > corank. Call a fibre parity-blocked on this quadruple if every member E satisfies w(E) = (-1)^{mu_E}, where mu_E
  > is its exact Q-multiplicity in the class cover (then the 2^infinity-Selmer corank cannot equal mu_E - 1). Since
  > mu(M4a^+) + mu(M4a^-) + mu(M6^+) + mu(M6^-) = mu_{Q(i)}(M4a) + mu_{Q(i)}(M6), a blocked fibre would have
  > product (-1)^{mu_{Q(i)}(M4a) + mu_{Q(i)}(M6)}; R6 forbids this whenever that sum is even. Proved here: mu_{Q(i)}(M4a)
  > >= 4 and mu_{Q(i)}(M6) >= 4 from four exact genus-1 pieces each (Q-lower bounds (2, 2) and (>= 2, >= 2)); computed
  > (BACKWARDS, 3 fibres for the Q(i)-spectrum, 143 for the Q-split): the exact values 4 and 6 and the split (4, 2).
  > The same holds for the second degenerate class kappa0' (its pieces are Q(i)(r, s)-isomorphic to those of kappa0).
  > This is a statement about parity only; it gives no upper bound on any rank.
- **M2 (LEDGER/summary scope of "checked against PARI").** Add to every place that cites PARI checks of 2-adic root
  numbers: "PARI 2.17.4 ellrootno(E, 2) is unreliable for v2(c6) >= 72 (see rev_parity F-TOOL); all PARI checks
  quoted here are at v2(rs) <= 37 for M4a, M6 (unaffected: v2(c6) = 9, 12) and r <= 120 for M4c, M4e, M4b." Without
  this, a later census at large v2(rs) would report false counterexamples to R4/R5 (it does: v2(rs) = 63, 64, ...).
- **M3 (the link paragraph).** Replace "that they are the factors of the class cover with Q-multiplicities (2, 2) and
  (4, 2) is BACKWARDS' and wildA's computation (not re-done here)" by: "Each class has exactly four genus-1 pieces,
  each Q(i)(r, s)-isomorphic to the closed form (exact; rev_parity `rp_census.py`, `rp_link2.py`); for M4a (also M4c,
  M4e) they form two conjugate pairs, so each Q-form occurs at least twice over Q; for M6 the genus-1 pieces give
  at least two copies of each Q-form. The remaining two copies of M6 (in higher-genus pieces), the absence of further
  copies, and the split (4, 2) are computed (BACKWARDS), not proved."

### SHOULD
- **S1 (table-free proof at 2 for M4a; replace the k = 1 sentence of the proof).**
  > (p = 2, M4a) v2(c4) = 6, v2(c6) = 9, v2(Delta) = 16 + 2k with k = v2(rs) >= 1, and c6' = -eps 3^6 (ab)^5 R16
  > = -eps (mod 4), since ab = 1 (mod 8) and R16 = 1 (mod 16). If k >= 2, v2(j) = 2 - 2k < 0 and the reduction is
  > additive potentially multiplicative, so w2(M4a^eps) = (-1, -c6)_2 = eps (Kellock-Dokchitser, Thm 2.3(vi)). If
  > k = 1, the twist of M4a^eps by 2 eps has (c4, c6) = (2^8 c4'', 2^12 c6'') with c4'' = 3^4 (ab)^2 P16 odd and
  > c6'' = -3^6 (ab)^5 R16 = 3 (mod 4); by Kraus's criterion at 2 (Kraus 1989) these come from a 2-integral model of
  > discriminant valuation 2k - 2 = 0, so the twist has good reduction and w2(M4a^eps) = chi_{2eps}(-1) = (2 eps, -1)_2
  > = eps (twist of good reduction by a ramified quadratic character). Hence w2(M4a^+) w2(M4a^-) = -1 for every k;
  > this agrees with the Halberstadt-Rizzo row (C_Delta >= 4, 3, 2), which is not needed.
  Same for M4b in S1b: w2(M4b^{(A0, B0)}) = -1, w2(M4b^{(A0, -B0)}) = +1 for every k (k >= 2 by Thm 2.3(vi) with
  c6' = 3^6 N^4 Z8- Z8+ = 1 (mod 4); k = 1 because the twist by -+2 has c6'' = 3 (mod 4) and good reduction).
  (Checked: Tate's algorithm on 393 + 393 + 835 fibres; PARI individual signs 2,451/2,451.)
- **S2 (half-trace signs).** Replace "P + P^conj = 2 G_+ and P - P^conj = 2 G_-" and "P = G_-' - G_+" by: "with
  G_-' := phi(G_-), phi(x, y) = (-x, iy): M4a^{-ab} -> M4a^{ab}, one has P = G_-' - G_+, hence P + P^conj = -2G_+ and
  P - P^conj = 2G_-' (for the other orientation of P all three signs flip)." As written the three cannot hold together.
- **S3 (P_M = 2H, b3box).** Replace "an exact identity over Q(i)(t)" by the proof: Q1 = (1, 1), Q2 = (1, -1) lie in
  one fibre of X, so Q1 + Q2 ~ D_X ~ 2W for any K-rational Weierstrass point W (X a root of some L_k), hence
  P = [Q1 - Q2] = [D_X - 2Q2] = 2[W - Q2]. "M(K)/tors = Z G+ + Z H" stays "computed".
- **S4 (R4 statement typo).** "w(Ef) w(M4c+) ..." should read "w(E_e0) w(M4c+) ...".
- **S5 (S1b 2-adic, sharper).** Replace "the sign depends only on c4' and on c4' + 4 c_{6,4} (mod 16), with
  4 c_{6,4} = 0 (mod 16) there" by "c4' = -81 Uc = 13 (mod 16) for M4c and -81 (ab)^2 Ue = 13 (mod 16) for M4e, and
  4c_{6,4} = 0 (mod 16) since v2(c_{6,4}) = C6 - 4 >= 2; so the KD row gives w2 = -1 for all four curves M4c^+-, M4e^+-."
  Cite KD's corrected table (they note typos in Rizzo's Table III, including the definition of c_{6,e}, which this row uses).
- **S6 (F6).** "3 | Ve" -> "v3(Ve) = 2"; record v3(Uc) = v3(Ue) = 1. Kraus at 3 is just v3(c6) != 2; cite it.
- **S7 (second degenerate class).** Add: R4, R5, R6 hold for kappa0' as well (pieces Q(i)(r, s)-isomorphic).

### F-TOOL: a PARI 2.17.4 bug in ellrootno(E, 2) (independent value; nothing sent)
- On M4c^+- the 2-adic signs returned at v2(rs) = 63, 64, 127, 128, 191, 192, 255, 256 differ from the KD rule
  (w2 = -1 for both); on M4e^+- at v2(rs) = 31 (mod 32). On constructed curves of row (0, >=6, 2) PARI disagrees at
  v2(c6) = 66, 67, 69, 130, 133 (model y^2 = x^3 - 27c4 x - 54c6). The disagreements recur with period 64 in the
  valuation, so they look like a machine-word shift; all agree with the rule below v2(c6) = 66.
- Why PARI is the one in error: M4c(r, 2^k u) tends 2-adically to L_r: y^2 = x^3 + 5184 r^16 x as k -> infinity, at the
  same v2(Delta) = 24. Local constancy then forces w2 to be eventually constant in k, but PARI's values flip at
  isolated k and flip back (`rp_pari_bug.py`, `rp_pari_bug2.py`, `rp_pari_bug3.py`).
- What it affects: no proof here, and no PARI check in the project's ranges (v2(rs) <= 11 for r <= 3000; the bad
  valuations are v2(c6) >= 66). A census at extreme valuations, though, would report false R4/R5 failures. Reporting
  it upstream is Drew's call.

## Proposed LEDGER wording (tier D)
- **R6 parity law (tier D; AI-written proof, independently re-derived and audited by an AI reviewer; not read by a
  person).** For coprime r, s with r - s odd and rs(r^2 - s^2) != 0, the four explicit curves M4a^{+-ab}, M6^{+-2ab}
  satisfy w(M4a^+) w(M4a^-) w(M6^+) w(M6^-) = -1, i.e. w(M4a/Q(i)) w(M6/Q(i)) = -1. The local product is +1 at infinity
  and at every odd prime and -1 at 2: w2(M4a^{eps ab}) = eps and w2(M6^{+-2ab}) = -1. Inputs: exact resultants
  (primes 2, 3 only), Tate's and Rohrlich's local root numbers, and Kraus's criterion. The M4a and M6 curves are the
  Q(i)-Jacobians of exactly four genus-1 pieces each of the class cover of both degenerate classes (exact).
  Consequence (Monsky's 2-parity theorem): for every tau an odd number of the four have odd 2^infinity-Selmer corank,
  and no fibre is parity-blocked on this quadruple, provided mu_{Q(i)}(M4a) + mu_{Q(i)}(M6) is even (computed value
  4 + 6; proved lower bounds 4 + 4). No rank bound.
- **R4, R5 parity laws (tier D; same status).** w(M4c/Q(i)) w(M4e/Q(i)) = w(E_e0) = sign(ab) and
  w(M4a/Q(i)) w(M4c/Q(i)) w(M4b/Q(i)) = +1 for every primitive tau and both degenerate classes. Same inputs as R6,
  plus one cited table: Kellock-Dokchitser, Appendix A, rows (0, >=6, 2) (Halberstadt-Rizzo, corrected), for M4c and
  M4e at 2.
- **M4a zero-slack and half-trace points (tier D).** G_+ = (24 (r^4+s^4)(ab)^2, 108 (r^2-s^2) N^4 (ab)^2) in
  M4a^{ab}(Q) and G_- = (12 (r^4+6r^2s^2+s^4)(ab)^2, 216 rs N^4 (ab)^2) in M4a^{-ab}(Q) have infinite order for every
  primitive tau (Nagell-Lutz on 2G_+-: Res(numerator, N) = 2^40 3^4). The degenerate point is P = G_-' - G_+
  (G_-' = (-x, iy) of G_-), so P + P^conj = -2G_+ and P - P^conj = 2G_-'; also P = 2H with H = [W - Q2] for any
  Weierstrass point W. Computed only: G_+- generate on the rank-1 twists tested; M(Q(i))/tors = Z G_+ + Z H.
- **Tool caveat (computed).** PARI 2.17.4 ellrootno(E, 2) returns wrong signs for some curves with v2(c6) >= 66.

## Files (`<workspace>/next/rev_parity/`; `python3 -I`)
| File | What |
|---|---|
| `rp_link.py` (+ `rp_link.pkl`), `rp_census.py` (+ `.pkl`), `rp_link2.py`, `rp_kappa2.py` | corner forms from scratch; Jacobians; census of the 210 genus-1 pieces; exact isomorphisms; conjugation orbits; kappa0' |
| `rp_res.py` (+ `.pkl`) | c4, c6, Delta factored; all 190 resultants |
| `rp_cong.py` | residue checks mod 2^5, 3^4; Tate's-algorithm-only 2-adic checks |
| `rp_curves.py`, `rp_w.py`, `rp_special.py`, `rp_w23.py` | ten curves at (r, s); per-prime audits (full; special tau; local at 2, 3) |
| `rp_sel.py` (`rp_sel.log`) | Monsky test: 2-Selmer parities vs predicted 2-adic signs |
| `rp_half.py`, `rp_cov.py`, `rp_halfnum.py` | G+- symbolic; covariant map; exact half-trace identities over Q(i) |
| `rp_f5gen.py` | F5; generator spot check |
| `rp_kdrows.py`, `rp_kdrows2.py` | KD rows vs PARI (random; constructed) |
| `rp_m4c2.py`, `rp_m4c3.py`, `rp_pari_bug.py`, `rp_pari_bug2.py`, `rp_pari_bug3.py`, `rp_m4b2.py` | the PARI anomaly; M4b individual signs |

Memory note for the main session: nothing about the user was learned or used.

## Log
- 09:43 start; hard stop 14:30.
- 09:56 link, resultants, KD transcription, G+- symbolic, P (own covariant-map construction) mod E[2] done.
- 10:03 per-prime audits done; PARI 2-adic bug found and isolated (rp_pari_bug.py, rp_pari_bug2.py). Selmer-parity run started.
- 10:08 Selmer-parity (Monsky) test, table-free: 40 fibres (v2(rs) = 1, 2, 3): parities of s2 of the M4a pair and the M6
  pair match the predicted 2-adic signs (-1, +1) on 40/40 (`rp_sel.py`). Census of genus-1 pieces (`rp_census.py`,
  `rp_link2.py`): each of M4a, M6, M4b, M4c, M4e has exactly four genus-1 pieces, each exactly K(r,s)-isomorphic to the
  closed form; conjugation orbits give Q-lower bounds (2,2) for M4a, M4c, M4e and (>=2, >=2) for M6. Half-trace: with
  the covariant-map construction P = pi(1,1) (independent), P = +-(G-' - G+) EXACTLY and P + P^c = -+2G+ exactly on 40/40.
  F5 identity and Res(Re F, Im F) = 2^10 confirmed. G+- = generator (height ratio 1) on 7/7 spot-checked rank-1 twists.
- 10:18 KD rows vs PARI on 4,000 constructed curves (0 mismatches below the bug); PARI bug shown generic (rp_pari_bug3.py); special-tau audit (2,706, 0 violations); kappa0' pieces K-isomorphic; final report written.
