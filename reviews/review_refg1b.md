> Integrator's note (i20, run 20; an AI model, not read by a person): the report of REFG1B, the separate hostile review of agent G1C's degree bound for curves of genus 1 (G1-B and its lemmas, the low-degree exclusions G1-Q4, G1-Q5, G1-E, G1-S, the round-17 reconciliation), copied unedited from the conductor's reports folder (`reports/refg1b.md`, Final of 16:15 UTC 1 December 2026; sha256 0fc145b998519e6b…). Verdict: G1-B holds given Miyaoka's Remark G; findings M1 (the quintic case list has 48 classes, not 39), M2 (G1-B0's split case), S1–S3 and nits, all applied by agent g1f (`experiments/genus1_bound/G1C.md` §11), whose fixes were reviewed by REF20A ([review_ref20a.md](review_ref20a.md)). Its scripts for the nine missing classes are in `experiments/genus1_bound/lowdeg/refg1b_m9/` (`orig_*`, byte for byte its files); its other scripts are not in this repository. Paths in it (`/home/claude/...`) are the conductor's machine.

# Report REFG1B (hostile review of G1C: G1-B, G1-Z, G1-n, G1-Q/E/Q5)

Written by an AI model (REFG1B), not read by a person. Nothing sent anywhere. Material under review:
/home/claude/conductor/g1c/G1C.md, its scripts (copied to /home/claude/refg1b_scratch/g1c_copy, run with python3 -I),
reports/g1c.md. Hard stop 18:00 UTC 1 Dec 2026.

## Log
- 06:30 UTC: started; read G1C.md (all), reports/g1c.md, reports/ref17.md. Scripts copied to scratch.
- 06:34 UTC: Miyaoka PRIMS 44 (2008) read through the page reader (direct PDF download blocked by the proxy, 403 for ems.press).
  Extracted (fragments verbatim): Thm 1.3 "Let X be a surface of non-negative Kodaira dimension (i.e., X is not a ruled
  surface) and let C be an irreducible curve of genus g on it. (i) If α is a real number with 0 ≤ α ≤ 1, then
  (α²/2)(C² + 3CK_X − 6g + 6) − 2α(CK_X − 3g + 3) + 3c₂(X) − K_X² ≥ 0." Remark G: "In the subsequent proof, we do not use
  the irreducibility of C. Theorem 1.3 (i) stays true for reduced reducible curve C = ΣC_i if we define the genus
  g = g(C) by g(C) − 1 = Σ(g(C_i) − 1)." Conventions: "All the surfaces will be non-singular and projective unless
  otherwise mentioned"; "By the (geometric) genus of an irreducible curve, we mean the genus of its normalization."
  Proof: blows up the singular points of C, then a log resolution; Zariski decomposition of an auxiliary Q-divisor D_α;
  works with rational α (real α by continuity, not spelled out - harmless, M is a polynomial in α). (i) needs only
  κ(X) ≥ 0 ("X a surface with effective K_X (as a Q-divisor)"); minimality/nefness only in (iii). This agrees with G1C's
  quotation of Remark G.
- 06:37 UTC: second page-reader pass on Miyaoka (occurrences of "irreducible"/"component"/"connected"; Chern numbers of
  E_α). Outside statements, "irreducible" occurs in the proof only in the symbol list of §3 ("C an irreducible curve on X")
  and in §2's definition of negative definite cycles (cycles of irreducible curves G_i - not C). Prop. 3.5 obtains (i) from
  Prop. 3.2 using "C² + CK − Σ m_i(m_i − 1) = 2g − 2" (sum over all, incl. infinitely near, singular points of C). For a
  reduced reducible C with g − 1 := Σ(g(C_i) − 1) this adjunction identity holds verbatim (intersection points of
  components are singular points of C; p_a(C) − 1 = Σ(p_a(C_i) − 1) + Σ_{i<j} C_i·C_j), so Remark G is consistent with
  the proof structure as extracted. Sanity checks of the reducible version (mine): elliptic K3 with n I₁ fibres, C = their
  sum: (i) at α = 1 gives n ≤ 24 (sharp: e = 24); K3 with n disjoint (−2)-curves: n ≤ 18 (true bound 16); I_n cycles:
  Σ n ≤ 24 (sharp). No violation found. Conclusion for task 1: the remark says what G1C needs; hypotheses (X smooth
  projective, κ ≥ 0; no minimality, no nefness, no singularity restriction on C; g = geometric genus) are met by Ṽ, Z, Z'.
- 06:39 UTC: own re-derivation (by hand) of the three inequalities, D² = 256d² − N2/2, D_Z² = 512d², D_Z'² = 512d² − N2,
  K·D = 384d / 768d / 768d + N1, invariants K² and c₂ of Ṽ, Z, Z' (e(V) recomputed: 256·13 − 128·30 + 64·12 + 32·8 = 512),
  r ≤ N1 and ∂M/∂(g−1) = 3α(2 − α) ≥ 0: all agree with G1C §2.4.
  Own code /home/claude/refg1b_scratch/mine/my_bound.py (no G1C import): integer S1 ∈ [0,3d], S2 = S1²/8, d ≤ 400: last
  survivor d = 152 (S1 = 173); D(S1) table for S1 ≤ 12 identical to G1C §2.6. my_cert.py: monotonicity derivatives
  −9c²/(4d²), 3c²(σ − 6)/(8d²), −9c²/(4d²) re-derived; G1C's three pieces at d₀ = 154 re-checked exactly: max on each
  interval −2.09e−5, −4.04e−5, −1.05e−3 (all < 0), c ≤ d₀. Certificate holds. Margins are tiny but exact.
- 06:44 UTC: **FINDING (quintic case list incomplete).** Own enumerator (my_configs.py: types = every non-empty subset of
  the cell lines through a special point, or one line at a simple point; 4 odd points with repetition; every cell line
  odd; up to the same D4) gives **48** quintic configurations, not 39. G1C's 39 (configs_d5all_v2.json) are a subset; the
  other 9 are missing because `configs_d5all.py`'s `canon()` keys an odd point by (label, odd lines) only, without its
  image point: a T1 or D1 point (one odd line) at two different special points of the same line gets the same key, and
  the second configuration is silently dropped by `if key not in out`. The 9 dropped configurations (diff5.py) all
  contain a T1 or a D1 point (e.g. T1 and T2 over the same triple point (1:1:0) plus T at (0:1:0) and (1:−1:0)); none was
  sent to Magma. Minimal S1 of the dropped ones: 3 (three of them: T2 + D1 + T + T) or 5 (six). So G1-Q5 ("all 39 ...
  so no genus-1 curve over a plane quintic") is NOT established; G1-S's "d ≥ 6" inherits the gap. Unaffected: G1-B,
  G1-E, G1-S's "S1 ≥ 2" and "S1 = 2 ⇒ d = 6" (the dropped configurations have S1 ≥ 3).
  Degree 4: my own enumeration with the G1-Q(b) filters (Σt ≥ 10, N₁ ≤ 4, N_B ≤ 1, N_O ≤ 2) gives exactly G1C's 21
  (same canonical classes), so the degree-4 list is complete despite the same canon() defect.
  Transcript: each of the 39 v2 configurations has a "unit" verdict line in a request whose input contains it (32, 33,
  35, 38 only via the e₁ / (e₁ = 0, e₄ ≠ 0) Rabinowitsch split; the split is correct: Ec[2] = e1 = coeff of t⁴, Ec[5]
  = e4 = coeff of t, E = t(e1 t³ + e2 t² + e3 t + e4) with roots 1, λ; config 32's four images are four distinct
  points of E = 0, so E ≢ 0 forces rank 3).
- 06:47 UTC: G1-E pieces re-checked: G1-Q(a) (≤ 2 cell lines per square root N of M, 4 roots, ≤ 8 < 9; Π_N = ℙ(W)
  would make Γ a conic) and G1-Q(b) (≤ 1 line with deg O = 4; ≤ 4 with O = 1 by plane ∩ projected Veronese in ℙ⁴,
  finiteness argued by the dual-curve/pencil dichotomy in char 0; lines with deg O ≥ 2 ≤ Σt/2) re-derived by hand:
  correct. Cubic parity, lines (b ≥ 5) correct. Conics: own exact script my_conics.py (b = 2·#non-tangent − #pairs of
  non-tangent lines meeting on Γ): 28 five-sets, counts (0,3,6)×12, (0,4,8)×12, (1,4,7)×4 — same as G1C; none with
  b = 4 off the triple points. G1-E holds given G1-B's S1 = 0 case (which uses F_Z on the whole orbit, i.e. Remark G;
  G1-B0 alone gives only d ≤ 2304 there).
  Magma generator logic (gen_magma_compact.py) read: odd points at 0, ∞, 1, λ (PGL₂, 3-transitive), scaling c₁ = 1
  (p₁ is never type S after the sort), f(p_k) = c_k P_k, synthetic division by each odd point of each line (remainders
  = equations), then "constant × square" conditions: for a quartic quotient the two-ended identities, which I verified
  vanish identically on κ(s₀t² + s₁t + s₂)² (so they are necessary, which is all a "unit" verdict needs); quadratic:
  discriminant. Rabinowitsch on λ(λ−1)c₂c₃c₄; rank saturation by 3×3 minors. Sound as a non-existence certificate.
  Second source for Thm 1.3 (i): Ciliberto–Roulleau arXiv:1406.7478 Thm 2.1 quotes the same inequality (×2, with
  a = 3c₂ − K²) for irreducible curves on κ ≥ 0 surfaces; they do not use reducible curves.
- 06:49 UTC: minimal S1 per quintic class (T/T2 branch multiplicity ≥ 1 odd, T1 ≥ 2 even; s1min.py): 48 classes =
  1 (S1 ≥ 1) + 8 (≥ 2) + 16 (≥ 3) + 13 (≥ 4) + 10 (≥ 5); G1C's v2 has 1 + 8 + 13 + 13 + 4. The S1 = 1 class
  (T + 3 D) and all eight S1 ≤ 2 classes are in v2, so G1-S's "S1 ≥ 2" and "S1 = 2 ⇒ d = 6" survive; its "d ≥ 6" does
  not (3 missing classes with S1 ≥ 3, 6 with S1 ≥ 5; G1-B allows d = 5 for S1 ≥ 1). gen_magma_d4.py (used for degree-4
  configurations 0–13) read: same encoding; no S-type point occurs in the 21 degree-4 configurations (checked), so its
  missing S-type branch is never exercised.
  Re-running G1C's eta20_check.py (scratch copy, python3 -I) in the background for reproducibility.
- 06:51 UTC: third page-reader pass on Miyaoka §3: D_α = π*μ*K_X + E + F + G + αC; "Let Dα = Pα + Nα be the Zariski
  decomposition into the G-nef part and the G-negative part", N_α = Σ_{j>s} b_j E_j supported on the exceptional
  locus G of the log resolution, never on C̃; log-resolution condition (b): reduced total transform SNC, C̃ nonsingular;
  connectedness of C̃ not used; adjunction "C² + CK_X − Σ m_i(m_i − 1) = 2g − 2" is the only place g enters. For a
  reduced reducible C, C̃ is a disjoint union of smooth curves and that identity holds with Remark G's g. I find no step
  that needs irreducibility. (Still a reading through an extractor; a person should read pp. 403–417.)
- 06:52 UTC: **G1-B0 (fallback without Remark G) has a gap** (single_vs_orbit.py): it allows a split preimage
  C_Z = C ⊔ C on Z "only if ρ = 0, i.e. S1 = 0". Wrong: the cover C̃_Z → C̃ is ramified exactly at the branches of C
  through nodes with ODD intersection with E_x (deck involution ξ ↦ −ξ; an invariant ξ-branch is an odd function of the
  parameter, so odd order); a branch of Γ with even multiplicity at a triple point (e.g. type T1) can lift to branches
  with even E_x-intersection, so split preimages are possible with S1 > 0. In the split case the single-component
  bound is d ≤ 2304 for every σ (the S1-terms drop out). So G1-B0 should read d ≤ max(2304, B(σ)) for σ < 4 − 2√2;
  its table (S1 = 2..12: d ≤ 1153..1162) is not justified (S1 = 1 is: a smooth branch always lifts ramified). G1-B
  itself is unaffected (the orbit version ranges over all 0 ≤ r ≤ N1).
- 06:56 UTC: (log times above corrected to the system clock; they had been estimated too late.) Background: re-run of G1C's eta20_check.py; a sympy Gröbner attempt (mod 32003, evidence only) on the first of the 9 missing quintic configurations (missing9.py).
- 07:08 UTC: re-run of G1C's eta20_check.py (scratch copy, python3 -I, data = untrusted new20_exact.json, 1134 s):
  output identical to the saved eta20_check.txt except timings and the header line. Read its criterion: (L) pole order
  ≤ ⌊K/2⌋ of the df^K ds^(m−K) coefficient along a cell line (w² = f, df = 2w dw: correct and complete at generic
  points of the line); (N) pull-back to the ξ-plane of the quadric cone w₃² = w₁² + w₂² (f₁ = ((ξ₁²−ξ₂²)/2)²,
  f₂ = (ξ₁ξ₂)², f₁ + f₂ = ((ξ₁²+ξ₂²)/2)²: correct), polynomial in (ξ, dξ) plus extension over the (−2)-curve (θ-divisibility
  and direct substitution); with the line at infinity (check_more.py) and Hartogs at the remaining finitely many
  smooth points this is a complete regularity criterion. Reproducibility only (same code), not independence.
  Real-σ survivor intervals (real153.py, float): d = 152: σ ∈ [1.13785, 1.13962] (contains S1 = 173 only);
  d = 153: [1.138067, 1.138071] (no integer S1); d = 154: empty. Matches G1C §2.5.
  check_more.py re-run started.
- 07:10 UTC: the 9 missing quintic configurations written in G1C's json format:
  /home/claude/refg1b_scratch/mine/configs_d5_missing9.json; Magma input generated locally with G1C's
  gen_magma_compact.py (5, that json, 0..8) -> /home/claude/refg1b_scratch/mine/missing9_magma_NOT_SENT.m (13 KB;
  NOT sent; one configuration per request would be needed). Hand look at the first one (T1 + T2 over (1:1:0), T over
  (0:1:0) and (1:−1:0)): orders force β = κ(t−p₁)²(t−p₂)(t−p₃)(t−p₄) and two members of the pencil ⟨(t−p₁)(t−p₂),
  (t−p₃)(t−p₄)⟩ with ratio 2 to be squares — very overdetermined, so a unit ideal is expected, but nothing is proved.
- 07:17 UTC: re-run of G1C's check_more.py (571 s): output identical to the saved check_more.txt except timings and
  header (eta20/row1 at the three triple points at infinity and the line at infinity; the twelve degree-24 tensors on
  all lines, nodes and infinity; negative control fails as expected). Reproducibility only.
- 07:17 UTC: closing the quintic gap without Magma (own sympy Gröbner bases over Q, local). Missing configuration #1
  (T1 + T2 over (1:1:0) with odd lines (−1,−1) | (−1,0),(−1,1); T over (0:1:0); T over (1:−1:0)) reduced by hand:
  with p₁ = 0 (T1), p₂ = ∞ (T2), p₃ = 1, p₄ = λ, the line (−1,−1) has order ≥ 3 at p₁ and ≥ 2 at p₂, so exactly
  A − B = κ₁t³ (A = E − α, B = β), μ₁ = 2, μ₂ = 1; A = κ₂t²(t − q)², A + B = κ₃t²(t − q₃)²; comparing coefficients
  κ₃ = 2κ₂, q₃ = −q (q₃ = q gives A − B ≡ 0), so B = κ₂t²(t² + 6qt + q²), and B(1) = B(λ) = 0 forces q² + 6q + 1 = 0,
  λ = q². Remaining unknown E = (t − 1)e(t): e, e ± t²(t − λ) and x₁ = (2E − A)/(t − λ), x₁ ± t²(t − 1) must each be
  a constant times a square (two-ended identities). cfg1_reduced.py: Gröbner basis over Q = [1] (11 s). So
  configuration #1 has no solution (tier D: my hand reduction + sympy).
- 07:23 UTC: missing configuration #2 (T1 over (1:1:0) with odd line (−1,0); T2 there with (−1,−1),(−1,1); T over
  (0:1:0), (1:−1:0)): line (−1,0) has order ≥ 3 at p₁ = 0 and ≥ 2 at p₂ = ∞, so A = κt³; A − B = t²(t − q)²,
  A + B = −t²(t + q)² (forced as in #1), B = −t²(t² + q²), and B(1) = B(λ) = 0 gives λ = −1, q² = −1. With
  E = (t − 1)e: e ± t²(t + 1), e and x₁ = (2E − A)/(t + 1), x₁ ± t²(t − 1) constant × square: cfg2_reduced.py,
  Gröbner basis over Q = [1] (1.9 s). Configuration #2 excluded (tier D).
- 07:34 UTC: semi-generic exact solver m9_hand.py (sympy Gröbner over Q; special row parametrised in closed form,
  the two other rows by X_i coefficients with synthetic division and constant×square identities as in G1C's
  generator; Rabinowitsch on λ(λ − 1) and on no base point at the four odd points). Patterns: A (#1, #8: T1 with odd
  line X − B and T2 with odd X, X + B over one row point), B (#2, #9: T1 odd X, T2 odd X ± B), C (#4, #7: T2 over the
  row point, T1 at a second triple point Q on its tangent line), D (#3, #5, #6: T2 over the row point, D1 at a double
  point Q on its tangent line). Results so far: #1, #2, #8, #9 UNIT over Q (1.5–4.7 s each).
  Pattern C by hand: the tangent line c has order ≥ 2 at p₁ and ≥ 3 at p₂ = ∞, so f_c = t²; the row relation (f_a = tS_a², f_b = tS_b²) becomes
  #4: S_a² + t = 2S_b², #7: S_a² + S_b² = 2t, i.e. (S_a − √2S_b)(S_a + √2S_b) = −t, resp.
  (S_a + iS_b)(S_a − iS_b) = 2t, so S_a, S_b are linear and f_a = tS_a² vanishes at p₂ = ∞; but line a
  ((−1,−1), resp. (0,−1)) does not pass through Q ((0:1:1), resp. (0:0:1)), so (E,α,β) would have a base point at
  p₂. #4 and #7 excluded by hand (computer confirmation running).
- 07:54 UTC: computer confirmations: #4 UNIT over Q (124.6 s, 14 unknowns), #7 UNIT (174.2 s) with m9_hand.py
  (base-point Rabinowitsch included), agreeing with the hand argument. Pattern D (#3, #5, #6) reduced further
  (m9_patD.py): with f_c = t²s², s = u6 + u7 t, the row relation is a product of two combinations of S_a, S_b equal
  to (const)·t·s²; u7 = 0 would force deg S_a, S_b ≤ 1, i.e. a base point at p₂ = ∞ on lines a, b, which do not pass
  through Q (checked for all three); so u7 = 1 (scaling) and the factors are {κt, ν s²} or {κs, ν t s}
  (κν = 1, const as needed). #5: both subcases UNIT over Q (323 s, 186 s): excluded. #6, #3 running.
- 15:43 UTC: session restarted by the server (stopped ~07:55); background jobs were lost. State: all task items done except the pattern-D configurations #6 and #3 (m9_patD.py), which I rerun now; then the final summary.
- 16:13 UTC: pattern D finished (m9_patD.py, rerun after the restart): #6 subcases i, ii UNIT over Q (895 s, 844 s);
  #3 subcases i, ii UNIT over Q (747 s, 602 s). So all 9 configurations missing from G1C's list are excluded:
  #1, #2, #8, #9 (patterns A/B, m9_hand.py and cfg1/cfg2_reduced.py), #4, #7 (pattern C, by hand and m9_hand.py),
  #3, #5, #6 (pattern D, m9_patD.py). Tier D (one AI agent; hand reductions written above; sympy 1.14 Gröbner over Q;
  nobody has read it). Script hashes (sha256, first 12): my_bound a1fdec392d99, my_cert 4e7b33783ccc, my_configs
  5752dff3d205, my_conics 99b4a7fb26ca, diff5 8122caca1450, s1min 48fa665a3cd7, real153 1800f73b9f6c, m9_hand
  d6e29326dfca, m9_patD 3912e7ae5b1c, cfg1_reduced 348cbaa7d67c, cfg2_reduced cb08c82f51b7,
  configs_d5_missing9.json 432477965a10. All in /home/claude/refg1b_scratch/mine/.

## Final (16:15 UTC, 1 Dec 2026; written by an AI model, not read by a person; tier D throughout)

### Verdict on G1-B
**Holds given Miyaoka's Remark G** (PRIMS 44 (2008), as printed; its text is confirmed by three independent
page-reader extractions, but no person has read the printed page). No error found in G1-Z, G1-n, the three
inequalities, the certificate at d₀ = 154, the monotonicity in d or the lattice scan.

### Ranked findings
FATAL: none.

MUST FIX
M1 (G1-Q5, G1-S): the quintic case list has 48 D4-classes, not 39. `configs_d5all.py`'s `canon()` keys an odd point
by (label, odd lines) without its image point, so T1/D1 points at different special points of the same line collide
and 9 classes were dropped without being run. As written, G1-Q5 ("no genus-1 curve over a plane quintic") and
G1-S's "d ≥ 6" are not established by G1C. REFG1B closed the 9 classes (exact, over Q, sympy; hand reductions above),
so the statement G1-Q5 holds given Magma for G1C's 39 and my computations for the other 9. Fix: key the canonical
form by (label, image point, odd set); add the 9 (configs_d5_missing9.json) to the ledger; optionally confirm with
Magma (input generated, not sent: missing9_magma_NOT_SENT.m, one configuration per request). The same `canon()`
defect is in configs_d4.py but did not bite (independent enumeration: exactly G1C's 21).
M2 (G1-B0, the Remark-G-free fallback): `single_vs_orbit.py` allows a split preimage on Z "only if S1 = 0". Wrong:
the double cover of a component is unramified at branches with even intersection with E_x, which can occur with
S1 > 0 (even-multiplicity branches, e.g. type T1). Split components give d ≤ 2304 for every σ; correct statement:
d ≤ max(2304, B(σ)) for σ < 4 − 2√2; the S1 = 2..12 table entries (1153..1162) are unjustified (S1 = 1 is fine).
Does not affect G1-B.

SHOULD FIX
S1 (G1-B status): write "holds given Remark G" and keep "a person reads pp. 403–417" as the single open input.
What I checked: Thm 1.3 (i) is for X smooth projective of Kodaira dimension ≥ 0 and any (irreducible) curve, g the
geometric genus, real α ∈ [0,1]; no minimality, nefness or singularity hypothesis (minimal/nef only in (iii)).
Remark G verbatim (as extracted): "In the subsequent proof, we do not use the irreducibility of C. Theorem 1.3 (i)
stays true for reduced reducible curve C = ΣC_i if we define the genus g = g(C) by g(C) − 1 = Σ(g(C_i) − 1)." Proof
structure as extracted: blow up the singular points, log resolution with C̃ nonsingular, Zariski decomposition of
D_α = π*μ*K_X + E + F + G + αC into G-nef and G-negative parts with N_α supported on the exceptional curves only,
adjunction C² + CK − Σm_i(m_i − 1) = 2g − 2 (valid verbatim for reduced reducible C with Remark G's g);
irreducibility/connectedness appear nowhere in §§2–3 except the symbol list. Second source for (i): Ciliberto–
Roulleau arXiv:1406.7478 Thm 2.1 (irreducible curves only). Sanity checks of the reducible form: sharp on an
elliptic K3 with 24 I₁ fibres (n ≤ 24) and on I_n configurations; K3 with 16 disjoint (−2)-curves passes (bound 18).
G1C's use matches the hypotheses: Ṽ, Z, Z' are smooth projective of general type; the curves are the reduced
orbits D, D_Z = Ψ*Γ, D_Z' with exactly computed C², C·K and g − 1 = 0, r/2, r/2 (r ≤ N1, M increasing in r).
S2 (G1-Z): make the explicit equation w² = Π_P(z_{i_P} + √−1 z_{k_P})/z₀₀⁸ the primary proof (re-derived here by hand:
the divisor is 2(ΣR⁻ − 4R₀₀); at a node over P the own factor contributes one ruling, every other factor a unit or a
square of an even function, two progressions share ≤ 1 cell). K_Z = pull-back of K_V = π*O(3/2) is ample, so Z is
minimal of general type; K_Z² = 1152, c₂ = 768 (e(V) = 512 recomputed), χ = 160. The group-theoretic first proof
cites Randell from memory.
S3 (G1-E): rests on G1-B at S1 = 0, i.e. on Remark G (G1-B0 gives only d ≤ 2304 there). Ledger already says so.
NITS: §3.4(g) "E = t²(e₂ + e₃t)": in the Magma indexing E = t(e1t³ + e2t² + e3t + e4); conclusion right.
configs_d5all.py prints a stale message ("Magma runs used configs_d5all.json, without T1"); the transcript shows the
v2 list was run. configs_d4.py's "≥ 2 points of type T" filter is implied by Σt ≥ 10 (harmless).

### Verified without change
G1-n (projection formula on ψ: Ṽ → Bl₈ℙ²; ψ*F_P = 2ΣE_x from the degree-(4,4) invariants of G(4,2,2));
D² = 256d² − N2/2, D_Z² = 512d², D_Z'² = 512d² − N2, K·D = 384d / 768d / 768d + N1; S1 ≤ 3d, S2 ≥ S1²/8;
the three normalised inequalities; certificate at d₀ = 154 (exact maxima −2.09e−5, −4.04e−5, −1.05e−3); d-derivatives
−9c²/4d², 3c²(σ−6)/8d², −9c²/4d²; own lattice scan to d = 400: last survivor d = 152 (S1 = 173), D(S1) table identical;
real-σ survivors: d = 153 only σ ∈ [1.138067, 1.138071], none at 154. G1-Q(a), G1-Q(b), cubic/line parity, conics
(own exact recomputation: (0,3,6)×12, (0,4,8)×12, (1,4,7)×4). Degree-4 list complete (21); Magma generators' logic
sound (necessary conditions only, Rabinowitsch, rank saturation; the e1/e4 split for 32, 33, 35, 38 correct); every one
of the 39 v2 configurations has a "unit" verdict in the transcript. G1C's eta20_check.py and check_more.py re-run:
outputs identical except timings (reproducibility, not independence; the criterion itself is correct and complete).

### What a complete proof that the 16 centre curves are the only genus-1 curves needs
1. Degree bound G1-B (d ≤ 152): a person reads Remark G and Prop. 3.2/3.5, Lemma 3.3 of Miyaoka (2008) with a
   reducible C in mind; G1-Z (explicit equation), G1-n, the certificate (all re-verified here).
2. Round 17's rank-locus route (ref17.md): P1 the 9 exact (+,+) degree-24 tensors regular over Q (done twice);
   P2 G1Z-1 (rank ≤ 2 along the tangent lift); P3 for each line a characteristic-0 certificate that the rank locus over
   it lies over its ≤ 13 special points; P4 visibility through G1-B: 13·152 + 1 = 1977 rational lines of a pencil
   through a point O off the 13 special lines (9 cell lines, α = 0, α = ±β, β = 0). A curve Γ (not a special line)
   meets the special lines in ≤ 13d ≤ 1976 points, every pencil line meets Γ, two pencil lines meet only at O, and if
   O ∈ Γ then O is a non-special point of the rank locus on every pencil line; so some line sees a non-special point.
   (Alternative without G1-B: one elimination over Q(c₀) for the generic line, plus finitely many bad c₀.)
   P5 the 13 special lines classified; P6 an independent implementation of P3; P7 a person.
3. Not needed on this route: G1-Q4, G1-Q5, G1-E, G1-S (low-degree cross-checks). Cost of P3/P4: about 25–34 s per
   line for the mod-p gcd (REF17) plus exact vanishing-order bounds at ≤ 13 points: about 15–20 CPU-hours for 1977
   lines.

Files: report /home/claude/conductor/reports/refg1b.md; own scripts and outputs /home/claude/refg1b_scratch/mine/;
G1C copy /home/claude/refg1b_scratch/g1c_copy/; re-run outputs /home/claude/refg1b_scratch/rerun_eta20.txt,
rerun_check_more.txt.
