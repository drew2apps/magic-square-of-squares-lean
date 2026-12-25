> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report of rev_c4k, the separate hostile AI review (23 December 2026, 11:05–11:45 UTC) of Theorem C4 and Theorem 108-f^k on the twisted surfaces `W_k` (the research report `c4_and_108fk`), copied from the research reports folder (`reports/rev_c4k.md`; sha256 1dda099f162b3071…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/rev_c4k/](checks/rev_c4k/README.md). Its LEDGER wording is the text of the rows "Theorem C4 (surface W)" and "Theorem 108-f^k (surface W)" of `LEDGER.md` (section "The surface W, continued"), with its MUST 1 and SHOULD 1, 3, 4, 8, 10 applied word for word there, MUST 2 (the statement of Theorem 1(d)^k, cited) and SHOULD 2, 5 in its words, and SHOULD 6, 7, 9 listed in the row as not done; all its replacement texts are also, word for word, in the integrator's note at the head of `history/surface_w_2026-12-23/twists_c4/c4_and_108fk.md`. Its written proof of Theorem 1(d)^k (e = 1), MUST 2, is the proof that row cites. Tier D; not read by a person.

# Hostile review of C4K (Theorem C4 and Theorem 108-f^k)

Written with Claude (an AI model). Reviewer agent rev_c4k, 23 December 2026 (UTC). Tier D: AI-written review, own
PARI/python-flint code, not read by a person. Work folder `<workspace>/next/rev_c4k/`; everything else only
read; nothing sent or pushed. Author's code was run only for comparison (not at all, in the end: every check below is
own code (PARI for ellrank, ellheight, qfsolve, Hilbert symbols), except that `cert_rev.py` imports c0sym's bound
functions read-only, as the author's did).

## VERDICT (final, 11:45 UTC)

- **A, Theorem C4: HOLDS (tier D).** No FATAL. Two MUSTs (wording of a check that is weaker than described; the
  corollary's e-side step rests on "Theorem 1(d)^k", which has no written proof anywhere in the repository or the
  reports: proof supplied below, it holds). Every step (Lemma A1, the conics and tangent forms, the trivial places
  including 2, infinity, q | s1s2, q | N, q | R, q ∤ 2km with (k/q) = -1, small q, the local point x = 0 at p | k, the
  factor (2/p)_4 (s2/p)(R0/p), Jacobi reciprocity with (-1/k) = (2/k) = 1) was re-derived by hand and re-tested by
  independent code. The index convention is the one of Wang–Zhang (arXiv:2303.05058, §2.3: L_i tangent to the quadric
  without u_i, paired with d'_i) and is the only one of six that my own implementation finds alternating on full
  Selmer groups; with it my CT ranks reproduce PARI's bounds.
- **B, Theorem 108-f^k: HOLDS WITH GAPS (tier D; under (H'_k) and the tier-D inputs wildD reduction, B1 F2–F4,
  c0sym, NA-1..3, P2).** No FATAL, no MUST. No mathematical gap found; the gaps are (i) Chan (2.1) read only through a
  summarising fetch (by the author and by me), confirmed numerically on 1,920 points and 200 random fibres; (ii) P2
  transferred by matching hypotheses, not re-measured on W_k; (iii) the non-rational base point O = (1, N√k) is not
  discussed (harmless: the local functions do not depend on the base point, SHOULD 10). The k-free box, the threshold
  certificate, the height bound and rows of the table were re-derived independently and agree.
- **Prior art:** C4 is not covered by Wang 2016 (1511.03810), Wang–Zhang 2023 (2303.05058: curves x(x − a²)(x + b²)
  with a² + b² = c², twists by n whose primes are residues mod abc, minimal Sel of the base) or, by its abstract,
  Xu 2026 (2609.03238: n a product of primes ≡ 1 mod 8, pairwise residues). Not checked: the twisting framework of
  Smith (2016), Morgan–Paterson, Harpaz (Cassels–Tate pairing under quadratic twist), which is the natural home of
  "the pairing on the classes forced by Q(√k) depends on k alone"; keep "no novelty claimed".
- Nothing here excludes a magic square (both theorems close fibres individually; all fibres treated have r <= 40 or are
  random test fibres).

## A. Theorem C4

### Re-derivation (no error found)
- A1: at p | k, (s1s2/p) = μ^{(p−1)/2} = (−1)^{(p−1)/4} = 1, points (0, √(−s1s2), √(s1s2)) on C_A and
  (√(−s1s2), √(−2s1s2), 0) on C_B exist; q | s1s2 odd: k ≡ (s_j/N)² (q ∤ N); 2: k ∈ Q_2*²; ∞: k > 0; else unramified.
  K ∩ δ(E[2]) = 1: δ(T1) = (−1, −m, m), δ(T2) = (m, 2, 2m), δ(T3) = (−m, −2m, 2) and v_p(m) = 1 for p | k. Holds.
- Step (2): Q_1: k z2² − k z3² + 2m z0² = 0 ∋ (0:1:1), H1 = z2 − z3; Q_2: z1² − k z3² + m z0² = 0, H2 = mR0 z0 + R1 z1 − kR3 z3;
  facts on R (p | R1, p ∤ R0, R3² ≡ s1s2 R0², odd q | R0 ⇒ (k/q) = 1) hold.
- Step (3): H1 never vanishes on C̄_A (z2 = z3 forces m ≡ 0); H̄2 ≠ 0 (R primitive, q ∤ km) meets C̄_A in ≤ 2 points;
  Hasse gives > 4 points for q ≥ 11. q | N is a good prime (q ∤ s1s2), covered. Own exhaustive check (`smallq_rev.py`)
  for q = 3, 5, 7, 11, 13: a point with H1H2 ≠ 0 always exists (minimum 2, 2, 6, 10, 6 such points).
- Step (4): (√(s1s2)/p) = (−1)^{(p−1)/8}(s2/p), ((ι ± 1)/p) = (2/p)_4(−1)^{(p−1)/8}, (kU, k)_p = (U/p) = (R0/p). Holds;
  ι + δ ≢ 0 (else ι² ≡ 1), and the sign of z3 is chosen so that U is a unit (legitimate: both signs are points).
- Step (5): p ∤ s2 R0 for p | k; (s2/k) = (R0/k) = 1 by (−1/k) = (2/k) = 1 and (q/k) = (k/q) = 1 for odd q | s2R0.
  Parity of s1, s2 is not used anywhere (2 is trivial because k ≡ 1 mod 8).
- Corollary C4': if the product is −1 and dim Sel² = 4, Sel² = δ(E[2]) ⊕ K with the pairing non-degenerate on K, so
  E(Q)/2E(Q) = E[2] and rank 0; then Sha[2] ≅ (Z/2)² exactly (not just ⊇); w = +1 by Monsky's 2-parity. Holds.

### Independent computations (own code, `rct.py`)
1. **Convention** (`t_conv.py`): own Sel² (local images + F2 linear algebra) and own Cassels formula, all six matchings,
   on y² = x³ − n²x, n = 17, 41, 34, 65, 105, 1513: only the identity matching is alternating on the full Sel², and
   dim Sel² − 2 − rank(CT) = PARI's ellrank bound on all six (17: 4 − 2 − 2 = 0, PARI [0,0]; 1513: 6 − 2 − 2 = 2, PARI [2,2]).
2. **C4 at every place** (`c4test.py` → `c4test_big.out`, `c4test_huge.out`): random coprime s1 + is2 = unit·π·γ², all
   conjugate choices of π, |γ| ≤ 2000 (425 fibres) and |γ| ≤ 10⁵ (32 fibres), 17 k: primes 17, 41, 73, 97, 113, 137, 193,
   233, 257; 697 = 17·41, 1241 = 17·73, 8633 = 89·97; 50881, 67609, 170969 (three primes); 4528409 = 17·41·73·89 and
   32806273 = 41·73·97·113 (four primes). Pairing computed at ∞, 2, every prime of 2m, every prime of the tangent
   coefficients and every q < 20 with (k/q) = −1, each local factor at two different local points: **457/457 equal to
   ∏(2/p)_4; no non-trivial factor off p | k; local factors point-independent everywhere.** Full CT matrix on 68 fibres:
   own bound consistent with PARI's ellrank on 68/68.

### Findings
- **MUST 1 (the "formula 2,265/2,265" check is not what it says).** `c4check.py` calls `CT_pair(e, A, B, pk + sm, ...)`,
  i.e. it evaluates Cassels' formula only at p | k and q ∈ {3, 5, 7}; it assumes step (3) and checks steps (4)–(5) only.
  Replace in VERDICT item A and in "Checks (i)" by: "(i) the local factors at p | k and at q ∈ {3, 5, 7} (general code:
  local points by search, PARI Hilbert symbols) multiply to ∏(2/p)_4 on 2,265/2,265 fibre tests (this check assumes
  step (3)); at every place that can contribute (all primes of 2m and of the tangent forms, q < 3000 with (k/q) = −1) on
  9 fibres (`allq.py`) and, independently, on 457 random fibres of 17 k incl. two four-prime k (rev_c4k)".
- **MUST 2 (the e-side step).** "By wildD's e-side closure route ("Theorem 1(d)^k") ... I did not re-verify that route":
  the route is a one-clause entry of LEDGER row 483 ("Theorem 1(d)^k the same on W_k with core(dmk)"), checked by
  rev010_B only numerically (Lemma 3^k on 139,128 pairs). Insert this proof (rev_c4k; it holds):
  > **Theorem 1(d)^k (e = 1).** On W_k (N(π) = k, s1 + is2 = πτ²/g primitive) put Z1Z2(σ) = s1²π²σ⁴ − s2²π̄²σ̄⁴ (W's
  > s1²σ⁴ − s2²σ̄⁴ with σ² -> πσ², by wildD's twist lemma L_j^{W_k}(X) = πL_j(X')). If σ ∈ Q(i)* and Z1Z2(σ) = γ², γ ∈ Q(i)*,
  > then rank E_core(s1s2k)(Q) ≥ 1. *Proof.* Fix √k > 0, a root √π and √π̄ := √k/√π; U = √π σ, V = √π̄ σ̄ give a point
  > (U : V : γ) of D_1: y² = s1²U⁴ − s2²V⁴ with UV ≠ 0, and Lemma 1 maps it to Q = (x, y) ∈ E_{s1s2} with
  > x = s1²U²/V² = s1²πσ²/(π̄σ̄²) ∈ Q(i) and y = s1²γU/V³ ∈ (1/√k)Q(i) (U/V³ = (U²/V²)/(√k σσ̄)). So Q' = (kx, k²y/√k)
  > ∈ E_{s1s2k}(Q(i)). Torsion of E_{s1s2k}(Q(i)) has x ∈ {0, ±s1s2k} (Lemma 2; core ≠ 1 since v_p(s1s2k) = 1 at p | k).
  > kx = ±s1s2k means (πσ/σ̄)² = ±k s2/s1, so |k s1s2| ∈ Q*²; impossible (v_p = 1). So Q' has infinite order, and
  > rank E_{s1s2k}(Q(i)) = 2 rank E_core(s1s2k)(Q) (Lemma 4) ≥ 1. Z1Z2 ≠ 0 since norms would force s1⁴ = s2⁴. □
  > Hence rank E_core(s1s2k)(Q) = 0 ⇒ no σ ∈ Q(i)* (real or not) has e = 1 on F_τ: every class with e = 1 is empty.
- SHOULD 1. "and by nothing on K when it is +1": replace by "when it is +1 the pairing vanishes on K × K (elements of K
  may still pair non-trivially with other Selmer classes; e.g. k = 697: dim Sel² = 7, CT rank 4)". In C4', "(K then lies
  in the image of Sel⁴)" holds only because dim Sel² = 4 there: say so.
- SHOULD 2. C4': "Sha[2] ⊇ (Z/2)²" → "Sha[2] ≅ (Z/2)²".
- SHOULD 3. Replace "its index convention fixed numerically" by "its index convention as in Wang–Zhang, arXiv:2303.05058,
  §2.3 (the tangent form of the quadric not containing u_i pairs with d'_i); checked numerically (C4K, rev_c4k: the only
  alternating matching on full Selmer groups, and matching PARI)"; and cite Shukla–Stoll, arXiv:2302.01640, for
  "Cassels' pairing is the Cassels–Tate pairing".
- SHOULD 4. Prior art: add "the general theory of the Cassels–Tate pairing under quadratic twist (Smith 2016;
  Morgan–Paterson; Harpaz) was not checked and may contain C4 as a special case".

## B. Theorem 108-f^k

### Re-derivation
- Lemma B0: 2v'² = 2v²/π² = b² + a²(π̄/π)²(π/√k)⁴y⁴ = b² + a²y⁴; σ(y) = 1/y; (kN², 2√kNs1s2) ∈ E_ab and the twist sends it
  to P1 = (k²N², 2k²Ns1s2) ∈ E_{abk} (checked by hand). The "matching" argument is sound: if ψ(O) = cP1', φ2(G_f) = λP1'
  (mod torsion) and {c, c + λ, c + iλ, c + (1+i)λ} = {±1, ±i}, then N(λ) = 2 (N(λ) = 4 makes (1+i)λ of norm 8, not a
  difference of units), so λ = u(1 − i), c = −u, and μ = u(1 − i)β, N(β) = N(μ)/2. Holds.
- Scaling x = kX, y = k^{3/2}Y and the twist by c = (u² + 1)/2: commute with [i] and keep E[2]; x(μP + T) depends on M
  only through M² (induction on the addition law). Holds; every fibre is the specialisation at u = a/b ∉ {0, ±1}.
- P2 at 2: for every coprime pair with s1² + s2² = kN², k ≡ 1 mod 8, one of s1, s2 is odd and the other ≡ 0 mod 4
  (both odd gives kN² ≡ 2 mod 4; s2 ≡ 2 mod 4 gives 5 ≡ N² mod 8), so {v_2(a − b), v_2(a + b)} = {v − 1, 1}, v ≥ 4, for
  every W_k fibre whatever the normalisation of π; D_f depends on b² only, so b -> −b puts it in P2's form.
- NA-3 at p | k: its proof uses only p odd, p ∤ ab, p ≥ 5 (here ≥ 17); the valuation v enters only as |b_k − b'_k| =
  p^{−v} and annulus lengths (v/2) log p, no parity (and its p | ab case already had odd v on W). Holds.
- B3: Chan (2.1) applies (D' = core|abk| squarefree, x(P1) = k²N²/m² ≥ D', lowest terms, gcd(r, D') = k). PARI's
  ellheight equals Chan's normalisation ĥ = lim h(nP)/n² (checked: 0.88863 vs h(2⁶P)/4⁶ = 0.88858 on y² = x³ − 36x).

### Independent computations
1. **Box over Q(u)** (`boxu_rev.py` → `boxu_rev_145.out`, `.json`; PARI generic curve over Q(u) with exact Gaussian
   coefficients, own canonical set m ≥ n ≥ 0, m > 0, N(μ) < 145: 65 representatives, 260 cases, 515 s): identically real
   only μ = 1, T = O; R = O never; 189 numerators with rational roots exactly {±1}, 70 with none (PARI `nfroots`);
   max degree 292 (author: 292). Agrees with B5. (Author's 66 representatives include one more μ; harmless.)
2. **Threshold** (`cert_rev.py` → `cert_rev.log`; own threshold formula, c0sym's bound functions): T = 72.5, k ≥ 17,
   B2 = L + 2 log 2, three grids (400/300/600 offset 0; 523/377/811 offset 0.37; 1600/1200/2400 offset 0.5): min margins
   SR 490.6–491.1, G 260.7–261.0, LR 850.5–851.5; tails (c0sym's tail bounds) ≥ 3274. Agrees with B4.
3. **Heights** (`hcheck_rev.py`, `chan_rev.py`): ĥ(P1) − (L − 2 log 2) ≥ 1.046 and ĥ(P1) = 2ĥ(P1') on 200 random fibres
   (r ≤ 400, k = 17, 977, 1513, 67609, 4528409); Chan (2.1) as read: ĥ − h + log gcd(r, D) ∈ [−0.347, 0.347] ⊂
   [−2 log 2, (2/3) log 2] on 1,920 points with x ≥ D (D < 400); (2.9) margin ≥ 0.78.
4. **Table rows** (`rows_rev.py` → `rows_rev.out`; own fibre generator, own Sel², own (H'_k) index test): random
   subsets of k = 977 (40), 5233 (40), 67609 (40), 1513 (30): Sel² dim, C4 flag, e-side ellrank, (H'_k) agree on
   150/150 fibres (600/600 entries). Table recounted from the jsonl files: 377, 340, 354, 193, 256, 378 (matches).

### Findings
- SHOULD 10 (base point not rational). On W the base point O_f = (1, N) is rational; here O = (1, N√k) ∈ D_f(a, b)(F),
  and at places of a field K ⊇ F whose embedding sends √k to −√k the local term is computed with base point
  (1, −N√k). Add after Lemma B1: "The local functions g_v do not depend on the base point: a change of base point
  translates every Q_τ, translations fix the genus-1 point ζ (resp. the invariant form at ∞), so Δg_v is unchanged, and
  g_v is the unique τ1-odd solution (NONARCH (F1)–(F3); p2proof §1 and Lemma P2-0). So both embeddings of √k give the
  same g_v, and 8C0^f(c) ≤ Σ_v sup|g_v^(c)| holds as on W."
- SHOULD 5. Replace "(s1 odd, 4 | s2)" in Lemma B2 by the parity remark above (it holds for every fibre, independently of
  the choice of π up to units, after b -> −b).
- SHOULD 6. `cert_fk17.log` does not come from the current `cert_fk.py` (the log says "p2 allowance L + log 2" and has no
  "KMIN" field; the code prints both). Regenerate the log with the code as committed (my re-run with B2 = L + 2 log 2
  gives the same margins to 0.2).
- SHOULD 7. Chan (2.1): both the author and this review read it only through a summarising fetch of the arXiv PDF;
  numerical confirmation above. Before any tier C, read Lemma 2.2 and its proof in the published version
  (Trans. AMS 375 (2022) 6675–6700).
- SHOULD 8. B5: say that μ = 0 needs no box: R ∈ E'[2] has x ∈ {0, ±i abk/2}, never of norm (kb²/2)² (a² ≠ b²), and
  R = O means x(P) = 0. State the representative set (65 orbits of the dihedral group with N(μ) < 145 suffice).
- SHOULD 9. P2 is transferred by matching hypotheses only. Its proof was not re-read here; a one-fibre numerical check
  of the p = 2 value at the phantom points of W_k (as B1 did on W) would close the "parity-free/hypothesis-matching"
  doubt cheaply.

## LEDGER wording I would accept (tier D)

"**Theorem C4 (corner-law twists W_k: the forced Cassels–Tate pair).** Let k > 1 be squarefree with every prime factor
≡ 1 mod 8, and (s1, s2) coprime with s1² + s2² = kN². On E = E_core(s1s2k) the classes (1, k), (k, k) (of x, x − m,
m = s1s2k) lie in Sel²(E/Q), independent of the torsion image, and ⟨(1,k), (k,k)⟩_CT = ∏_{p|k}(2/p)₄. Hence if the
product is −1 and dim Sel² = 4, rank E(Q) = 0 and Sha(E)[2] ≅ (Z/2)², and by Theorem 1(d)^k (written proof in rev_c4k)
no point of W_k over that τ has e = 1. Inputs: Cassels, Second descents for elliptic curves (1998), the formula
⟨a,b⟩ = ∏_v∏_i (H_i(P_v), b_i)_v with the index convention of Wang–Zhang (arXiv:2303.05058, §2.3) (Cassels' pairing is
the Cassels–Tate pairing: Cassels 1998; Shukla–Stoll, arXiv:2302.01640); explicit tangent forms; the local point x = 0 at
p | k; Jacobi reciprocity; a finite check at q = 3, 5, 7. Checked: factor at p | k and the two Jacobi symbols on 2,265
fibre tests (15 k); the whole formula at every place on 9 fibres (C4K) and on 457 random fibres of 17 k, two with four
prime factors (rev_c4k); PARI rank 0 on 351/351 minimal-Selmer fibres with product −1, upper bound 2 on 225/225 with +1.
| D (AI-written proof resting on Cassels' formula; PARI) | `next/c4k/` (`ct.py`, `c4check.py`, `smallq.py`, `allq.py`);
review `next/rev_c4k/` | rev_c4k: holds (proof re-derived; independent implementation of the formula and of Sel²; wording
of the check corrected; Theorem 1(d)^k proof added) |"

"**Theorem 108-f^k (corner-law twists W_k, class f = 1).** Let k be squarefree with every prime factor ≡ 1 mod 8 and τ
primitive with E'_k(Q(i)) = Z[i]P1' + E'_k[2] (E'_k: y² = x³ + (abk/2)²x, P1' = (kb²/2, k²b²N/2); implies rank E'_k(Q) = 1).
Then the fibre of W_k over τ has no point of class f = 1. Inputs: wildD's reduction of class f = 1 to real points of E'_k;
an isomorphism over Q(i, √k) to Theorem 108-f's f-side at (a, b) with N' = N√k (B1's F1–F4; F1 by specialisation of
B1's identities in t; the local functions do not depend on the base point (1, ±N√k)); c0sym's
archimedean closed forms at ρ_f = min/max(|a|, |b|); NA-1..3 (p | k inside NA-3, odd valuation); Theorem P2 (one of
s1, s2 odd, the other ≡ 0 mod 4, v = 2 + v_2 of the even one); ĥ(P1') ≥ (1/2)log(kN²) − log 2 from Chan (2.1) with its
gcd term (read through a summary, confirmed numerically); the ball-arithmetic sweep with c_f^k = max((1+ρ²)/(2ρ²),
2(1+ρ²)/(1−ρ)², 17) (margin > 260 at T = 72.5); a k-free exact box over Q(u), u = a/b, N(μ) < 145 (only the four
phantom points ±P1', ±[i]P1' real; they do not lift). Per fibre r ≤ 40: the hypothesis holds on every rank-1 fibre
(k = 977: 220, 2753: 152, 1513: 194, 5233: 130, 617: 204, 67609: 214 of 662 each), and with the e-side class 1 closes on
377, 340, 354, 193, 256, 378 of 662. | D (AI-written transport of tier-D proofs; PARI exact algebra and ranks; ball
arithmetic reusing c0sym's code) | `next/c4k/` (`boxu_qt.py`, `boxk_qt.py`, `cert_fk.py`, `fibres_fk.py`, `perfib_c0.py`,
`union.py`); review `next/rev_c4k/` | rev_c4k: holds with gaps (box re-derived independently, 260 cases; threshold
re-certified on three own grids, min margin 260.7; heights and Chan's bounds confirmed numerically; 150 table fibres
rechecked; base-point sentence to add; P2 transfer by hypothesis matching, not re-measured; Chan read through a summary) |"

## Scripts (`<workspace>/next/rev_c4k/`; `python3 -I`; cypari2, python-flint)
| file | what |
|---|---|
| `rct.py` | own Sel² (local images, F2 algebra) and own Cassels formula (conics by qfsolve, local points by search, p-adic) |
| `t_conv.py` | six index conventions on full Sel² vs PARI |
| `c4test.py` → `c4test_big.out`, `c4test_huge.out` | C4 at every place on random fibres; full CT matrix vs PARI |
| `smallq_rev.py` | step (3) at q = 3..13, exhaustive |
| `boxu_rev.py` → `boxu_rev_145.out`, `boxu_rev_145.json` | k-free box over Q(u), N(μ) < 145 |
| `cert_rev.py` → `cert_rev.log` | threshold B4 on own grids |
| `hcheck_rev.py`, `chan_rev.py` | PARI vs Chan normalisation; B3 on random fibres; Chan (2.1), (2.9) on 1,920 points |
| `rows_rev.py` → `rows_rev.out` | table rows, random subsets of four k |

## Log
- 11:05 start; read c4_and_108fk, wildD, b1_108f, p2proof (statement), rev_108f (verdict), NA-3, LEDGER rows 483–486.
- 11:20 rct.py, convention test, height normalisation, B3 on random fibres.
- 11:25 c4test (457 fibres), smallq_rev, own certificate on three grids, rows (k = 977, 5233), Chan numeric test.
- 11:29 own Q(u) box done (515 s); rows k = 67609, 1513 done; table recounted.
- 11:45 report final; nothing left running.
