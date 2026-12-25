Written with Claude (an AI model) for this project.

> **Integrator's note (conductor of integration INT095, 24 December 2026).** This is the report of REV3, a separate AI
> review (not peer review) of the folder `experiments/centre_primes/nine_three_primes_squarefree/` as it stood at the
> integration commit `2d3bb1a`. REV3 re-implemented every test from the note `THREE_PRIMES_SQUAREFREE.md` alone, with its
> own programs, before opening the folder's checker. The report is unedited except that machine paths are replaced by
> `<workspace>/` (sha256 of the original: `f8525d68bc37193f193c14d8e1fdc19bfc9a981d79ff49e2a44e1c3b6716d032`). Its line numbers and quoted "old" texts refer to
> that commit. Verdict: no finding graded fatal; 3 MUST (F7, F11, F12), 8 SHOULD, 6 NIT. **Applied** to the note and the
> README: every finding; F1 to F3, F5 to F12 and F4 word for word, F13, F14, F15 and F17 with the changes that section 10
> of the note states (F15: its per-orbit result for the class (1,1,2,2) is reported as the reviewer's, because the
> folder's checker does not redo it). **Not done by this review**, as it says itself: the non-degenerate branch of the 8
> orbits of the class (2,2,1,1) and the transfer of Lemma X; the Cremona labels; the hypotheses of the Lean theorem
> against the file (the conductor read `MagicSquareOfSquares/NineTwoPrimesFinal.lean`, `centre_of_magic_square_three`:
> nine distinct positive squares, no condition on a cofactor). Its programs: `reviews/checks/rev3/` (8 of 16; the
> others are small variants named in the report).

# REV3: hostile review of experiments/centre_primes/nine_three_primes_squarefree/ (INT095)

Start: 2026-12-24 20:05:21 UTC (date -u). Hard stop: 21:20 UTC.
Read only: THREE_PRIMES_SQUAREFREE.md, README.md, data/*. Own programs in work/REV3/ (cloud workspace,
<workspace>/work/REV3/). Exact arithmetic (Python ints/Fractions, sympy) unless labelled.

## Task 1. Dictionary (2.1-2.3): HOLDS (one wording error)

Program `work/REV3/t1.py` (own; 0.03 s). For 10 values of M (M0 = 1: 5·13·17, 5·13·29, 13·17·29, 5·17·37;
M0 = 2, 3, 4, 6, 18, 21 times a product of three primes 1 mod 4) brute-force C(M) = {n>0: M²±n squares} (loop over
x < M) equals the 13 values |Im α²| with α = M0·∏π^(1+k)π̄^(1−k): 10/10 equal, |C(M)| = 13 in 10/10,
k -> n two-to-one exactly on ±k (10/10), C(M0·m) = M0²·C(m) in 10/10.
Proof of injectivity (mine, for the general claim): Im Z = ±Im Z' with |Z|=|Z'|=1 means Z' ∈ {Z, −1/Z, 1/Z, −Z};
∏u_j^(m_j) = ±1 with m ≠ 0 is impossible by unique factorisation, and = −1 with m = 0 is impossible. Correct.

Row-lemma valuation, exact, 300 random (k, three primes < 400): v_πj(Z − 1/Z) = −2 in 595/595 cases with |k_j| = 1,
but for k_j = 0 it is 0 (258), 1 (10), 2 (1): **the sentence "the valuation of Z − 1/Z is −2|k_j|" is false for
k_j = 0** (it is ≥ 0). The conclusion is unaffected (the argument only needs: −2 when k_j ≠ 0, ≥ 0 when k_j = 0;
coefficient 2 in 2n1 = n3+n4 is a unit since p_j odd; then in each of the four triples of columns the number of
non-zero entries is not 1, hence a non-zero row has at most one zero). Finding F1 (NIT).

## Task 2. Enumeration (2.4, 2.5): HOLDS

Programs `work/REV3/t2.py`, `t2b.py` (own; 25 s + 1 s). From the definitions only (rows in {−1,0,1}⁴ non-zero with
at most one zero; columns non-zero, pairwise different up to sign; group = row signs × row permutations × <s,t>,
|<s,t>| = 8 on columns): **48 rows, 67,968 matrices, 384 orbits, 356 of rank 3 and 28 of rank 2; 177 supports, 6 of
rank 2; 177·4!·2⁴ = 67,968.** Without the row lemma: 80 rows, 273,408 matrices, 1,480 orbits (1,480 − 384 = 1,096). All
equal to the note.
Comparison with `data/orbits_356.json`: each of the 356 entries lies in exactly one of my 356 rank-3 orbits, 356/356
orbits hit, 0 duplicates. Classes: my reading of 2.5 = close (μ, +1) under s: μ↦(μ2,μ1,μ3,−μ4), t: μ↦(μ1,−μ2,μ4,μ3),
μ↦−μ, and flip_a: μ_a↦−μ_a with c ↦ c·(−1)^(μ_a); take the lexicographically least non-negative μ and the set of c
attached to it (data coset 0 = both). **39 classes; μ and coset agree with the data on 356/356.** Link sizes in the data:
202/74/54/26; per class, the link-1 counts 44, 44, 18+12, 18+9, 12, 9, 18, 2, 8, 8 equal the table of section 3.

Symmetries (my argument): row sign = choosing π̄_j instead of π_j (u_j ↦ 1/u_j), row permutation = relabelling: both
re-describe the same square, so they map solution sets onto each other for the same primes. s (a↔b) sends
(Y1,Y2,Y3,Y4) ↦ (Y2,Y1,Y3,−Y4); E1 is fixed and E2 becomes −E2; −Y4 = Im(1/Z4) is column 4 negated. t (b ↦ −b) sends
(Y1,Y2,Y3,Y4) ↦ (Y1,−Y2,Y4,Y3) and swaps E1 and E2. Both correct. The 45° map (a,b) ↦ (a+b, a−b) doubles the new
n3', n4' to 2n1, 2n2 and so needs 2n1, 2n2 ∈ C(M): it is not a symmetry of the system; correct, and harmless since
it is not used. One gap of wording: the note never says that column sign flips are *not* in the group (they are
not symmetries); the counts only come out with that reading (finding F2, NIT).

## Task 3. Rank 2 (2.6): HOLDS (the stated argument is weaker than what is true)

`work/REV3/t3.py`: for each of the 28 rank-2 orbit representatives I searched all 4!·2⁴ signed orderings of the
vectors (1,1),(1,−1),(1,0),(0,1) as columns of C and solved B from the (1,0),(0,1) columns: **K = B·C with B
integral for 28/28**; 144 distinct signed arrangements C occur.
`work/REV3/t3b.py` (sympy Gröbner, grevlex, 2.9 s): for every one of the 144 arrangements, the ideal of
{E1, E2, c1²+s1²−1, c2²+s2²−1, w·∏Y_a·∏_(a<b)(Y_a²−Y_b²) − 1} in ℚ[w,c1,s1,c2,s2] is (1): **no complex, hence no
real, pair of points of the circle gives four non-zero steps of pairwise different absolute value: 144/144.**
Controls (`t3c.py`): with E2 dropped (steps non-zero) the ideal is proper in 72/144 (the method does find solutions);
with E1, E2 and only "steps non-zero" (equal steps allowed) the ideal is (1) in 144/144. So in fact **every
arrangement already forces a zero step**; the note's "the case of the corners sin(t±f) forces two equal steps" is
true but weaker (by hand: sin(x+y)+sin(x−y) = 2 sin x cos y = ±sin x and 2 cos x sin y = ±sin y give cos x, cos y ∈
{±1/2}, and then one of sin(x±y) is 0). Finding F3 (NIT, optional sharpening).

Zero rows: a zero row j means k_j = 0 in all four α_a, so p_j | α_a, p_j | x_a, y_a, so p_j divides all nine roots
x_a ± y_a and M; dividing the square by p_j² leaves a magic square of nine distinct positive squares (no entry is 0:
M² − n = 0 would need 2M² square) with centre root M/p_j having two primes ≡ 1 mod 4 (or one, with two zero rows; three
zero rows give a zero column, excluded). The Lean row (LEDGER.md line 58, read for this purpose only; outside the folder):
`centre_three_split`, three distinct primes ≡ 1 (mod 4) divide e, "No primitivity is assumed". **The reduction is
correct.** I did not open the Lean file to check that `OpenStatement` allows every M0 (the LEDGER says the
hypotheses carry no cofactor condition; a person should confirm against `NineTwoPrimesFinal.lean:228`).

## Task 4. Links 2, 3, 4 (sections 4-6): HOLDS (wording gaps only)

### 4(a) Re-derivations (mine, from the prose)
- **Lemma I.** Write Z_x = u_j^(ε_x)R_x. Then u_j(Z_x − 1/Z_x) = u_j²R_x − 1/R_x ≡ −1/R_x (ε=+1), = R_x − u_j²/R_x ≡ R_x
  (ε=−1), both mod π_j⁴, and ≡ 0 mod π_j² (ε=0, since v_πj(u_j)=2 and R−1/R is π_j-integral). So f(ε,R) = −εR^(−ε),
  and λ_a f_a + λ_b f_b ≡ 0 mod π_j² gives R_a^(−ε_a)R_b^(ε_b) ≡ −(λ_aε_a)(λ_bε_b): exactly the stated m_i and s.
  It holds mod π_j² for every certificate, so "level 1" certificates are a fortiori sound. Conjugating gives the same
  binomial mod π̄_j² (s = ±1 is its own inverse). Correct. Needs: p_j odd (coefficient 2 of the derived relations is
  never used here, but π_j^l | integer ⇒ p_j^l | integer for l ≤ 2 uses π_j ≠ π̄_j, true for p_j ≡ 1 mod 4).
- **Lemma C (combinations).** All terms are π_j-units, so products of congruences mod π_j^l are congruences: correct.
- **Lemmas Z, Z′.** B²/B̄² ≡ s ⇒ π_j^l | B² − sB̄². s=+1: = 4i·ReB·ImB; s=−1: = 2(ReB−ImB)(ReB+ImB);
  (iii): C⁴ − C̄⁴ = 8i·ReC·ImC·(ReC−ImC)(ReC+ImC). A rational prime dividing B would divide some β_i together with
  its conjugate (impossible: B contains one Gaussian prime above each p_i, and no 1+i, no inert prime), so
  gcd(ReB, ImB) = 1; N(B) odd makes ReB+ImB odd, so gcd(ReB−ImB, ReB+ImB) = 1; none is 0 (ReB=0 or ReB=±ImB would
  put a rational integer > 1 or 1+i in B). p_j odd ⇒ p_j^l divides one factor, and each factor is < |B| resp.
  ≤ √2|B| (equality excluded since the other factor ≠ 0). Correct, strict as stated. **Distinctness of the primes is
  used** (β_i for different i are non-associate), as the note says.
- **Certificate test.** Inequalities l·L_j − Σc_iL_i ≤ a_k·log 2 (strict when a_k = 0); with w = Σy_kv_k ≥ 0 and
  L_i ≥ log 5, (Σw)·log 5 ≤ w·L ≤ (Σy_ka_k)·log 2; "5^W > 2^A" is a contradiction (the strict case W = A = 0 is
  refused, conservatively). Correct.
- **Lemma H.** E1 + E2: 2Y1 − Y3 − Y4 = 0; times 2i·u_j: −ε_dR_d^(−ε_d) ≡ −2ε_1R_1^(−ε_1) mod π_j², i.e.
  R_1^(−ε_1)R_d^(ε_d) ≡ ε_1ε_d/2: as stated (the zero at c is an edge, the row has no other zero, so ε_1ε_d ≠ 0).
  Conjugate constant 2t: correct. p_j ≡ 1 (mod 8): n_x ≡ (x_x+y_x)² mod p_j since p_j | M, and p_j ∤ n_1, n_d,
  so 2 = n_d/n_1 is a square mod p_j: correct (it makes link 3 empty for p_j ≡ 5 mod 8, e.g. p_j = 5, 13, 29; not used).
- **Bound of link 3.** π_j² | G = 2B² − t''B̄² (B̄ is a π_j-unit since the primes are distinct); N(G) = 4N(B)² −
  2t(B⁴+B̄⁴) + N(B)² = 5N(B)² − 4t·Re(B⁴); |Re B⁴| < N(B)² strictly (B⁴ real would make B/B̄ a unit, impossible for
  primitive B of norm > 1); p_j² | N(G) ≠ 0 gives p_j < 3N(B). Correct. **Wording:** B is "built from m''" in the
  sense of Lemma Z (β_i^|m''_i|), so the bound reads p_j < 3·∏p_i^|m''_i| = 3N(B) — consistent.
  The certificate accepts ±(m'+kb): −m'' is a half relation at π̄_j (constant 2t), with the same norm bound; fine,
  but the note should say so (finding F5).
- **Lemma R.** b_i(−κ) = conj b_i(κ), so V_a = conj(W_a) for ε_a = +1 and the term (−λ_a)(c_j⁴V_a − π_j⁴V̄_a) equals λ_a(w_a − w̄_a); ε_a = −1 likewise (V_a = W_a);
  ε_a = 0 gives λ_ap_j²(W − W̄). Exact identity, correct. (a): R = c_j⁴Φ is real, divisible by π_j⁴ and π̄_j⁴, so by
  p_j⁴, so Φ = tπ_j⁴. (b): π_j² | c_j⁴Φ ⇒ π_j² | Φ. b_i(κ) = p_i²u_i^κ gives Φ_r = Q²F_r(u_i1,u_i2). Correct.
- **Lemma E.** The u's are π_j-units, so any ℤ[X,Y] identity specialises; correct (needs A, B with non-negative
  exponents: they are polynomials in the data).
- **Lemma V.** G = c_i^(2d)g(u_i) is a Gaussian integer, π_j^e | G, |G| ≤ S·p_i^d, N(G) ≥ p_j^e if G ≠ 0. G ≡ γ_0c_i^(2d)
  mod π_i², so G = 0 forces p_i² | γ_0 (and, mod π̄_i², p_i² | γ_d): non-vanishing if |γ_0| < 25 or |γ_d| < 25. Correct.
  The parenthesis "(else p_i² | γ_0)" is garbled (finding F6).
- **Lemma B.** Re(π_i⁴) = (x²−y²−2xy)(x²−y²+2xy), Im-part factorisation xy(x−y)(x+y): coprime non-zero factors, each
  ≤ √2·p_i resp. ≤ √(2p_i): p_j⁴ ≤ 2p_i², p_j⁴ ≤ 2p_i. Correct.
- **Lemma C (cycle).** p^(ac) ≤ C1^c q^(bc) ≤ C1^c (C2p^d)^b. Correct. **Two different lemmas are called "Lemma C"**
  (sections 4 and 6) (finding F4).
- **Lemma S.** I could re-derive the bound 90 only by an argument the note does not write: from (B), H = απ_j⁴ + βc_j⁴
  = π_i²γ with N(γ) = N(H)/p_i² ≤ (|α|+|β|)²p_j⁴/p_i² ≤ 2(|α|+|β|)² = 18 by Lemma B applied to (A); substituting
  π_i⁴ = H²/γ² into (A) gives π_j² | α²γ² + β²γ̄² ≠ 0 (|α| ≠ |β|), of absolute value ≤ (α²+β²)·18 = 90, so p_j ≤ 90;
  and p_i² ≤ N(H) ≤ 9p_j⁴. This gives exactly the note's constants, so I believe it is the authors' argument, but
  **the note states Lemma S without any proof step** (finding F7, MUST).

### 4(b) Identities on random data (`work/REV3/t4b.py`, 0.8 s)
Lemma R identity, all 3 rows × 2 relations of 60 random orbit representatives, random primes < 2000 and random
choice of conjugate: 360/360 exact. N(G) = 5N(B)² − 4t·Re(B⁴) and N(B)² < N(G) < 9N(B)²: 2000/2000.

### 4(c) Certificates (`work/REV3/t4.py`, own implementation, 0.65 s)
Base binomials, half relations and F1, F2 are derived from K by my reading of the formulas; lattice membership is
solved exactly (no box), the level of link 4 is recomputed as min(e_r) over the relations with non-zero multiplier;
link-4 inequalities are accepted only if equal to Lemma V's (e/2, d, S) or Lemma B's (4,1,2)/(4,2,2).
**Accepted: link 2 74/74, link 3 54/54, link 4 26/26** (24 cycles: bounds on p = 1, 2 or 10, 0 surviving pairs in
24/24; Lemma S: 2/2, 17,292 pairs tested for each of (α,β) = (2,1), (1,2), 0 satisfying (A) and (B); (A) alone holds
for 16 pairs, (B) alone for 0). All identity fields have D = 1. Each certificate lies in exactly one orbit, carrying the
same link label, and covers the 74/54/26 orbits labelled 2/3/4 exactly (`t4b.py`).
My F1, F2 equal the stored F1, F2 for all 52 relations (the checker refuses otherwise).

### 4(d) Mutations (each one switch of `t4.py`; accepted counts link2/link3/link4, base 74/54/26)
| mutation | accepted |
|---|---|
| sign s of Lemma I flipped | 16 / 11 / 26 |
| L_i ≥ log 4 instead of log 5 | 74 / 46 / 26 |
| every link-2 certificate at level 1 | 64 / 54 / 26 (exactly the 10 Z′ certificates fall) |
| half relation without the binomial shift (k = 0 only) | 74 / 18 / 26 |
| link-4 level always 2 | 74 / 54 / 2 (only the 2 Lemma-S orbits survive, which need level 2 only) |
| constant 3 of link 3 replaced by 9 | 74 / 46 / 26 |
| Lemma S condition (A) replaced by u_i² ≡ +1 | 74 / 54 / 26 (no teeth: (B) alone already fails on all 17,292 pairs) |
| Z′ form forced on every s=+1 binomial; √2 dropped | 74 / 54 / 26 (lenient mutations, expected no change) |
So the link-2 certificates do not need L ≥ log 5 at all (they survive log 4); link 3 and 4 are tight against
plausible errors. The Lemma-S finite check rests on (B) alone in its range.

## Task 5. Link 1 (section 3): HOLDS WITH GAPS

### 5(a) Curves (`work/REV3/t5.py`, cypari2 / PARI, 1.3 s)
For each of the nine models: Jacobian from the quartic invariants (I = 12ae − 3bd + c², J = 72ace + 9bcd − 27ad² −
27b²e − 2c³; y² = x³ − 27Ix − 27J), compared with the stated curve by `ellminimalmodel`: **9/9 equal**. Conductors
(`ellglobalred`) 48, 48, 80, 32, 56, 80, 80, 528, 11: as stated. `ellrank` bounds [0,0] for 9/9; `elltors` 4,4,4,4,4,4,4,2,5:
as stated. Rational points of naive height ≤ 60 on each model (affine + points at infinity): 2+2, 2+2, 2+2, 2+2,
2+2 (t = 0 only), 4+0 (k = 0, 1, 1/6 twice), 2+2 (k = 0, 1), 1+1 (k = 1), 3+2 (s = −2, 2 twice): **every count equals
the torsion order**, consistent with rank 0. Cremona labels: not checked (no elldata, no network used); the
conductor-56 label remains undetermined. Side remark: four of the five quartics factor over ℚ, e.g. t⁴ − 6t² + 1 =
(t²−2t−1)(t²+2t−1); harmless (still four distinct roots).

### 5(b) Identities (`t5b.py`)
Lemma T: P² + Q² − R² = (λ_b + σλ_c)² − (4σλ_bλ_c + λ_a²)s² after cos²A = 1 − s²: true for σ = ±1 (as a polynomial in
λ, s; and in the 250 cases λ ∈ {−2..2}³, σ = ±1: 250/250). It is false as a polynomial in a symbolic σ (needs σ² = 1;
trivial). Derivation re-done: Y_c = sin 2A cos B + σ cos 2A sin B. The five quartic substitutions and
1 − s² = ((1−t²)/(1+t²))²: 6/6. Lemma X: P12(t) = t⁶h(t² + 1/t²) and s + 2 = (t + 1/t)²: 2/2. K~ of (1,1,2,2) and of
(2,2,1,1): K~μ = 0 and gcd of the 3×3 minors = 1 (index 1): 2/2. Lemma X's logic re-derived: a rational Z on
{Z^μ = 1} has v_j = Z^(m_j) with K~m_j = e_j, so m_j ∉ ℤμ, and for an actual K, Z^m = ±∏u^(Km) is a root of unity only
if Km = 0: sound.

### 5(c) Per-orbit re-derivation (the three items the authors' checker does not do)
- **Three-term monomial, per orbit (`t5c.py`, `t5d.py`).** For each link-1 orbit with a zero in its own μ (184), I
  computed μ from K, the linear relation avoiding the zero index, wrote Z_c = Z_a^(2ε)Z_b^δ, and derived D(s) by Lemma T.
  Exponent-2 classes: **96/96 orbits give the table's condition for their class** (up to a rational square factor:
  3s², 4 − 5s², 0, 1 − 2s², 1 + 7s²). (0,2,1,1) coset −1 (D ≡ 0): Gröbner shows that three non-zero pairwise different
  steps are impossible even over ℂ: 12/12. (1,1,0,1): the three-term relation with unit coefficients forces a zero
  step over ℂ (Gröbner): 44/44. (0,1,1,1): 44/44 reduce to 2·ImA = ±ImB, 2·ReB = ±ReA (zero at n1; 32 orbits) or
  2·ReA = ±ReB, 2·ImB = ±ImA (zero at n2; 12 orbits); all four give {1 − s², 1 − 4s²} or {1 − s², 4 − s²}, the two
  models of 48a1. **The note's sentence "with A² = Z3Z4, B² = Z3/Z4: 2 Re A = ± Re B or 2 Im B = ± Im A" is true only for
  the representatives with the zero at n2 (μ = (1,0,1,1)); for μ = (0,1,1,1) itself, as the class is named, the
  equations are 2 Im A = ± Im B or 2 Re B = ± Re A** (finding F8, SHOULD; conclusion unaffected).
- **Full-row classes, per orbit (`t5e.py`, `t5f.py`).** G = Im(V1·conj V2) at every full row, with small unimodular
  changes of the two remaining blocks to find a single-frequency block. (1,1,1,1): 2/2 orbits give 32k² − 8k + 1 (or its
  mirror 32k² − 56k + 25) and −16k² + 16k + 1, as stated (and a third form 4(5k² − 5k + 1) not used). **(1,1,2,2): 8/8
  orbits give D = 16k² − 15k + 3 directly, per orbit**, so this class does not need Lemma X at all (the curve
  (1−k)(16k²−15k+3) = □ has rank 0 and the points k = 1, ∞). (2,2,1,1): D = 4k² in 8/8 orbits (a square identically),
  so Lemma D gives nothing and the branch analysis is needed.
- **Branch analysis of (2,2,1,1) (`t5g.py`–`t5i.py`).** Per orbit, G = 0 in the rational parameters σ, τ of the two
  blocks (row 1 eliminated) factors into components. Components that are a constant block (σ ∈ {0, ±1} or τ = 0, i.e.
  a block 1, −1, ±i): orbits 253, 257, 258, 259. Rational components of 252 and 256: on them Y1 = 0 identically (and
  |Y2| = |Y3| = |Y4|): degenerate, matching "one branch has Im Z = 0". **The remaining (non-linear) component of every
  one of the 8 orbits — the branch that leads to P12 — I did not re-derive**, nor the transfer automorphisms of
  Lemma X. So for (2,2,1,1) my check is: P12 identity, the conductor-11 curve and its 5 points, K~ in the class with
  index 1, and the degenerate branches of 6 of 8 orbits.

**Re-derived by me: 184 orbits with a zero exponent (each by its own μ), 2 of (1,1,1,1), 8 of (1,1,2,2) (per orbit,
without Lemma X): 194 of 202. Not re-derived: the 8 orbits of (2,2,1,1) (their non-degenerate branch).** The ranks are
PARI's (`ellrank` 2-descent upper bound 0), quoted, as the note says.

## Comparison with the authors' checker (run once, after all of the above was written)
`python3 -I experiments/centre_primes/nine_three_primes_squarefree/check_all.py` at 20:23 UTC: exit 0, 7.0 s (README
says "about 6 s"), output byte-identical to the committed `check_all.txt`, "ALL CHECKS PASS". Every count it prints
equals mine: 48 / 67,968 / 384 / 356 / 28 / 39 / 177 / 6; links 202/74/54/26; certificates 74/74, 54/54, 26/26;
17,292 + 17,292 pairs, 0 passing; link-1 per-condition counts 44, 12, 30, 18, 27, 9 ("4 − 8s²" = 4·(1 − 2s²)), 44, 2,
8, 8. My first attempt to time it with /usr/bin/time failed (binary absent, exit 127) and did not run the program;
the run above is the only run.

## Task 6. Wording

- Section 1 states the result as a bare "**Statement.**" and README says "**What the folder shows.**". The tier line
  is present, but a reader skimming will take it as established. (F9)
- Section 1: "this gives: the centre root has at least four prime factors" — the consequence of a tier-A and a tier-D
  result is tier D; say so. The logic itself is correct (≥ 3 distinct by Lean; not exactly three with exponents 1 by
  this note; so ≥ 4 distinct or 3 distinct with an exponent ≥ 2). (F10)
- Line 11-12: "every step after link 1 is an exact certificate that one program re-derives from the matrix K alone"
  claims more than the support: the certificates are exact, but each rests on a written lemma (I, Z, Z′, H, R, E, V, B,
  C, S) that no program checks; Lemma S has no written proof at all. (F11)
- Section 8: "**the statement and a proof are his.**" and "Two routes, same verdict on every orbit." — "a proof" for an
  AI-generated unrefereed note, and "same verdict on every orbit" when PRIOR3 followed his argument on 80 of the 356
  orbits only (and one lemma "not testable"). (F12)
- Section 8: "Link 4 (elimination at a row without a zero) was not found in the notes read, as such" — reads as a
  novelty hint; rule 4 wants "not found in the sources searched" with the sources named. (F13)
- Sections 2.3, 3, 4: the bracketed "[rev_… applied:]" quotations of review remarks (with counts 154, 172, "step 3",
  "section 2.1" that refer to documents not in this folder) are process text in a public note and are unintelligible
  without the reviews; COMMON_RULES rule 6 ("no agent chatter"). (F14)
- No "proved", "verified", "first", "new" found (grep). "holds" occurs only in mathematical sense.

## Findings (numbered; file = THREE_PRIMES_SQUAREFREE.md unless stated)

**FATAL: none.** Nothing I tested fails.

**F7 (MUST).** Lemma S is stated with no proof step; I could reconstruct the constant 90 only with an argument not in
the note. Old: "`{|α|, |β|} = {1, 2}`, then `p_j ≤ 2(α² + β²)(|α| + |β|)² = 90` and `p_i ≤ 3p_j²`; the finite check"
New: "`{|α|, |β|} = {1, 2}`, then `p_j ≤ 2(α² + β²)(|α| + |β|)² = 90` and `p_i ≤ 3p_j²`. *Proof.* Put
`H = απ_j⁴ + βc_j⁴ ≠ 0` (`|α| ≠ |β|`); by (B) `H = π_i²γ`, and `p_i² ≤ N(H) ≤ (|α|+|β|)²p_j⁴` gives `p_i ≤ 3p_j²`. By (A)
and Lemma B, `p_j⁴ ≤ 2p_i²`, so `N(γ) = N(H)/p_i² ≤ 2(|α|+|β|)² = 18`. Substituting `π_i⁴ = H²/γ²` in (A) and reducing
`H ≡ βc_j⁴`, `conj H ≡ αc_j⁴` modulo `π_j²` gives `π_j² | α²γ² + β²conj(γ)²`, which is non-zero (`|α| ≠ |β|`) and of
absolute value at most `(α² + β²)N(γ) ≤ 90`; hence `p_j ≤ 90`. The finite check"
(Have the authors confirm this is their argument.)

**F11 (MUST).** Line 11-12. Old: "in which every
step after link 1 is an exact certificate that one program (`check_all.py`) re-derives from the matrix `K` alone."
New: "in which every step after link 1 is an exact certificate, re-derived from the matrix `K` alone by one program
(`check_all.py`); each certificate rests on a written lemma of sections 4 to 6, which no program checks."

**F12 (MUST).** Section 8. Old: "**the statement and a proof are his.**" New: "**the statement and a written argument
for it are his** (AI-generated, unrefereed)." Old: "Two
routes, same verdict on every orbit." New: "Both routes exclude every orbit; PRIOR3 followed his argument on the 80
orbits of links 3 and 4 only."

**F9 (SHOULD).** Old (section 1): "**Statement.** There is no" New: "**Statement (tier D; not proved in the sense of
this repository's tiers A to C).** There is no". README.md, old: "**What the folder shows.** There is no" New:
"**What the folder claims (tier D).** There is no".

**F10 (SHOULD).** Old: "the centre root, all exponents), this gives: the centre root" New: "the centre root, all
exponents), this gives, at tier D: the centre root".

**F13 (SHOULD).** Old: "Link 4 (elimination at a row without a zero) was not found
in the notes read, as such;" New: "Link 4 (elimination at a row without a zero) was not found, in this form, in the
files of Schwarz's archive read by PRIOR3 (listed in `docs/NOVELTY.md`);".

**F14 (SHOULD).** Remove the bracketed review quotations from sections 2.3, 3 and 4 (for example
"`[rev_sq remark 1, applied:]` "'A combination reading 1 = -1 ... does not occur' is true on the 154 open orbits. On
PATTERN's closed orbits it occurs 15 times; the count 172 includes them."") and keep only the mathematical content
in the note's own words; the record of which remark went where belongs in section 10 or in the reviews.

**F8 (SHOULD).** Table row (0,1,1,1). Old: "with `A² = Z3 Z4`, `B² = Z3/Z4`: `2 Re A = ± Re B` or `2 Im B = ± Im A`"
New: "with `A² = Z3 Z4`, `B² = Z3/Z4`: for μ = (0,1,1,1), `2 Im A = ± Im B` or `2 Re B = ± Re A`; for its image
(1,0,1,1), `2 Re A = ± Re B` or `2 Im B = ± Im A`" (checked per orbit: 32 and 12 orbits).

**F15 (SHOULD).** Section 3, Lemma D. Old: "For
(1,1,1,1) orbit by orbit, and for (1,1,2,2) at class level, `D` is the quadratic" New: "For (1,1,1,1) and (1,1,2,2)
orbit by orbit (for (1,1,2,2) after a unimodular change of the two remaining blocks, so Lemma X is not needed there),
`D` is the quadratic" — only if the authors adopt the per-orbit check (`work/REV3/t5f.py` gives 16k² − 15k + 3 for 8/8).

**F5 (SHOULD).** Section 5, after "checks that the stated half relation equals `±(m' + k b)`": add "(the sign − is the
same relation at `conj(π_j)`, with constant `2t''`; the bound depends only on `|m''|`)".

**F4 (SHOULD).** Two lemmas are named C. Old (section 6): "**Lemma C (two-prime cycle).**" New: "**Lemma Y (two-prime
cycle).**", and "the cycle lemma" / "Lemmas R, E, V, B, C, S" in sections 6 and 7(f) → "Lemmas R, E, V, B, Y, S".

**F1 (NIT).** Old: "At `π_j` the valuation of `Z − 1/Z` is `−2|k_j|`," New: "At `π_j` the valuation of `Z − 1/Z` is
`−2` if `k_j ≠ 0` and `≥ 0` if `k_j = 0`," (exact counter-examples: valuation 1 in 10 and 2 in 1 of 269 random cases).

**F2 (NIT).** Section 2.4, after "(iii) the two moves of the square": add "Column sign changes are not in the group
(they change E1, E2); all column signs are enumerated instead."

**F3 (NIT).** Old: "the
case of the corners `sin(t±f)` forces two equal steps)" New: "the case of the corners `sin(t±f)` forces a zero step
as well, and two equal steps)".

**F6 (NIT).** Old: "`G ≠ 0` if `|γ_0| < 25` or `|γ_d| < 25` (else `p_i² | γ_0`)" New: "`G ≠ 0` if `|γ_0| < 25` or
`|γ_d| < 25` (`G = 0` would give `p_i² | γ_0` and `p_i² | γ_d`)".

**F16 (NIT).** README.md "about 6 s and 40 MB": measured 7.0 s here (memory not measured).

**F17 (NIT).** Section 3, Lemma D, "their rational points are `κ = 0, 1` …, points at infinity, and `κ = 1/6`": this
is the union over the three curves (80a4 has no point at infinity in that model; 528j1 has no κ = 0); say "among".

## Verdicts
- 2.1-2.3 dictionary: HOLDS (F1). 2.4-2.5 enumeration: HOLDS (F2). 2.6 rank 2 and zero rows: HOLDS (F3).
- Links 2, 3, 4: HOLDS WITH GAPS (F7: Lemma S unproved in the note; F4, F5, F6 wording).
- Link 1: HOLDS WITH GAPS (194/202 orbits re-derived per orbit by me; the 8 orbits of (2,2,1,1) only partly: branch
  analysis and transfer not redone; ranks are PARI's; F8, F15, F17).
- Section 1 statement and the Lean consequence: logic correct; wording F9, F10. Sections 8: F12, F13.

## Not checked by me
Cremona labels (no LMFDB access used); the non-degenerate branch (P12) of each (2,2,1,1) orbit and the transfer
automorphisms of Lemma X; that `OpenStatement` of the Lean theorem admits every cofactor M0 (read in LEDGER.md only);
Schwarz's and Long's notes; the reviews; docs/NOVELTY.md; the 177-support mapping to N3-P/N3-Q (the note says not
established); `--pari` and `--plant` modes of check_all.py; SHA256SUMS.

## What a person must still check
The written lemmas (above all Lemma S and the (2,2,1,1) branch analysis), the rank-0 claims (PARI ellrank's
upper bound is a 2-Selmer bound; a second system such as Magma or Sage would make it independent), and the Lean
theorem's hypotheses against the use made of them in section 2.6.

Stop: work finished 20:24 UTC (date -u at last step), well before the 21:20 hard stop.
