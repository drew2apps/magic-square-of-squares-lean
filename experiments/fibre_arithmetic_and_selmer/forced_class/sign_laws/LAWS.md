Written with Claude (an AI model), 6 December 2026 (UTC), research round r31 (the "wall" session); source file `r31/LAWS.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph, except: the separate AI review REV-L's replacement texts (reviews/review_revl.md) applied by INT31, each marked "[REV-L item k, applied by INT31]". Two notes marked "[INT31: O4 proved in round 32, O4.md; REV-L item 4: holds]" added by INT31b (the referee REF091's item 31). Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Sign laws: Theorem B′ made unconditional, the OP law completed, and the Rédei classes

AI-written (round 31, 6 December 2026) and **unreviewed**. Results of rounds 27–30 are assumed true. Notation as in
r30 proof/PROOF.md (odd member) and r30 op/OP_ANALOGUE.md (opposite-parity member). "Square" means a square in ℚ_p,
zero allowed. χ(·) or (·/p) is the Legendre symbol.

| item | status |
|---|---|
| §1 Lemma A′: (E1) ∧ (E2) ⇒ s0 ∈ Sel²(E′); so Theorem B′ holds without its Selmer hypothesis | proved |
| §2.2 Lemma O1: c ∈ Sel²(E′) for the OP member on the tier-A support | proved |
| §2.3 Lemma O2: the OP local terms are 1 at every place outside 2d | proved |
| §2.4 Lemma O3: s0′ ∈ Sel²(E′) ⇔ (2d/p) = 1 for every p ≡ 5 (8) dividing N | proved (with r30 Prop. 5) |
| §2.5 Lemma O4: Cassels' formula for ⟨c, s0′⟩ in the form (★) | outlined (transfer of r30 PROOF.md §5–§6) |
| §2.6 Theorem OP: ⟨c, s0′⟩ = (−1)^{Σ_{p≡5(8)} v_p(N)/2} when s0′ ∈ Sel² | proved modulo O4 [INT31: O4 proved in round 32, O4.md; REV-L item 4: holds] |
| §3 Rédei classes s_δ: local conditions at p | d are Rédei's conditions | proved at p | d; other places open |
| §3 the pairing ⟨c, s_δ⟩ as a quartic-symbol law | conjectured |

## 1. Theorem B′ without hypothesis

**Setting (r30 PROOF.md §13).** r odd, s ≡ 0 (mod 4), gcd(r, s) = 1, N = r² + s² not a square, m = r + s,
n = |r − s|, d = sqf(N), s0 = (N, 1, N) = (d, 1, d). (E1): every p ≡ 5 (8) divides N to an even power. (E2):
(d/p) = 1 for each such p.

**Lemma A′.** Under (E1) and (E2), s0 ∈ Sel²(E′).

*Proof.* Follow r30 PROOF.md §3 (Part A) place by place. The covering of s0 is D0: X + 1 = t²,
w1² = m²(t² − 1) + n², w2² = N(n²(t² − 1) + m²), and t = 1 gives the point (w1, w2) = (n, m√N) wherever N is a
square in ℚ_v.
- ∞, 2 (N ≡ 1 mod 8 by (E1)), good primes, p | x or y, p | m, p | n: Part A's arguments use only N > 0,
  N ≡ 1 (mod 8), and (N/p) for p ∤ N; none uses (F1).
- p | N, p ≡ 1 (mod 8): Part A's construction (t² = 2 + δ) uses only (2/p) = 1; it is unchanged.
- p | N, p ≡ 5 (mod 8): by (E1), N = p^{2e} N₁ with p ∤ N₁, and N₁ = d · (f/p^e)², so N is a square in ℚ_p iff
  (d/p) = 1, which is (E2). Then t = 1 gives a point. ∎

**Corollary (Theorem B′, unconditional).** Under (E1) and (E2),
⟨c, s0⟩ = Π_{p≡1(8), p^e∥N} (2/p)₄^e = (−1)^{s/4 + Σ_{p≡5(8)} v_p(N)/2}, and if this is −1 then neither member of the
partner class carries a magic square of squares. *Proof.* r30 PROOF.md §13 with Lemma A′, then Corollary 2's and
Corollary 4's arguments. ∎

This removes the one observed hypothesis of round 30 (it held in 300 + 150 + 56 samples, consistent with the lemma).

## 2. The opposite-parity law

### 2.1 Setting (r30 OP_ANALOGUE.md)

m : n coprime of opposite parity, e ∈ {m, n} the even one with 4 | e, N = m² + n² (the same N as the odd partner),
a = m² − n² (odd), d = sqf(N), N = d f². Tier-A support (S_A) holds, so d is a product of primes ≡ 1 (mod 8) and
d ≡ N ≡ 1 (mod 8). E′: y² = Π(x − e_i), e = (−2Nm²n², −2Nm⁴, −2Nn⁴). c = (1, 2d, 2d), s0′ = (2d, 1, 2d).
Lemma 1 of OP_ANALOGUE.md: with t ∈ ℚ_v^×, the points of D_c with z = 1 and X ≠ 0 are given by t with
2N·G(t) ∈ ℚ_v^{×2} ∪ {0}, where

    G(t) = N²t⁴ − 2a²t² + a² = (Nt² − a)² + 4an²t² = (Nt² + a)² − 4am²t²,

and the local term is T_v = (−Nat, 2d)_v. Each chart misses only finitely many points, and a smooth genus-1
curve with one ℚ_p-point has infinitely many, so every D_c(ℚ_v) ≠ ∅ meets the chart.

### 2.2 Lemma O1: c ∈ Sel²(E′)

**Lemma O1.** Under (S_A) and 4 | e, D_c(ℚ_v) ≠ ∅ for every v; so c ∈ Sel²(E′).

*Proof.* We give t with 2NG(t) a square (Hensel lifts a simple root mod p of the residue condition, as all
choices below have unit leading data).
- **v = ∞:** t large; G ~ N²t⁴ > 0.
- **v = 2:** OP_ANALOGUE.md Proposition 2 constructs a point in both parity cases.
- **p | d:** OP_ANALOGUE.md Proposition 3 constructs a point.
- **p | N, v_p(N) = k even** (any p ≡ 1 (4)): G ≡ a²(1 − 2t²) (mod p), v(2N) = k. Need t ∈ ℤ_p^× with
  χ(2N′(1 − 2t²)) = 1, N′ = N/p^k. Counting with Σ_t χ(1 − 2t²) = −χ(−2): the number of t ∈ 𝔽_p^× with
  χ(1 − 2t²) = +1 is (p − 3 − 2χ(2))/2 and with χ = −1 is (p − 1)/2; both are ≥ 1 for p ≥ 5. So t exists.
- **p ∤ 2N, p ∤ amn:** E′ has good reduction (its 2-torsion differences divide powers of 2Namn) and c has unit
  components, so c is unramified and lies in the local image (as in r30 PROOF.md §2.3.2).
- **p | n, p ∤ 2N** (j = v_p(n), n = p^j n′): N ≡ a ≡ m² (mod p). Pick a unit w and t with
  N t² − a = p^j w; then t² = (a + p^j w)/N ≡ 1 (mod p) has a solution. G = p^{2j}(w² + 4a n′²t²) with
  4a n′² t² ≡ (2mn′)² ≢ 0. The values x² + c² (c ≢ 0) over x ∈ 𝔽_p contain both a non-zero square and a
  non-square for p ≥ 3 (A − B = −1 and A + B + Z = p for the counts, Z ≤ 2); choose w so that
  2N(w² + 4an′²t²) is a non-zero square mod p. [REV-L item 4, applied by INT31] Here w must be a unit, and at p = 5 the only x
  giving a non-zero square is x = 0. This does not matter: there 2N ≡ 2m² (or 2n²), so the class needed is χ(2),
  and when χ(2) = 1 (p ≡ ±1 mod 8) there are at least 2 non-zero x of the right class.
- **p | m, p ∤ 2N:** the same with the third form of G (N ≡ n², a ≡ −n², Nt² + a = p^j w).
- **p | a, p ∤ 2N:** m² ≡ n², N ≡ 2m², so 2N ≡ (2m)² is a square, and G ≡ N²t⁴ (mod p): any unit t works. ∎

### 2.3 Lemma O2: the local terms away from 2d

**Lemma O2.** T_v = 1 for v = ∞, for every odd p ∤ N, and for every p | N with v_p(N) even.

*Proof.* For p ∤ 2d, T_p = (2d/p)^{v_p(−Nat)}.
- **∞:** 2d > 0.
- **p ∤ 2Na:** T_p = (2d/p)^{v_p(t)}, and (2d/p) = (2N/p). If v_p(t) > 0 then G = a²(1 + O(p)); if v_p(t) < 0 then
  G = N²t⁴(1 + O(p)). Either way 2NG is a square only if 2N is. So if (2N/p) = −1 every local point has
  v_p(t) = 0 and T_p = 1; if (2N/p) = +1 then T_p = 1 directly. (This includes p | mn.)
- **p | a, p ∤ 2N:** 2N ≡ (2m)², so (2d/p) = 1 and T_p = 1.
- **p | N, k = v_p(N) even:** by the proof of O1 there is a point with t a unit; p ∤ a (a ≡ 2m² mod p); so
  v_p(Nat) = k is even and T_p = 1. This holds for p ≡ 5 (mod 8) without any condition on (2d/p), which
  strengthens OP_ANALOGUE.md Proposition 4. ∎

With Propositions 2 (T₂ = (−1)^{e/4}) and 3 (T_p = (2/p)₄ for p | d) of OP_ANALOGUE.md and the Gauss product of
that file,

    Π_v T_v = (−1)^{e/4} Π_{p|d} (2/p)₄ = (−1)^{Σ_{p≡5(8)} v_p(N)/2}.

### 2.4 Lemma O3: when s0′ is a Selmer class

The covering of s0′ (OP_ANALOGUE.md): V² − 2dU² = 2Nam², U² − W² = a f²n² (Z = 1 after r30 Prop. 5's first step).

**Lemma O3.** Under (S_A) and 4 | e: s0′ ∈ Sel²(E′) if and only if (2d/p) = 1 for every p ≡ 5 (mod 8) dividing N.

*Proof.* "Only if" is r30 OP_ANALOGUE.md Proposition 5. "If": a point at every place.
- **∞:** U large (V² ~ 2dU², W² ~ U²).
- **p ∤ 2Namn:** good reduction, s0′ unramified (components 2d, 1, 2d are p-units).
- **2, case n even** (16 | n², a ≡ m² ≡ 1 mod 8): U odd gives W² = U² − af²n² ≡ U² (mod 16), a square; and
  V² = 2(dU² + Nam²) with dU² + Nam² ≡ 2 (mod 8). Replacing U = 1 by U = 3 changes dU² by 8d ≡ 8 (mod 16), so one
  choice gives dU² + Nam² ≡ 2 (mod 16) and V² = 4 · (odd ≡ 1 mod 8).
- **2, case m even** (m = 2^μ m′, μ ≥ 2, a ≡ −n² (mod 16)): take U = 2^μ U′, U′ odd. Then
  dU² + Nam² = 4^μ (dU′² + Na m′²) and dU′² runs over 1 + 8ℤ₂ as U′ runs over odd 2-adic units, while
  1 + Nam′² ≡ 0 (mod 8); so dU′² + Nam′² can be chosen equal to 8, making V² = 2 · 4^μ · 8 a square. W² = 4^μ U′² −
  af²n² ≡ n⁴f² ≡ 1 (mod 8) is a square.
- **p | d** (k = v_p(N) odd, p ≡ 1 (8)): put N = p^k N′, f = p^{(k−1)/2} f′ and d = p d″, so that N′ = d″f′². Since n² ≡ −m² and a ≡ 2m² (mod p), af′²n² ≡ −2(m²f′)², a square because (−2/p) = 1;
  let ρ² = af′²n² in ℤ_p. Take U = p^{(k−1)/2}ρ, W = 0. Then U² − W² = af²n², and
  2dU² + 2Nam² = 2p^k a N′(n² + m²) = 2a N′² p^{2k}, a square because 2a ≡ (2m)² (mod p).
- **p | N, k even, (2d/p) = 1** (p ≡ 1 or 5 (8)): any unit U. W² = U² − af²n² ≡ U² (v(af²n²) = k ≥ 2) and
  V² ≡ 2dU² (mod p^k), a unit square.
- **p | N, k even, (2d/p) = −1, p ≡ 1 (8):** let ρ₀² = af′²n² (f = p^{k/2}f′), a square as above. Seek
  U = p^{k/2}U*, V = p^{k/2}V*, W = p^{k/2}W* with U*² − W*² = ρ₀² and V*² − 2dU*² = 2N′am². Substituting,
  V*² − 2dW*² = 2a(df′²n² + N′m²) = 2aN′N = 2aN′²p^k (N′ = df′²). Write V* = p^{k/2}V₁, W* = p^{k/2}W₁: the
  unramified norm form V₁² − 2dW₁² represents the unit 2aN′². Then U*² = ρ₀² + p^k W₁² has a unit solution.
  (At p ≡ 5 (8) the same steps fail exactly because ρ₀ does not exist: that is Proposition 5.)
- **p | a, p ∤ 2N:** W ≈ U for a unit U, and V² ≈ 2dU² with (2d/p) = (2N/p) = 1.
- **p | m, p ∤ 2N** (j = v_p(m)): if (−2/p) = 1, U = 0 works (2Nam² = p^{2j}·2Nam′² with 2Na ≡ −2n⁴, and −af²n² ≡ n⁴f²; both are
  squares). Otherwise p ≥ 5. If (2d/p) = 1 take U a unit with U² + n⁴f² a non-zero square (W² − U² = c² has
  p − 3 ≥ 2 solutions with U ≢ 0), then V² ≈ 2dU². [REV-L item 4, in the words of REV-P §4c, applied by INT31] Here (2d/p) = (2/p), so the case (2d/p) = 1 has p ≡ 7 (mod 8) and −1 is a non-residue: W ≢ 0. If (2d/p) = −1 take U = p^j U′ with 2dU′² + 2Nam′² a non-zero
  square (αx² + β with α a non-residue takes the value class +1 at least (p − 1)/2 times), and W² ≈ n⁴f².
- **p | n, p ∤ 2N:** W ≈ U for any unit U. If (2d/p) = 1 take v(U) < 0 (V ≈ √(2d) U). If (2d/p) = −1 take U a
  unit with 2dU² + 2m⁶ a non-zero square: there are at least (p − 3)/2 ≥ 1 such U ≢ 0 for p ≥ 5, and for p = 3,
  U = 1 gives 2 + 2 ≡ 1. ∎

### 2.5 Lemma O4 (outlined): the pairing formula for s0′

**Claim.** ⟨c, s0′⟩ = Π_v (L(P_v), 2d)_v with L = (v + w − fNz)(v − w − faz) and P_v ∈ D_c(ℚ_v), which is (★).

**Outline.** r30 PROOF.md §5 (Cassels' formula with the tangent lemma, Lemma T) and §6 (Lemma 1, the tangent of a
norm conic) are written for c = (1, d, d) and s0 = (d, 1, d). Both are of the shape c = (1, δ, δ),
s = (δ, 1, δ); the derivation uses δ only through the quadric Q_r: v² − w² = (const)·z² and its global point. For
the OP member δ = 2d, Q_r is v² − w² = d f⁴ a z² with the global point (f m², f n², 1), and the same steps give (★).
Round 29 checked (★) numerically (44/44 against cassels_own). A referee must redo §5.2 (Lemma T, part (3)) for this
δ; it is not written out here.

### 2.6 Theorem OP

**Theorem OP.** Let m : n be a tier-A opposite-parity ratio (4 | e). If (2d/p) = 1 for every p ≡ 5 (8) dividing N,
then s0′ ∈ Sel²(E′) and ⟨c, s0′⟩ = (−1)^{Σ_{p≡5(8)} v_p(N)/2}. If this is −1, c is not the Kummer class of a point,
`FullSquares` has no solution at m : n, and (`fullSquares_partner_half`, and `not_fullSquares_one` at the odd member, where m² + n² ≡ 2 (mod 8)) the odd partner carries none either [REV-L item 4, applied by INT31].
*Status:* proved modulo Lemma O4. [INT31: O4 proved in round 32, O4.md; REV-L item 4: holds] *Proof.* Lemmas O1–O3 and §2.3; the last sentence is Corollary 2's argument
(a solution of `FullSquares` gives a point of D_c, whose class c would pair trivially with all of Sel²). ∎

## 3. The Rédei classes of the odd member

This is the route to κ ≥ 0.6. On F with s ≡ 0 (mod 8), ⟨c, s0⟩ = +1 and the three laws say nothing; this is 0.4533
of all tier-A classes. The recount closes most of these classes by other Selmer classes. The natural candidates are
the classes s_δ = (δ, 1, δ) with δ | d.

**Covering.** With x = 2bm²n²X as in PROOF.md §1 (b = 2N), x − e1 = 4Nm²n²(X + 1), x − e2 = 4Nm²(n²X + m²),
x − e3 = 4Nn²(m²X + n²). Writing d = δδ′, the covering of s_δ is (mod squares)

    δ′(X + 1) = □,   d(n²X + m²) = □,   δ′(m²X + n²) = □.

s_d = s0 and s_1 = (1, 1, 1); s_δ s_δ′ = s0, so s_δ ∈ Sel² ⇔ s_δ′ ∈ Sel² once s0 ∈ Sel² (Part A).

**Proposition R1 (local conditions at p | d).** Let p | d (so p ≡ 1 (8), v_p(N) = k odd).
- If p | δ, then D_{s_δ}(ℚ_p) ≠ ∅ ⇔ (δ′/p) = 1.
- If p | δ′, then D_{s_δ}(ℚ_p) ≠ ∅ ⇔ (δ/p) = 1.

So the conditions at the primes of d are exactly Rédei's conditions for d = δδ′ to be a D-decomposition of the
second kind, i.e. for δ to give an element of order ≤ 2 in 2Cl⁺(ℚ(√d)) (Rédei; Stevenhagen's survey).

*Proof.* Mod p, m² ≡ −n², so n²X + m² ≡ n²(X − 1) and m²X + n² ≡ −m²(X − 1), and 2N has odd valuation k.
- *p | δ* (so δ′ is a p-unit). If X ∈ ℤ_p, X ≢ 1, then n²X + m² is a unit and d(n²X + m²) has odd valuation.
  If v(X) < 0, then v(δ′(X + 1)) = v(X) and v(d n²X) = 1 + v(X) have different parities. So X ≡ 1 (mod p). Then
  X + 1 ≡ 2 is a unit and δ′(X + 1) square needs (2δ′/p) = (δ′/p) = 1. Conversely if (δ′/p) = 1, put X = 1 + p^k u:
  n²X + m² = p^k(2N′ + n²u), m²X + n² = p^k(2N′ + m²u). Choose u with 2N′ + m²u ≡ 0 (mod p) (then
  2N′ + n²u ≡ 4N′, since n²u ≡ −m²u) and refine u so that 2N′ + m²u has valuation 1 with a suitable unit part.
  Then d(n²X + m²) = p^{k+1}·d″·4N′·(unit ≡ 1), and N′ = d″f′² (d = pd″), a square; δ′(m²X + n²) has even
  valuation k + 1 and adjustable unit part; δ′(X + 1) ≡ 2δ′ is a square.
- *p | δ′* (so δ is a p-unit). X ≡ 1 forces v(δ′(X + 1)) = 1. X ≡ −1 forces v(d(n²X + m²)) = v(d·a) = 1. Other
  integral X give d·(unit). So v(X) = −e < 0, and then δ′X, d n²X, δ′m²X must be squares: e odd, and the unit
  parts give (δ′₀/p) = (d₀/p) for a suitable common unit, i.e. (δ′₀ d₀ /p) = (δ/p) = 1 (d₀ = d/p = δ δ′₀).
  Conversely (δ/p) = 1 and X = p^{−1}u with u chosen gives a point. ∎

**What is open.** The places p | 2mnrs and the primes of N with even exponent impose further Legendre conditions
(for example X = 0 at p | rs needs (δ′/p) = (d/p) = 1). So the s_δ-part of Sel²(E′) is the kernel of a
Rédei-type 𝔽₂-matrix with rows for the primes of d (Proposition R1) and further rows for the primes of 2mnrs; the
latter rows are not derived here.

**Conjecture R2 (pairing law).** For s_δ ∈ Sel²(E′),

    ⟨c, s_δ⟩ = (2/δ)₄ · ρ(δ, δ′),

with (2/δ)₄ := Π_{p|δ} (2/p)₄ and ρ(δ, δ′) a product of quartic residue symbols between the primes of δ and δ′ of
Rédei type (governing field: the Rédei field of the D-decomposition, adjoined 2^{1/4}). Consistency: δ = d gives
Theorem B; δ = 1 gives 1; and ⟨c, s_δ′⟩ = ⟨c, s_δ⟩⟨c, s0⟩ forces ρ symmetric. Not derived; the local terms are
(L(P_v), δ)_v by the same Cassels formula, and the work is §8 of PROOF.md with δ in place of d.

**What R2 would add to κ.** If ⟨c, s_δ⟩ is equidistributed and independent of ⟨c, s0⟩ on the classes where s_δ is
Selmer, each such class with ⟨c, s0⟩ = +1 closes with probability ½. If the share of F-classes with at least one
non-trivial Selmer s_δ (δ ≠ 1, d) is σ, the gain is about ½ · σ · 0.4533. With σ ≥ 0.36, κ ≥ 0.6. The density of
such D-decompositions in a frobenian family is a 4-rank question of the Fouvry–Klüners type (here restricted to d
built from primes ≡ 1 (mod 8), and with the extra rows at 2mnrs), which is the analytic input this law would need.
