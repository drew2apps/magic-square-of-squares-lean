Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (the "wall" session); source file `r30/proof/PROOF.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph, except: the separate AI review REV-L's replacement texts (reviews/review_revl.md) applied by INT31, each marked "[REV-L item k, applied by INT31]"; and REV-B's replacement texts 5.1 to 5.6 applied by INT31 (marked "[REV-B 5.x, applied by INT31]"). One note marked "[INT31b, REF091 item 13: …]" added in §10.3. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Theorem B for a referee: the forced class on E′, its sign on the family F, and the partner ratios

AI-written (Claude), 6 December 2026. **Not checked by a person.** One separate AI review (REV-B, 6 December 2026)
read rounds 27–28; its verdicts are quoted in §0 from the conductor's summary, because REV-B's own report
(revb_6dec.tar.gz) was not available on this machine. No novelty claim; §14 lists what was opened. "Proved" below
means "a written argument exists here and every step was also checked numerically"; it does not mean "reviewed".

This file merges r27 item 1 (Theorem 1), r27 item 3 (Parts A and C) and r28 (Theorem B, Corollaries 1–3, Theorem
B′) into one self-contained text, with REV-B's corrections, the tangent lemma written out (§5), and a new
Corollary 4 (the opposite-parity partners).

## 0. Status of each statement

| statement | where | REV-B (as reported) | changes in this file |
|---|---|---|---|
| Theorem 1: c ∈ Sel²(E′) ⇔ (P5) ∧ (P2) | §2 | holds | none |
| Part A: s0 ∈ Sel²(E′) on F | §3 | holds | none |
| Theorem B, first equality | §4–§8 | holds with gaps | §8 (i) replaced; z0 ≠ 0 stated (§6); tangent lemma proved (§5) |
| Theorem B, second equality (Gauss) | §9 | holds | none |
| Corollaries 1–3 | §10, §11 | hold (Corollary 3 with one wording fix) | §11: the mod 7, 17, 31, 47 clause is not automatic on F; it is constant along the family |
| Part C | §11.1 | holds | none |
| Corollary 4 (opposite-parity partners) | §10.3 | not reviewed (new here) | new |
| Theorem B′ | §13 | holds as a conditional statement | the hypothesis s0 ∈ Sel² stays observed |

REV-B's report §5.1–5.6 contains replacement text for these points. It could not be read here, so the
replacements below are this file's own wording of the fixes as the conductor described them; a referee should
compare them with REV-B's text. [REV-B 5.1–5.6, applied by INT31] The integrator replaced round 30's wording by REV-B's own
text (reviews/review_revb.md §5), marked where it stands; round 30's file as delivered is history/PROOF_r30_as_delivered.md.

## 1. Statements

**Notation.** m > n ≥ 1 coprime, a = m² − n², b = m² + n².

    E′ = E_a:  y² = (x − e1)(x − e2)(x − e3),  e1 = −2b m²n²,  e2 = −2b m⁴,  e3 = −2b n⁴.

Kummer classes are written (s1, s2, s3), the components at x − e1, x − e2, x − e3, modulo squares. The forced class
is c = (1, 2b, 2b). With x = 2b m²n² X, x − e1 = m²n²·F4, x − e2 = 2b m²·F0, x − e3 = 2b n²·F8, where
F0 = n²X + m², F8 = m²X + n², F4 = 2b(X + 1). A magic square of squares with edge ratio m : n gives a solution
t ∈ ℚ of the repository's five-form system `G1.FullSquares m n t` (`IsMSS.fullSquares`, Lean, G1Bridge.lean), and
X = t² then makes F0, F8, F4 squares (the three diagonal cells), i.e. gives a rational point of the 2-covering

    D:  z0² = n²X + m²,   z1² = m²X + n²,   z2² = 2b(X + 1)

of c. So c is the Kummer class of a point of E′(ℚ) whenever m : n carries a magic square (or any solution of
`FullSquares`).

**Theorem 1 (r27 item 1).** c ∈ Sel²(E′) if and only if
- **(P5)** every prime p ≡ 5 (mod 8) divides b to an even power, and
- **(P2)** if m, n have opposite parity then 4 | mn; if both are odd then b ≡ 2 (mod 16).

**The family F.** r odd, s ≡ 0 (mod 4), r, s > 0, gcd(r, s) = 1; N = r² + s², t = rs, m = r + s, n = |r − s|. Then m,
n are odd and coprime, b = 2N, a = 4t. Assume (F1) every prime dividing N is ≡ 1 (mod 8), and (F2) N is not a square.
Put d = sqf(N), N = d f². Then c = (1, d, d) mod squares, and s0 := (N, 1, N) = (d, 1, d).

**Part A (r27 item 3).** On F, s0 ∈ Sel²(E′).

**Theorem B.** On F, ⟨c, s0⟩ = Π_{p^e ∥ N} (2/p)₄^e = (−1)^{s/4}. ((2/p)₄ = 2^{(p−1)/4} mod p.)

**Corollary 1.** If N = p is prime, ⟨c, s0⟩ = (2/p)₄.

**Corollary 2.** If s ≡ 4 (mod 8), then `FullSquares m n t` has no solution t ∈ ℚ; in particular no magic square
of squares has edge ratio m : n (the edge ratio defined, i.e. h + f ≠ 0 and b ≠ d, as in IsMSS.fullSquares). [REV-B 5.6, applied by INT31]

**Corollary 3.** There are infinitely many ratios that pass every tier-A congruence test and carry no magic square
(an explicit construction from one 155-digit Gaussian prime; §11).

**Corollary 4 (new here).** If s ≡ 4 (mod 8), then the opposite-parity ratio max(r, s) : min(r, s) — the partner of
m : n — carries no magic square of squares either: `FullSquares` has no solution there.

**Theorem B′ (conditional).** Outside F, under (E1) every p ≡ 5 (mod 8) divides N to an even power, (E2) (d/p) = 1
for each such p, and the hypothesis s0 ∈ Sel²(E′): ⟨c, s0⟩ = (−1)^{s/4 + Σ_{p≡5(8)} e_p/2} (§13).

## 2. Proof of Theorem 1

Write ℓ0 = n²X + m², ℓ1 = m²X + n², ℓ2 = 2b(X + 1). c ∈ Sel²(E′) exactly when D(ℚ_v) ≠ ∅ for every v (D has a
point at infinity iff 2b is a square). "Square" means a square in ℚ_p, zero allowed. Swapping m and n swaps ℓ0 and
ℓ1 and fixes ℓ2, so the statement is symmetric.

#### 2.3.1 The real place
`X > 0` makes all three positive.

#### 2.3.2 Odd `p ∤ mnab`
The components of `c` are `p`-units and `p` is a prime of good reduction of `E′` (the differences `e_i − e_j` are
`2b m²a`, `−2b n²a`, `−2ab²` up to sign), so `c` lies in the image of the local Kummer map (unramified classes; T4
of the repository's `PAIRING_FORMULA_4.md`). Directly: `D` reduces to a smooth genus-1 curve over `𝔽_p`, which has a
point by Hasse–Weil (`p + 1 − 2√p > 0`), and the point lifts by Hensel.

#### 2.3.3 Odd `p | mn`
Say `p | n`; then `p ∤ m`, `b ≡ m²`. Put `X = (w² − n²)/m²` with `w` a `p`-adic unit: `ℓ1 = w²`,
`ℓ0 ≡ m² (mod p)` is a unit square, and `ℓ2 ≡ 2(w² + m²)·(unit square) (mod p)`. The conic `2(w² + m²) = t²` has
`p ± 1 ≥ 4` points over `𝔽_p`, at most 2 with `w = 0` and at most 2 with `t = 0`; for `p = 3` take `w² ≡ m² ≡ 1`,
`2·2 ≡ 1`. So some unit `w` makes `ℓ2` a unit square. Hensel gives a point. (`p | m`: symmetric.)

#### 2.3.4 Odd `p | a`
`p ∤ mnb` and `b ≡ 2m² (mod p)`. `X = 0`: `ℓ0 = m²`, `ℓ1 = n²`, `ℓ2 = 2b ≡ 4m²`, a unit square.

#### 2.3.5 Odd `p | b`, `k = v_p(b) ≥ 1`
Then `p ≡ 1 (mod 4)`, `p ∤ mna`, and `m² ≡ −n² (mod p)`, so `ℓ0 ≡ n²(X − 1)`, `ℓ1 ≡ n²(1 − X) (mod p)` for
`X ∈ ℤ_p`; `−1` is a square, so `ℓ0` is a unit square iff `ℓ1` is. Write `b = p^k β`.

- *`k` even.* Want `x ∈ 𝔽_p`, `x ≠ ±1`, with `χ(x − 1) = 1` and `χ(2β(x + 1)) = 1`. With `s = χ(2β)` the count is
  `(p − 2 − χ(−2) − s·(χ(2) + 1))/4`, using `Σ_{x≠±1} χ(x−1) = −χ(−2)`, `Σ_{x≠±1} χ(x+1) = −χ(2)`,
  `Σ χ(x² − 1) = −1`. Since `χ(−2) = χ(2)`: if `p ≡ 1 (mod 8)` it is `≥ (p − 5)/4 ≥ 3`; if `p ≡ 5 (mod 8)` it is
  `(p − 1)/4 ≥ 1`. Lift `x` to `X`; `ℓ0, ℓ1` are unit squares and `ℓ2 = p^k·2β(X + 1)` is a square.
- *`k` odd, `p ≡ 1 (mod 8)`.* Take `X = −1 + p^j u` with `j ≥ 1`, `j ≡ k (mod 2)`, `u` a unit with `2βu` a square:
  `ℓ0 ≡ −2n²`, `ℓ1 ≡ 2n²` are unit squares (`χ(2) = χ(−2) = 1`) and `ℓ2 = p^{k+j}·2βu` is a square.
- *`k` odd, `p ≡ 5 (mod 8)`: no point.* (i) `X ∈ ℤ_p`, `X ≢ −1`: `v(ℓ2) = k` is odd. (ii) `X ≡ −1 (mod p)`
  (including `X = −1`): `ℓ0 ≡ −2n²` is a unit and `χ(−2) = −1`. (iii) `v(X) = −e < 0`: `v(ℓ0) = −e`,
  `v(ℓ2) = k − e`, of different parity. (iv) The point at infinity needs `2b` square: `v(2b) = k` odd.

#### 2.3.6 `p = 2`
- *`4 | mn`, opposite parity.* `b ≡ 1 (mod 8)`. `X = 1`: `ℓ0 = ℓ1 = b`, `ℓ2 = 4b`, all squares.
- *Both odd, `b ≡ 2 (mod 16)`.* `X = 0`: `ℓ0 = m²`, `ℓ1 = n²`, `ℓ2 = 2b = 4·(b/2)` with `b/2 ≡ 1 (mod 8)`.
- *`n ≡ 2 (mod 4)`, `m` odd (no point).* `b ≡ 5 (mod 8)`. `X ∈ ℤ_2` odd: `ℓ0 = n²X + m² ≡ 4X + 1 ≡ 5 (mod 8)`.
  `X ∈ ℤ_2` even: `X + 1` is an odd unit, `v(ℓ2) = 1`. `X = u/2`: `ℓ0 = 2n′²u + m² ≡ 3 (mod 4)` (`n = 2n′`).
  `X = u/4`: `v(X + 1) = −2`, `v(ℓ2) = −1`. `v(X) = −e ≤ −3`: `v(ℓ0) = 2 − e`, `v(ℓ2) = 1 − e`. Infinity:
  `v(2b) = 1`. (`m ≡ 2 (mod 4)`: symmetric.)
- *Both odd, `b ≡ 10 (mod 16)` (no point).* Write `m² = 1 + 8A`, `n² = 1 + 8B`; `b/2 = 1 + 4(A + B) ≡ 5 (mod 8)` means
  `A + B` odd, so `A − B` odd and `v(a) = 3`. A point needs `ℓ2 = 4·(b/2)(X + 1)` square.
  `X ∈ ℤ_2`, `X ≠ −1`, `j = v(X + 1)`, `w = (X + 1)/2^j`: need `j` even and `w ≡ 5 (mod 8)`; `ℓ0 = n²2^j w + a`,
  `ℓ1 = m²2^j w − a`. `j = 0`: `ℓ0 ≡ w ≡ 5 (mod 8)`. `j = 2`: both unit parts `w ± a/4` must be `≡ 1 (mod 8)`, so
  `a/2 ≡ 0 (mod 8)`, contradicting `v(a) = 3`. `j ≥ 4`: `v(ℓ0) = v(a) = 3`. `X = −1`: `ℓ0 = a`, `v = 3`.
  `X = 2^{−e}u`: `e = 1`: `ℓ0 = (n²u + 2m²)/2` has `v = −1`. `e = 2`: `ℓ2` square forces `u + 4 ≡ 5`, `u ≡ 1`, and
  then `ℓ0 = (n²u + 4m²)/4` has unit part `≡ 5 (mod 8)`. `e ≥ 3`: `ℓ0`'s unit part `≡ u`, so `u ≡ 1`, and `ℓ2`'s unit
  part `≡ 5u ≡ 5 (mod 8)`. Infinity: `2b = 4·(b/2)`, `b/2 ≡ 5 (mod 8)`.

Every place is covered (§2.3.1 to §2.3.6), which proves Theorem 1. ∎


## 3. Proof of Part A

Put X for the parameter of item 1: x = 2b m²n² X, so x − e1 = 4N m²n²(X + 1), x − e2 = 4N m²(n²X + m²),
x − e3 = 4N n²(m²X + n²). The 2-covering of s0 = (N, 1, N) is
  X + 1 = t²,   N(n²X + m²) = □,   m²X + n² = □,
that is, with X = t² − 1 and a = m² − n² = 4xy:
  D0:  w1² = m²t² − 4xy = m²(t² − 1) + n²,   w2² = N(n²t² + 4xy) = N(n²(t² − 1) + m²).
s0 ∈ Sel² iff D0 has a point over every completion. (The usual reduction: at a place v the Kummer class s lies in the
local image iff the covering of s has a Q_v-point.)

- **t = 1** gives (w1, w2) = (n, m√N). So D0(Q_v) ≠ ∅ wherever N is a square in Q_v: at ∞ (N > 0), at 2 (N ≡ 1
  mod 8), and at every odd p ∤ N with (N/p) = 1.
- **Good primes.** For p ∤ 2mnxyN the curve has good reduction and s0 is unramified there, so there is nothing to check.
- **p | x or p | y (p odd).** N ≡ y² or x² (mod p), a nonzero square, so t = 1 works.
- **p | m, p odd.** N = (m² + n²)/2 ≡ n²/2, so (N/p) = (2/p); if that is 1, t = 1 works. If (2/p) = −1, take
  t ∈ Z_p with t² − 1 a non-residue (for p = 3, t = 0; for p ≥ 5 there are (p − 1)/2 such residues t).
  Then w1² ≡ n² (mod p), a unit square, and w2² ≡ N n²(t² − 1) (mod p), a non-residue times a non-residue.
  Both lift by Hensel.
- **p | n, p odd, (2/p) = −1.** Take v_p(t) = −v_p(n), with t = τ/n and τ a unit, so n²t² = τ². Then
  w2² = N(τ² + m² − n²) ≡ N(τ² + m²) (mod p); choose τ with τ² + m² a non-residue (one exists), so w2² is a
  unit square. And w1² = m²t² − 4xy has leading term m²t², a square. Both lift.
- **p | N** (so p ≡ 1 mod 8; any exponent). Put t² = 2 + δ, δ = 2Nμ/m², μ = 2Nr² − 1 with r ∈ Z_p. Then exactly
  w1² = 2N + m²δ = 4N²r², and w2² = N(2N + n²δ) = N²(8xy + 4Nn²r²)/m². Mod p, 8xy = 2(m² − n²) ≡ 4m², because
  n² ≡ −m² (mod p). So w2² is a unit square times N², and t² ≡ 2 (mod p) is a square because (2/p) = 1. All three
  lift by Hensel.

That covers every place, so s0 ∈ Sel²(E′). ∎ The hypothesis p ≡ 1 (mod 8) is used only at p | N, and only through
(2/p) = 1. That is consistent with the controls: with some p ≡ 5 (mod 8) dividing N to an even power, s0 was in Sel²
for only 39 of 100 random ratios.


## 4. Setup for Theorem B

**The model.** Scale x by 16 (a square, so Kummer classes do not change) and shift by e1. Then E′ ≅ Y² = X(X − α)(X − γ)
with α = (e2 − e1)/16 = −N t m² and γ = (e3 − e1)/16 = N t n², so γ − α = 2N² t. The 2-covering of c = (1, d, d) is

    D_c:  X = u²/z²,   u² − α z² = d v²,   u² − γ z² = d w²      (a curve in ℙ³ with coordinates u : v : w : z).

The pencil spanned by the two quadrics has four singular members, cones over the conics obtained by forgetting one
coordinate:
- Q_s (forgets w): u² − d v² = α z²;
- Q_m (forgets v): u² − d w² = γ z²;
- Q_r (forgets u): v² − w² = (2N² t/d) z² = 2N t f² z²;
- Q_z (forgets z): (γ − α) u² − γ d v² + α d w² = 0.

Q_r has the rational point P_r = (v, w, z) = (f m², f n², 2), because f²(m⁴ − n⁴) = f²·4t·2N = 4·2N t f².

**Membership.** c ∈ Sel²(E′) by Theorem 1: (F1) gives (P5), and m, n odd with b = 2N ≡ 2 (mod 16) gives (P2).
s0 ∈ Sel²(E′) by Part A.

## 5. Cassels' formula and the tangent lemma

### 5.1 The formula
Cassels' pairing on 2-Selmer elements, as stated in Fisher–Schaefer–Stoll ("The yoga of the Cassels–Tate pairing",
LMS JCM 2010, arXiv:0710.2079, §3), with their Theorem 5.2
identifying it with the Cassels–Tate pairing:

    ⟨a, a′⟩ = Π_v (f(P_v), M)_v,   f = (f1, f2, f3),  M = (s1, s2, s3) = a′,

for any local points P_v of the covering C of a away from the zeros and poles of the f_j, where div f_j = 2𝒟_j with
[𝒟_j] ↦ T_j = (e_j, 0) under Pic⁰(C) ≅ E, and component j of f is paired with component j of M by the quadratic
Hilbert symbol. [REV-B 5.3, applied by INT31] How it was checked. FSS §3 and Theorem 5.2 were read from the LaTeX source (arXiv:0710.2079). FSS do not say which
tangent is f_j. The assignment is (a) derived by an exact computation in the REV-B review (tangent_lemma.py):
with l_{y_j} the tangent plane of the cone that forgets y_j and l_z that of the cone that forgets z,
div(l_{y_j}/l_z) = 2(G_{y_j} − G_z) with [G_{y_j} − G_z] ↦ T_j; and (b) stated by Shukla and Stoll
(arXiv:2302.01640, §2, eq. (cas), citing Cassels 1998, Lemma 7.4), who also prove that this pairing is the
Cassels–Tate pairing. Since s1s2s3 is a square, l_z drops out of the product. [0.9.1: in
arXiv:2302.01640v1, "§2, eq. (cas)" is §3.2, eq. (3.10) (labelled `cas` in the source, which numbers equations by
section; to confirm on the PDF), and the theorem "cas = ctp" is Theorem 5.6. REV-B's text above is kept verbatim
because `check_revb_applied.py` checks it.]
(REV-B's report: [reviews/review_revb.md](../../../../reviews/review_revb.md) §1 and §4; its script: [reviews/checks/revb/tangent_lemma.py](../../../../reviews/checks/revb/tangent_lemma.py).)

### 5.2 The tangent lemma
**Lemma T.** Let D = D_c be as in §4, over a field k of characteristic 0, and let C_j (j ∈ {u, v, w, z}) be the
conic of the cone of the pencil that forgets coordinate j. For a point P0 ∈ C_j(k̄), let ℓ_{j,P0} be the linear form in
u, v, w, z defining the tangent line of C_j at P0 (as a form in the three remaining coordinates). Then
1. div(ℓ_{j,P0}|_D) = 2 G_j(P0), where G_j(P0) is the fibre of the projection π_j: D → C_j over P0 (degree 2);
2. the class [G_j] := [G_j(P0)] ∈ Pic²(D) does not depend on P0;
3. under Pic⁰(D) ≅ E′, [G_u − G_z] ↦ T1, [G_v − G_z] ↦ T2, [G_w − G_z] ↦ T3.

Hence f_j := ℓ_{j}/ℓ_{z} has div f_j = 2(G_j − G_z) with [G_j − G_z] ↦ T_j, which is what §5.1 asks for, with
**forget u ↔ s1, forget v ↔ s2, forget w ↔ s3**.

*Proof.* (1) The cone over C_j with vertex the j-th coordinate point V_j contains D. The plane H through V_j over the
tangent line of C_j at P0 is tangent to the cone along the ruling ρ over P0, so H ∩ cone = 2ρ as a divisor of the
cone. D is cut out on the cone by any other quadric Q′ of the pencil, so H·D = (2ρ)·Q′ = 2(ρ ∩ Q′), and ρ ∩ D is the
fibre π_j^{−1}(P0), of degree 2 (ρ is not contained in D). (2) C_j ≅ ℙ¹ over k̄, and the fibres of a morphism to ℙ¹
are linearly equivalent.

(3) Over k̄ fix a point of D and identify D with E′; the covering map φ: D → E′, (u : v : w : z) ↦
(X, Y) = (u²/z², d u v w/z³), is then P ↦ 2P + β for some β (a 2-covering). Let σ_j be the involution of D that
changes the sign of coordinate j. Each σ_j fixes X and changes the sign of Y, so φ∘σ_j = −φ. Write σ_j(P) =
εP + c_j (every automorphism of a genus-one curve is of this form with ε ∈ Aut(E′)); then 2εP + 2c_j + β = −2P − β
for all P, so ε = −1: σ_j(P) = c_j − P. The fibre G_j(P0) is {P, σ_j(P)}, so its image under Abel–Jacobi (sum in the
group law) is P + σ_j(P) = c_j, and [G_j − G_z] ↦ c_j − c_z. Finally c_j − c_z is the translation σ_j∘σ_z
(σ_jσ_z(P) = c_j − (c_z − P) = P + (c_j − c_z)). For j = u this translation is (u, v, w, z) ↦ (−u, v, w, −z) =
(u, −v, −w, z) in ℙ³: it fixes the function u/z and changes the signs of v/z and w/z. On the 2-covering, the three
functions g1 = u/z, g2 = √d·v/z, g3 = √d·w/z satisfy g_i² = X − (0, α, γ)_i, i.e. g_i² = x∘φ − e_i in the original
coordinates up to the scaling of §4, and translation by T ∈ E′[2] multiplies g_i by the Weil pairing e₂(T, T_i)
(Kummer theory of [2]). e₂(T, T_i) = 1 for all i only if T = 0, and e₂(T_k, T_i) = −1 exactly when i ≠ k. So the
translation that fixes g1 and flips g2, g3 is T1: c_u − c_z = T1. Likewise c_v − c_z = T2 and c_w − c_z = T3. ∎

### 5.3 What enters the computation
Π_j (f_j(P), s_j) = Π_j (ℓ_j(P), s_j) · (ℓ_z(P), s1s2s3), and s1s2s3 is a square, so the Q_z tangent drops out and
needs no rational point. Each ℓ_j is homogeneous of degree 1 and Π_j (λ, s_j) = (λ, s1s2s3) = 1, so the value does
not depend on the scaling of P. For c, s0 with (s1, s2, s3) = (d, 1, d):

    ⟨c, s0⟩ = Π_v (l_s(P_v), d)_v · (l_r(P_v), d)_v,                                  (1)

where l_s (forget w ↔ s3) is the tangent of Q_s at a rational point P_s and l_r (forget u ↔ s1) the tangent of Q_r
at P_r. The Q_m term carries s2 = 1. P_s exists by Hasse–Minkowski (D_c(ℚ_v) ≠ ∅ maps to Q_s(ℚ_v)); its coordinates
are never needed.

### 5.4 Checks of the assignment
- REV-B proved the assignment by an exact sympy computation (f_j = l_{y_j}/l_z, div f_j = 2(G_{y_j} − G_z),
  [G_{y_j} − G_z] ↦ T_j), as reported.
- The repository's rank_second.DFull and r27's cassels_own.py use it and agree on 3,726 + 2,384 + 460 pairings; a
  wrong assignment breaks the pairing's own properties in that code (asymmetry, ⟨a, a⟩ = −1), as REV-B reports.
- proof/verify_tangent.py (this round) checks part (1) of Lemma T on 40 random ratios of F, in exact arithmetic
  (sympy): the planes l_r = 0 and l_s = 0 meet D_c in two points of multiplicity 2 (the eliminant is a constant
  times a square); and the two identities used in §8 (i): z·l_r = −L on Q_r, and u² = N m²n² over P_r at z = 2.
  Output verify_tangent.txt. Part (3) is the argument above; it was not checked numerically beyond the programs'
  agreement.

## 6. Two identities that remove the non-polynomial conic

**Lemma 1 (tangent of a norm conic).** Let K be a commutative étale ℚ-algebra of rank 2, with norm N_K and trace
Tr_K. Let Q be the conic N_K(ξ) = κ z², let P0 = (ξ0, z0) ∈ Q(ℚ), and let l be the tangent form of Q at P0, normalised
as ½·grad. Then for every point (ξ, z) of Q over any field extension,

    l(ξ, z) = −N_K(z0 ξ − z ξ0) / (2 z z0).

*Proof.* l(ξ, z) = ½ Tr_K(ξ ξ̄0) − κ z z0. Expanding:

    N_K(z0 ξ − z ξ0) = z0² N(ξ) − z z0 Tr(ξ ξ̄0) + z² N(ξ0) = 2κ z² z0² − z z0 Tr(ξ ξ̄0) = −2 z z0 · l(ξ, z).  ∎

**Step 1: the Q_s term.**
- Apply Lemma 1 with K = ℚ(√d), ξ = u + v√d, κ = α. This gives (l_s(P_v), d)_v = (−2 z z0, d)_v at every place v.
- When d is not a square in ℚ_v, the other factor is a norm from ℚ_v(√d), so its Hilbert symbol with d is 1.
- When d is a square in ℚ_v, every symbol (·, d)_v is 1 anyway.
- Normalise every local point to z = 1. Here z0 ≠ 0: z0 = 0 would give u0² = d v0², impossible since d > 1 is squarefree. [REV-B 5.2, applied by INT31] Then the Q_s factor of (1) is Π_v (−2z0, d)_v = 1, by the product formula.

So the conic that needs a solution of the norm equation contributes nothing. This is the step the r27 item 2 note
could not take.

**Step 2: the Q_r term factors.**
- Apply Lemma 1 with K = ℚ × ℚ, where N(v + w, v − w) = v² − w², and P0 = P_r = (f m², f n², 2).
- Here v0 + w0 = f(m² + n²) = 2fN and v0 − w0 = 4ft.
- This gives l_r = −(2(v + w) − 2fN z)(2(v − w) − 4ft z)/(4z).

With z = 1, (1) becomes

    ⟨c, s0⟩ = Π_v (L(P_v), d)_v,     L = (v + w − fN)(v − w − 2ft),                 (2)

with P_v = (u, v, w) any affine point of D_c over ℚ_v at which L ≠ 0 and l_s ≠ 0. There is only a finite set of
points to avoid on a curve with infinitely many ℚ_v-points.

## 7. Places where the symbol in (2) is 1 for any point

- **v = ∞:** d > 0.
- **v = 2:** d ≡ 1 (mod 8), so d is a 2-adic square.
- **Odd q with (d/q) = 1:** d is a q-adic square.

Which odd q ∤ N are inert, that is, (d/q) = −1? Since N = d f² and q ∤ f, (d/q) = (N/q).
- If q | r then N ≡ s² (mod q); if q | s then N ≡ r² (mod q). So **no prime of t = rs is inert.**
- If q | m, then 2N = m² + n² ≡ n², so (N/q) = (2/q). The same holds for q | n.

So the only places that can contribute are:
- (i) inert q ∤ 2 N t m n,
- (ii) q | mn with (2/q) = −1,
- (iii) the primes p | N.

## 8. The local computations

Throughout, (L, d)_q = (−1)^{v_q(L)} for an inert odd q, and the existence of each local point is by Hensel's lemma.

[REV-B 5.1, applied by INT31] (the round-28 argument "L = (q-unit)·T^k along the lifts" was false in general; this item is the review's replacement text, word for word; round 30's own rewording is in [history/PROOF_r30_as_delivered.md](history/PROOF_r30_as_delivered.md).)

**(i) Inert q ∤ 2Ntmn.** D_c has good reduction at q: q is odd and d, α, γ, α − γ are q-units. On D_c,
z·l_r = −(v + w − fNz)(v − w − 2ftz) (Lemma 1, Step 2). Mod q, l_r is the tangent of the smooth conic
v² − w² = 2Ntf²z² at the point (fm², fn², 2), so on D_c mod q it vanishes only at the two points over that point,
where u² = Nm²n² = d(fmn)². Since d is not a square mod q and q ∤ fmn, these points are not 𝔽_q-rational. D_c has
no 𝔽_q-point with z = 0 (that needs u² = dv² = dw² with d a non-square). So every point of D_c(ℚ_q), scaled to be
primitive, has z a unit, and after scaling to z = 1 the number L(P) is a q-adic unit. Hence (L(P), d)_q = 1 at
every point P ∈ D_c(ℚ_q), and such points exist because c ∈ Sel². No smallness of q and no lifting is needed.

**(ii) q | m, (2/q) = −1.** Then s ≡ −r (mod q), so t ≡ −r², n ≡ 2r and N ≡ 2r² (mod q).
- The first equation reads u² − d v² = −N t m², which has valuation 2·v_q(m) ≥ 2. A norm form of the unramified
  extension ℚ_q(√d) takes every value of even valuation. So there are u, v with v ≡ 0 (mod q).
- The second equation then gives w² ≡ −N t n²/d = −f² t n² ≡ (2 f r²)² (mod q). Take w ≡ −2fr². This is a unit, so
  Hensel applies.
- Then v + w − fN ≡ −2fr² − 2fr² = −4fr², and v − w − 2ft ≡ 2fr² + 2fr² = 4fr² (mod q). Both are units, so the term
  is 1.

**(ii′) q | n, (2/q) = −1.** Symmetric: s ≡ r (mod q), so t ≡ r², m ≡ 2r and N ≡ 2r².
- The second equation forces u, w ≡ 0 (mod q).
- The first gives v² ≡ f² t m² ≡ (2fr²)². Take v ≡ −2fr².
- Then both factors of L are ≡ −4fr², units, and the term is 1.

**(iii) p | N, with p^e ∥ N.** Here p ≡ 1 (mod 8), and p ∤ mnt: p | m would force p | n, and p ∤ rs because
gcd(r, s) = 1.
- Mod p we have s² ≡ −r², so s ≡ ι r for a square root ι of −1. Then t ≡ ι r². Since p ≡ 1 (mod 8), ι is a square
  mod p, hence **t is a square mod p**. Let τ ∈ ℤ_p with τ² = t.
- **The point.** Take u = p^k with k large, then v² = f² t m² + u²/d and w² = −f² t n² + u²/d.
  - −1 and t are p-adic squares.
  - With k large, the u²/d terms are p-adically smaller than f² t m² and f² t n² (whose valuation is 2 v_p(f)).
  - So v = f m τ(1 + O(p)) and w = f n τ κ(1 + O(p)) exist, where κ² = −1, and the signs are ours to choose.
- **Mod p.** n² ≡ −m², so n κ ≡ ±m. Choose κ so that n κ ≡ m. Then
  - v + w − fN ≡ f(mτ + mτ) − fN ≡ 2 f m τ (mod p·f), and
  - v − w − 2ft ≡ f(mτ − mτ) − 2ft = −2 f t.
- So L = f² · (−4 m t τ)(1 + O(p)), and v_p(L) = 2 v_p(f).
- If e is **odd**: p | d and v_p(f) = (e − 1)/2. Write d = p d′. Then

      (L, d)_p = (L, p)_p (L, d′)_p = ((−4mtτ)/p) · 1 = (m/p)(τ/p).

  This uses (p, p)_p = (−1/p) = 1, (p^{2j}, ·) = 1, (unit, d′)_p = 1, and (−1/p) = 1.
- If e is **even**: p ∤ d, and v_p(L) = 2 v_p(f) is even, so (L, d)_p = 1.
- **The value.** m² = r² + 2rs + s² = N + 2t ≡ 2t (mod p), so (m/p) = (m²/p)₄ = (2t/p)₄ = (2/p)₄ (t/p)₄. Here
  (·/p)₄ is the quartic symbol on quadratic residues, which is multiplicative there. Also (τ/p) = (t/p)₄. So for odd e
  the term is (2/p)₄ (t/p)₄² = (2/p)₄.

Since (2/p)₄² = 1, both cases give (2/p)₄^e.

**Assembling.** By (2) and §7, ⟨c, s0⟩ = Π_{p^e ∥ N} (2/p)₄^e. This proves the first equality of Theorem B.

## 9. Gauss's criterion and the form (−1)^{s/4}

**The prime case.** For p = a² + b² ≡ 1 (mod 8) with b even, 2 is a quartic residue mod p iff 8 | b. This is
Gauss's criterion (classical; e.g. Lemmermeyer, *Reciprocity Laws*, Ch. 5; not re-read this round). Since b² ≡ 0
(mod 8), b ≡ 0 (mod 4), so (2/p)₄ = (−1)^{b/4}.

**The composite case.**
- Write r + is = ± Π π_j, with each π_j = a_j + i b_j, a_j odd and 4 | b_j, one factor for each prime of N counted with
  multiplicity. This is possible because gcd(r, s) = 1 and every prime of N is 1 mod 8.
- If a, c are odd and b, d ≡ 0 (mod 4), then (a + ib)(c + id) has imaginary part ad + bc ≡ d + b (mod 8).
- So s/4 mod 2 is additive over the factors, and an overall sign does not change it.
- Hence Π (2/p)₄^e = (−1)^{s/4}. ∎

## 10. Corollaries 1, 2 and 4

### 10.1 Corollary 1
N = p gives e = 1 in Theorem B. ∎

### 10.2 Corollary 2
- If s ≡ 4 (mod 8), ⟨c, s0⟩ = −1 with s0 ∈ Sel²(E′), so c is not the Kummer class of a point of E′(ℚ): the
  Cassels–Tate pairing vanishes on the image of E′(ℚ)/2E′(ℚ) (left and right kernels; standard).
- A solution t ∈ ℚ of `FullSquares m n t` makes the three diagonal forms squares at X = t² (`FullSquares.diagonal`,
  Lean), which is a rational point of D, whose image in E′(ℚ) has Kummer class c (§1). The point at infinity of D
  exists only if 2b = 4N is a square, which (F2) excludes.
- [REV-B 5.6, applied by INT31] Step 1 is Lean, tier A: `IsMSS.fullSquares` (G1Bridge.lean) turns a magic square with
  (b + d)n = (h + f)m, h + f ≠ 0 and b ≠ d into `FullSquares m n t` with t = (h + f)/(b − d), and `FullSquares.diagonal`
  (G1Full.lean) gives `DiagonalSquares m n t` (G1.lean): m² + n²t², n² + m²t² and (m² + n²)(t² + 1)/2 are squares in ℚ,
  so X = t² is a point of D. D is symmetric in m, n, so the order of the ratio does not matter.
- So `FullSquares m n t` has no solution, and `IsMSS.fullSquares` turns any magic square with edge ratio m : n
  into one. ∎

### 10.3 Corollary 4: the opposite-parity partner
Let (r, s) be as in F with s ≡ 4 (mod 8), and put R = max(r, s), S = min(r, s). Then R : S is coprime of opposite
parity, R + S = m and R − S = n.
- Suppose `FullSquares R S t` for some t ∈ ℚ.
- **t ≠ 1.** At t = 1 the cell F0 of (R, S) is R² + S² = N (`not_fullSquares_one`), which is not a square by (F2).
  So t ≠ 1.
- **The partner map.** `fullSquares_partner` (Lean, CensusPartners.lean; tier A) with (M, N′) = (R + S, R − S) =
  (m, n) gives `FullSquares m n ((t + 1)/(t − 1))`. The pair (R + S, R − S) is odd–odd and coprime and is used as it
  is: no halving, because R + S is odd.
- This contradicts Corollary 2. So no magic square has edge ratio R : S. ∎

[REV-L item 1, applied by INT31] *The halving case, for the other direction.* For an odd–odd pair (m, n), the partner is ((m + n)/2, (m − n)/2) and
the map from m : n to it is `fullSquares_partner_half` (t ≠ 1). So an exclusion of an opposite-parity ratio R : S
excludes its odd–odd partner (R + S) : (R − S) with no further condition: t = 1 is never a solution at an odd–odd
ratio, because m² + n² ≡ 2 (mod 8) is not a square (`not_fullSquares_one`). Conversely, an exclusion of an odd–odd
m : n excludes ((m + n)/2) : ((m − n)/2) by `fullSquares_partner`, provided ((m + n)/2)² + ((m − n)/2)² =
(m² + n²)/2 is not a square; if it is a square, t = 1 is a solution at the OP member (all five cells are squares
there), as at 609 : 200. Both statements are "no FullSquares solution", which is what the census counts.

[REV-L item 1, applied by INT31] *Example.* Census row 357 : 20 (r = 357, s = 20 ≡ 4 mod 8, N = 357² + 20² = 127,849, prime ≡ 1 mod 8) is excluded by
Corollary 4 through its partner 377 : 337 (one of the 13 prime seeds of §11). Both rows are already closed in the
census in tier A (`CoverDescent`), so this is a second route, not a new closure.

*Remark (proved, given a standard splitting of genus-2 Jacobians quoted by REV-L; r30 recount/quotients.py, quotients.txt; REV-L item 2).*
- With t = (τ + 1)/(τ − 1) and (R, S) = ((m + n)/2, (m − n)/2), the cells transform as follows:
  - ff0(R, S, t) = ffL(m, n, τ)/(4(τ − 1)²);
  - ff8(R, S, t) = ffU(m, n, τ)/(4(τ − 1)²);
  - ff4(R, S, t) = ff4(m, n, τ)/(τ − 1)².
- So E08 of R : S is isomorphic to ELU of m : n, and the genus-2 curve y² = ff0·ff8·ff4 of R : S is isomorphic to
  y² = ffL·ffU·ff4 of m : n.
- [REV-L item 2, applied by INT31] (bullets 3–5 of round 30's remark replaced; round 30's last bullet said the same as the sentence of its NOTE §2 that the review found wrong)
- E′ of the OP member and E″ of the odd member are two elliptic quotients of that genus-2 curve, by lifts of τ ↦ 1/τ
  and τ ↦ −τ. They are 2-isogenous over ℚ: the lifts generate a dihedral group of order 8 in Aut(C), so Jac(C) is
  isogenous to the square of any of its elliptic quotients (REV-L item 2). Checked exactly (PARI ellisomat) on 60
  classes, isogeny degree 2 in all 60. Likewise E′ of the odd member is 2-isogenous to E″ of the OP member.
- So the four curves of the rank-0 test are the same on both members up to isomorphism (E08 ↔ ELU) and 2-isogeny
  (E′ ↔ E″): the partner adds rank-0 information only through different 2-descent bounds. The two Cassels tests of
  a class are on E′(m:n) and on a curve 2-isogenous to E″(m:n); these are quotients of two different genus-2 curves
  and are not isogenous in general.

*Consequence.* Theorem B closes a partner class {m : n, R : S}, not a single ratio. Counted by partner classes, the
heuristic share of tier-A partner classes closed by Theorem B is ½ Π_{p≡5(8)} (p² − 1)/(p² + 1) = 0.4533
(round 29 §1; observed 0.4536 among odd–odd survivors with m ≤ 32,000, and, by the conductor's count on the same
data, 45.4% of the opposite-parity survivors have their partner closed by Theorem B). [INT31b, REF091 item 13: the 45.4% is the same count, 22,970 / 50,643, read from the other member of each partner class (over the opposite-parity survivors whose odd partner has m + n ≤ 32,000): not a second observation]

## 11. Corollary 3 in detail (checked by r28 corollary/corollary.py; output corollary.out)

**The tier-A tests,** copied from the repository's gen_census1000.py `closed()`:
- m/n mod p is not in the classes of modp_classes.txt, for each of its 34 primes (the test is skipped when p | n);
- not cond8, and not cond32 (both conditions mod 8);
- no prime ≡ 5 (mod 8) in the list `five` divides m² + n² exactly once;
- plus IsMSS.edge_norm: m² + n² is a square mod 7, 17, 31 and 47, and every prime ≡ 5 (mod 8) divides it to an even
  power.

On F, and along the family (corrected after review REV-B; the round-28 text said that the last two clauses hold automatically on F, which is false for the mod-7, 17, 31, 47 part: 5:3 is in F and 2N = 34 is not a square mod 7):
- [REV-B 5.4, applied by INT31] the clause on the 19 primes ≡ 5 (mod 8) and the P5 clause of edge_norm hold automatically on F, because
m² + n² = 2N with (F1). The clause "m² + n² is a square mod 7, 17, 31, 47" is not automatic (5:3 fails it mod 7),
but 7, 17, 31, 47 are among the 34 primes, so it depends only on (m mod 8M, n mod 8M), like the class test,
cond8 and cond32;
- the class table is closed under r ↦ −r and r ↦ r⁻¹ mod p, and 0 is in no class (checked by corollary.py).

**The explicit prime.**
- α = a + bi with b = 8M and a = 1 + 187·8M.
- q = a² + b² is prime: PARI isprime, 155 digits, q ≡ 1 (mod 16).
- 0 < arg α < π/4.

**The family.** For a seed π0 = r0 + i s0′ in F with s0′ ≡ 4 (mod 8), put π0 α^k = r_k + i s_k. Then:
- r_k ≡ r0 and s_k ≡ s0′ (mod 8M), since α ≡ 1;
- N_k = N0 q^k, so all its primes are ≡ 1 (mod 8);
- N_k is not a square when N0 is prime and q ≠ N0 (all 13 prime seeds);
- gcd(r_k, s_k) = 1, because q ∤ N0 and π0 has no two conjugate prime factors;
- s_k ≡ 4 (mod 8).

**The octant.** The arguments arg π0 + kθ, with θ = arg α < π/4, advance by less than the width of an octant. So
they land in the octant of π0 (0 < arg < π/4 if r0 > s0′, else π/4 < arg < π/2) at least once per turn, hence for
infinitely many k. For those k, r_k, s_k > 0 and m_k = r_k + s_k ≡ m0, n_k = |r_k − s_k| ≡ n0 (mod 8M), exactly. So
the ratio passes the same tier-A tests as m0 : n0, and Theorem B with Corollary 2 closes it, and Corollary 4 closes its opposite-parity partner r_k : s_k.

**Seeds.** corollary.out lists the 31 census pairs in F; on each of them DFull, cassels_own and Theorem B agree. Of
these, 20 have s ≡ 4 (mod 8) and so pairing −1, and **13** of those 20 have N prime:
377:337, 393:287, 493:123, 527:343, 557:357, 563:235, 571:381, 581:275, 581:285, 595:533, 751:359, 961:119, 971:51.

The other 7 have N composite (521:95, 675:101, 755:91, 779:301, 795:157, 805:227, 981:301). This differs from the
conductor's "15 of those 20", and is worth a recount on the conductor's side.

For each of the 13 seeds, every k ≤ 40 in the octant (between 9 and 40 values of k per seed, 443 in all, m up to about 3,100 digits) passed
every check of the script.


### 11.1 Part C (an elementary infinite subfamily, r27 item 3)
Let π = 1 + 4i and k ≥ 1 odd, and write π^k = X + iY.
- (1 + 4i)^k = Σ C(k, j)(4i)^j ≡ 1 + 4ik (mod 16), because (4i)² = −16. So X ≡ 1 (mod 16) and Y ≡ 4k (mod 16);
  since k is odd, Y ≡ 4 (mod 8).
- X and Y are coprime. A rational prime dividing both would divide π^k in Z[i]. The only candidate is 17, and then
  π̄ | π^k, which is impossible because π and π̄ are not associates.
- N = X² + Y² = 17^k: every prime is ≡ 1 (mod 8), and N is not a square because k is odd. Also |X| ≠ |Y|, since
  otherwise N would be even.
- Put x = |X|, y = |Y|, m = x + y, n = |x − y|. Then m > n ≥ 1, m and n are odd and coprime (any common divisor
  divides 2x and 2y), b = 2N, and the even one of (m ± n)/2 is y ≡ 4 (mod 8).
- Distinct k give distinct N, hence distinct ratios.

k = 1, 3, 5, 7 give 5:3, 99:5, 1525:717, 22955:17139. Any product of primes ≡ 1 (mod 8) with y ≡ 4 (mod 8) works
the same way; the condition "every prime of N is 1 mod 8" is a condition on the factorisation of N, not a
prime-value hypothesis, and it holds infinitely often as shown.


## 12. Numerical checks (rounds 27–29; REV-B's independent counts)

- **prime/prime_check.py: every prime p ≡ 1 (mod 8), 17 ≤ p < 10⁵.** That is 2,384 primes, with m up to about 447.
  - s0 ∈ Sel² by the repository's full_selmer2.
  - DFull with two seeds, cassels_own with two seeds, (2/p)₄, and Gauss's (−1)^{s/4}: all equal on 2,384 of 2,384.
  - The repository's DFull did not fail on any of them. Time: 41 s on 4 cores.
- **proof/verify_local.py: each step of §4–§6.**
  - For each ratio and every place in S (2, the primes of 2Ntmn, and the primes below 60), the term (L(P_v), d)_v
    was computed at two independent random local points; they agree.
  - The terms are +1 off the primes of d.
  - At p | d the term equals (m/p)(t/p)₄.
  - The product equals cassels_own's pairing and Π (2/p)₄^e.
  - Results:
    - 60 prime N with r, s < 300: 60 of 60 (a first trial; its output was not kept).
    - 400 prime N with r, s < 3000 (seed 3): 400 of 400 (vl_prime.txt).
    - 60 composite N, including N with square factors (seed 2): 60 of 60 (vl_comp.txt).
    - 200 composite N (seed 2, r, s < 3000): 200 of 200, 12 s (vl_comp200.txt).
    - The first run of those 200, with the wrong line for non-squarefree N (f omitted), gave 190 OK and 10 failures,
      all of them non-squarefree. That output was overwritten and is not in the tarball; it is mentioned only as
      evidence that the check can fail.

- **REV-B (separate AI referee, 6 December 2026, as reported by the conductor; its report was not available on this machine):** its own pairing code, written before reading DFull or cassels_own, agrees with (−1)^{s/4} on 320 of 320 family ratios (m up to 58,621; 133 with square factors in N) and with both programs on 623 other pairings. PARI's Sha bound is ≥ 2 on all 471 family ratios with s ≡ 4 (mod 8), 81 ≤ m < 221.
- **Round 30 (this file):** proof/verify_tangent.py checks §5's assignment numerically (below, §5.4).

## 13. Theorem B′: the same sign outside F (group E)

**Setting.** Keep r odd, s ≡ 0 (mod 4), gcd(r, s) = 1, N not a square, but replace (F1) by
- **(E1)** every prime p ≡ 5 (mod 8) divides N to an even power (the P5 clause of edge_norm), and
- **(E2)** (d/p) = 1 for each such p.

Every prime of N is 1 mod 4, so under (E1) every prime of d is 1 mod 8, d ≡ 1 (mod 8), and N ≡ 1 (mod 8).

**Theorem B′ (written here, unreviewed; one hypothesis is only observed).** Under (E1), (E2), and if s0 ∈ Sel²(E′):

    ⟨c, s0⟩ = Π_{p ≡ 1 (8), p^e ∥ N} (2/p)₄^e = (−1)^{s/4 + Σ_{p ≡ 5 (8)} e_p/2}.

*Proof.* c ∈ Sel² by r27 item 1, Theorem 1 ((E1) is (P5); N ≡ 1 (mod 8) gives (P2)). Sections 5–7 and 8 (i), (ii),
(ii′) never used (F1) beyond d ≡ 1 (mod 8). Section 8 (iii) applies unchanged at the primes p ≡ 1 (mod 8). At a
prime p ≡ 5 (mod 8) dividing N, the argument of 8 (iii) breaks (t is not a square mod p, since (2/p) = −1), but by
(E2) d is a p-adic square, so (L, d)_p = 1 at any point (§5, third bullet). For the second equality: in
r + is = ±Π π_j, a prime p ≡ 5 (mod 8) enters as π^{e_p} with π = a + ib, a odd, b ≡ 2 (mod 4); then π² has
imaginary part 2ab ≡ 4 (mod 8), so each π² adds 1 to s/4 mod 2, by the additivity of §9. ∎

**What is only observed.**
- s0 ∈ Sel² is a hypothesis. In every sampled ratio, s0 ∈ Sel² (repository full_selmer2) held exactly when (E2)
  held: 300 of 300 in group E (r, s < 2000) and 150 of 150 in group E2 (at least two primes 5 mod 8, r, s < 6000).
  Group E2 separates "every (d/p) = 1" from "the product of the (d/p) is 1": 49 ratios had product 1 but some
  (d/p) = −1, and none of them had s0 ∈ Sel².
- In group O (some p ≡ 5 mod 8 to an odd power), c ∉ Sel² in 300 of 300, as Theorem 1 predicts.
- REV-B's sample: "(E2) ⇒ s0 ∈ Sel²" held in 56 of 56. So Theorem B′ is a conditional statement; the hypothesis s0 ∈ Sel² stays observed.

**Checks (beyond/).** For every sampled ratio with c, s0 ∈ Sel², the repository's DFull, r27's cassels_own, the
product of local terms of §3, and Theorem B′ all agree: 137 of 137 (group E) and 29 of 29 (group E2). The plain
(−1)^{s/4} of Theorem B agrees in only 1 + 28 of them, so the twist by Σ e_p/2 is needed. Every −1 local term
was at a prime ≡ 1 (mod 8).

**Census.** Of the census pairs with m, n odd, four are in group E. Two have s0 ∈ Sel², and one of these has
⟨c, s0⟩ = −1: **933 : 331** (r = 301, s = 632, N = 5²·17·1153; DFull, cassels_own and the local product all give
−1). By Corollary 2's argument it then carries no magic square, given s0 ∈ Sel² as computed by full_selmer2.
The other, 879 : 697 (N = 5²·25169), has ⟨c, s0⟩ = +1.

**What this suggests.** Theorem B′ covers every ratio satisfying the P5 clause for which s0 is Selmer, not just F.
Corollary 3 can then take seeds from group E as well, with the same α; not done this round.

## 14. Prior art: what was opened

No novelty wording is made anywhere. Opened, and how:
- **Fisher, Schaefer, Stoll, arXiv:0710.2079** (LMS JCM 2010): through a summarising fetch tool, twice (r28), never
  as the PDF (direct downloads were refused by this machine's proxy). Used for §5.1. [REV-B 5.3, applied by INT31] §3 and Theorem 5.2 were read from the LaTeX source by REV-B (reviews/review_revb.md §4).
- **Shukla, Stoll, arXiv:2302.01640** ("The Cassels–Tate pairing on 2-Selmer groups of elliptic curves"): the
  abstract page was opened this round through the fetch tool. The abstract describes an explicit computation of the
  Cassels–Tate pairing on 2-Selmer groups and a new proof that Cassels' pairing agrees with it. The statement of the
  assignment and the citation of Cassels 1998, Lemma 7.4, are REV-B's reading of the LaTeX source, not seen here. [REV-B 5.3, applied by INT31] REV-B read §2, eq. (cas), and the theorem "cas = ctp" from the LaTeX source (reviews/review_revb.md §4) [0.9.1: in arXiv v1 these are §3.2, eq. (3.10), and Theorem 5.6].
- **Xu, arXiv:2609.03238**: (2/p)₄ on the diagonal of the Cassels pairing matrix for congruent-number curves with n
  a product of primes ≡ 1 mod 8 — the same kind of law on other curves. Opened through the fetch tool in r28 (not read
  in full); the description here is REV-B's, as reported.
- **Lei, Xu, arXiv:2609.23419**: the same tangent–Hilbert-symbol method, per REV-B; not opened on this machine.
- [REV-B 5.5, applied by INT31] Fisher, arXiv:2208.14977: a general formula for the pairing through binary quartics, with no conics; its twist
  lemma is a tool for that formula. No family law with quartic symbols in it (source read in REV-B). Closer in kind:
  Xu, arXiv:2609.03238 ((2/p)₄ on the diagonal of Cassels pairing matrices of congruent number curves y² = x³ − n²x,
  n a product of primes ≡ 1 mod 8) and Lei–Xu, arXiv:2609.23419 (the same tangent–Hilbert method on y² = x(x−m)(x+4m)).
- **Cassels 1998** (Lemma 7.4) and Lemmermeyer's *Reciprocity Laws* (Gauss's criterion): not opened; quoted.
- Per REV-B, nothing it opened treats E′, this family, or edge ratios.

## 15. What a referee must check

1. §5: Lemma T, in particular part (3) (the identification of σ_jσ_z with translation by T_j through the Weil
   pairing), and that §5.1 is Cassels' formula with that assignment (compare Shukla–Stoll and Cassels 1998, Lemma 7.4).
2. Lemma 1 (§6) and its sign conventions; the product formula step; z0 ≠ 0.
3. §7: the list of places that can contribute (no prime of t is inert).
4. §8 (i) as corrected: z(P̄) ≠ 0 and l_r(P̄) ≠ 0 at every 𝔽_q-point; §8 (ii), (ii′), (iii).
5. §9: Gauss's criterion and additivity mod 8.
6. §10: Corollary 2's two steps and Corollary 4's use of `fullSquares_partner` (t ≠ 1, no halving).
7. §11: the tier-A tests are exactly those listed; the mod 7, 17, 31, 47 clause along the family; the octant
   argument; the primality of q.
8. §13: Theorem B′ is conditional on s0 ∈ Sel².
