Written with Claude (an AI model), 6 December 2026 (UTC), research round r31 (the "wall" session); source file `r31/THEOREM_P.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph, except: the separate AI review REV-P's replacement texts (§6.2 and §7.2 of reviews/review_revp.md) applied by INT31, each marked "[REV-P 6.2 (or 7.2), applied by INT31]". One note marked "[INT31: REV-P (§4a–4c) and REV-L (item 4) …]" added by INT31b (the referee REF091's item 10). Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Theorem P: a positive proportion of tier-A partner classes carry no magic square of squares

AI-written (round 31, 6 December 2026) and **unreviewed**. "Proved" below means that a complete written argument
is given here or in the files it cites, resting on standard cited inputs; no person has checked it. Theorem B and
Corollaries 2 and 4 (r30 proof/PROOF.md) are assumed true, as the round's instruction says. No novelty claim: prior
art is checked in the hardening phase.

## 0. What is proved here, in one table

| statement | status | κ |
|---|---|---|
| P0: almost every edge ratio fails the local condition for the forced class (density zero of survivors) | [REV-P 6.2, applied by INT31] the repository's density bound (MS.md §8.2, R-085-DENS), restated for c ∈ Sel²(E′) by Theorem 1; not a new statement | — |
| P: the share of tier-A partner classes closed by Theorem B tends to κ_B | [REV-P 6.2, applied by INT31] proved, given Theorem B and Corollaries 2 and 4; ordered by N | 0.45331 |
| P′: adding Theorem B′ (made unconditional in LAWS.md §1) | [REV-P 6.2, applied by INT31] proved, given Theorem B′ (PROOF.md §13) and Lemma A′ (LAWS.md §1); ordered by N | 0.47647 |
| P″: adding the OP sign law (LAWS.md §2) | [REV-P 6.2, applied by INT31] proved given Theorem OP (LAWS.md §2, r32 O4.md); Theorem OP's local computations are not yet reviewed [INT31: REV-P (§4a–4c) and REV-L (item 4) then read Theorem OP in full: it holds, with wording gaps fixed in sign_laws/LAWS.md] | 0.52097 |
| ordering by height max(m, n) instead of N | [REV-P 6.2, applied by INT31] outlined (§6); not claimed | same κ |

Constants (computed with all primes p ≡ 5 (mod 8) below 10⁷; the tail changes the fifth digit at most):

    Π₅ := Π_{p≡5 (8)} (p² − 1)/(p² + 1) = 0.90662,
    κ_B   = ½ Π₅                                   = 0.45331,
    κ_B′  = ½ Π_{p≡5 (8)} p²/(p² + 1)               = 0.47647,
    κ_OP  = ½ [Π p²/(p²+1) − Π p²(p²−1)/(p²+1)²]     = 0.04449,
    κ_B′ + κ_OP                                     = 0.52097.

[REV-P 6.2, applied by INT31] Rounds 29–30 predicted the same constants. A second program (REV-P) finds, at N ≤ 10¹⁰ on 748,201 tier-A classes:
0.4518, 0.4756, 0.0478, 0.5234. The approach to the limits is slow (relative error of order 1/log X), and the
leading correction has the sign seen. The recount observed 54.4% for the three laws together on 340 classes.

**What P does not say.** Tier-A classes are themselves a density-zero set of all ratios (Theorem P0): almost every
ratio is already excluded by a local condition. Theorem P is a statement about the classes that survive the
census's cheap tests, which is where all the difficulty is.

## 1. Setting

**Classes.** A partner class is a pair {m : n, R : S} with m, n odd, coprime, and R = (m + n)/2, S = (m − n)/2 up
to order and sign (fullSquares_partner pairs them; r30 PROOF.md §10.3). Write the opposite-parity member as (r, s)
with r odd and s even, r, s > 0, gcd(r, s) = 1, and put π = r + is ∈ ℤ[i] and N = N(π) = r² + s² = (m² + n²)/2.

**Lemma 1 (classes and ideals).** π ↦ (π) is a bijection from classes to the set of pairs {𝔞, 𝔞̄} of ideals of ℤ[i]
that are coprime to (1 + i), primitive (divisible by no rational integer > 1), and not equal to (1).
*Proof.* An ideal coprime to 1 + i has four generators ±π, ±iπ; exactly two of them (±π) have odd real part, and
exactly one of those has r > 0. Conjugation sends s to −s, so {𝔞, 𝔞̄} fixes s > 0 (s = 0 only for 𝔞 = (1), since 𝔞 is
primitive). Primitivity of 𝔞 is gcd(r, s) = 1. ∎

So 𝒯(X) = ½ #{𝔞 : N𝔞 ≤ X, conditions}, and the factor ½ cancels in every ratio below.

**Tier A.** The census marks a class tier A when both members pass its tests (gen_census1000.py `closed()`). For
this file a tier-A class is one with:
- **(S_A) support:** every prime p | N is ≡ 1 (mod 8), or is ≡ 5 (mod 8) with even exponent (primes ≡ 3 (mod 4)
  cannot divide N);
- **(C) congruences:** a condition Φ(π) = Φ₂(π) · Π_{q∈Q} Φ_q(π), where Φ₂ depends on π mod 2^K and Φ_q depends on
  π mod q^J and on v_𝔮(π), v_𝔮̄(π) when q splits. Q is the set of primes of modp_classes.txt together with 7, 17,
  31, 47. Every q ∈ Q is ≡ ±1 (mod 8): the 34 primes of modp_classes.txt are 7, 17, 23, 31, 41, 47, 73, 79, 89,
  103, 113, 127, 137, 151, 167, 191, 193, 199, 223, 233, 239, 257, 263, 271, 281, 311, 313, 337, 353, 439, 457,
  521, 599, 607 (read from the file this round). In particular **no q ∈ Q is ≡ 5 (mod 8)**, so (C) never
  interacts with the primes where (S_A) and (F1) differ.
- **N not a square.**

The family F of Theorem B is (S_F): every p | N is ≡ 1 (mod 8). F ∩ tier A ⊂ tier A, and Theorem B with Corollaries
2 and 4 closes every class of F ∩ tier A with s ≡ 4 (mod 8): neither member has a solution of `FullSquares`, so no
magic square of squares has either edge ratio.

**Referee point.** [REV-P 6.2, applied by INT31] Checked by REV-P: each of the 34 class tables is invariant under x ↦ −x,
x ↦ 1/x and the partner map x ↦ (x + 1)/(x − 1), and contains none of 0, 1, −1; cond8 and cond32 close both
members exactly when s ≡ 2 (mod 4). So `closed()` is partner-invariant and Φ is a function of π mod 2³·Π_{q∈Q} q,
invariant under π ↦ −π, π ↦ π̄ and r ↔ s. A second program found no member disagreement among the 1.96·10⁷ pairs
with N ≤ 10⁸. The primes 7, 17, 31, 47 are already in modp_classes.txt.

## 2. Theorem P0: the locally soluble ratios have density zero

**Theorem P0.** The number of coprime m > n ≥ 1 with m ≤ H for which the forced class c lies in Sel²(E′) is
≪ H²/√log H. Hence for all ratios m : n outside a set of density zero, c ∉ Sel²(E′), D_c has no point over some
ℚ_p, and no magic square of squares has edge ratio m : n.

*Proof.* By r30 PROOF.md Theorem 1, c ∈ Sel² forces (P5): every p ≡ 5 (mod 8) divides b = m² + n² to an even
power. The number of pairs (m, n) with m² + n² = B is r₂(B), and B ≤ 2H² [REV-P 6.2: "≤ 4τ(B)" deleted, not used, applied by INT31]. Let h(B) = r₂(B)/4 restricted to
B whose primes ≡ 5 (mod 8) occur to even powers and whose primes ≡ 3 (mod 4) occur to even powers (otherwise r₂ = 0).
Σ h(B) B^{−s} = ζ_{ℚ(i)}-type Euler product whose logarithm is Σ_{p≡1(8)} 2p^{−s} + (holomorphic for Re s > ½), which equals
½ log(ζ(s)L(s, χ₋₄)L(s, χ₈)L(s, χ₋₈)) plus a function holomorphic on Re s > ½ [REV-P 6.2, applied by INT31]. Selberg–Delange (Tenenbaum, *Introduction to analytic and probabilistic number theory*, Part
II, Chapter 5) gives Σ_{B≤x} h(B) ≍ x/√log x. With x = 2H² this is the bound. ∎

[REV-P 6.2, applied by INT31] This is the bound of MS.md §8.2 (R-085-DENS; a special case of
Loughran–Smeets 2016, Theorem 1.2, with Δ = 1/2), restated for the set where c ∈ Sel²(E′); that set lies inside
the set MS.md counts. It is stated only for the framing.

This is routine and is stated only to make the framing honest: positive proportions are about tier A.

## 3. Statements

Let 𝒯(X) be the number of tier-A classes with N ≤ X, and for a set of classes 𝒦 let 𝒯_𝒦(X) count those in 𝒦.

- 𝒦_B: classes of F ∩ tier A with s ≡ 4 (mod 8).
- 𝒦_B′: tier-A classes with S := {p ≡ 5 (8) : p | N} non-empty, (d/p) = 1 for every p ∈ S (d = squarefree part of
  N), and (−1)^{s/4 + Σ_{p∈S} e_p/2} = −1 (e_p = v_p(N)).
- 𝒦_OP: tier-A classes with S non-empty, (2d/p) = 1 (equivalently (d/p) = −1) for every p ∈ S, and
  (−1)^{Σ_{p∈S} e_p/2} = −1.

**Theorem P.** [REV-P 6.2, applied by INT31] Order tier-A partner classes by N = r² + s² = (m² + n²)/2. 𝒯_{𝒦_B}(X)/𝒯(X) → κ_B = ½ Π_{p≡5(8)} (p² − 1)/(p² + 1) as X → ∞. Every class of 𝒦_B carries no
magic square of squares (Theorem B, Corollaries 2 and 4). So the lower density of tier-A partner classes with no
magic square is at least 0.4533.

**Theorem P′.** 𝒯_{𝒦_B ∪ 𝒦_B′}(X)/𝒯(X) → ½ Π_{p≡5(8)} p²/(p² + 1) = 0.4765, and every class of 𝒦_B′ carries no
magic square (Theorem B′, with its Selmer hypothesis proved in LAWS.md §1, and Corollary 2's argument).

**Theorem P″.** 𝒯_{𝒦_B ∪ 𝒦_B′ ∪ 𝒦_OP}(X)/𝒯(X) → 0.5210. Every class of 𝒦_OP carries no magic square, modulo the
one outlined step of LAWS.md §2.4.

## 4. Proof of Theorem P

### 4.1 The 2-adic part: every supported ideal has norm ≡ 1 (mod 8)

**Lemma 2.** If 𝔞 satisfies (S_A), then N𝔞 ≡ 1 (mod 8), s ≡ 0 (mod 4), and the tier-A 2-adic tests (cond8, cond32)
pass. Hence Φ₂ ≡ 1 on all ideals counted by 𝒯 (this is "ρ₂ = 1").
*Proof.* p ≡ 1 (8) and p² ≡ 1 (8) for p ≡ 5 (8), so N ≡ 1 (mod 8); with r odd, r² + s² ≡ 1 (mod 8) gives 4 | s.
r30 proportion/rho2.txt (exhaustive mod 256) shows the 2-adic tests fail on either member exactly when
s ≡ 2 (mod 4). ∎

### 4.2 The sign as a Hecke character

Let G be the group of residues x = u + iv ∈ (ℤ[i]/16)^× with u odd, 4 | v, modulo ±1. By the additivity lemma
(r30 PROOF.md §9: for u, u′ odd and 4 | v, v′, the imaginary part of the product is ≡ v + v′ (mod 8) up to the
sign of the odd part), λ(x) = (−1)^{v/4} is a character of G.

**Lemma 3.** For 𝔞 coprime to 2 with N𝔞 ≡ 1 (mod 8), let π be its normalised generator (r odd, s even). Then
4 | s and λ(𝔞) := (−1)^{s/4} is multiplicative. On prime ideals: λ(𝔭) = (2/p)₄ for p ≡ 1 (mod 8) (Gauss's
criterion, PROOF.md §9) and λ(𝔭²) = −1 for p ≡ 5 (mod 8) (PROOF.md §13: π_j² has imaginary part ≡ 4 (mod 8)).
λ extends to a character of the ray class group Cl_{(16)} of ℚ(i); fix one extension, still called λ. ∎

Let χ₈(𝔞) = (2/N𝔞) (Jacobi symbol). It is a ray class character of conductor dividing (1 + i)^5, and χ₈(𝔭) = 1
exactly for 𝔭 over p ≡ 1 (mod 8) among odd degree-one primes. Its kernel H₈ ⊂ Cl_{(16)} is the set of classes
with N ≡ 1 (mod 8). By Lemma 2, every ideal counted lies in H₈, and λ restricted to H₈ is non-trivial (λ(𝔭) = −1
for 17 = 1² + 4², and λ(𝔭) = +1 for 73 = 3² + 8²) [REV-P 6.2, applied by INT31].

### 4.3 Selberg–Delange for the support

Let g_F (resp. g_A) be the indicator of: coprime to 2, primitive, and (S_F) (resp. (S_A)). These are multiplicative
over rational primes. For a ray class character ψ of modulus 𝔪 put S_g(X; ψ) = Σ_{N𝔞≤X} g(𝔞) ψ(𝔞).

**Lemma 4.** Fix 𝔪 and ψ.
- (a) If ψ ∈ {1, χ₈}, then S_g(X; ψ) = S_g(X; 1) ~ C_g X/√log X with C_g > 0, and
  C_{g_A}/C_{g_F} = Π_{p≡5(8)} (1 + 2/(p² − 1)) = Π_{p≡5(8)} (p² + 1)/(p² − 1).
- (b) Otherwise S_g(X; ψ) ≪ X (log X)^{−3/2}.

*Proof.* The Dirichlet series F_ψ(s) = Σ g(𝔞) ψ(𝔞) N𝔞^{−s} is an Euler product over rational primes. Its logarithm
is Σ_𝔭 ψ(𝔭) N𝔭^{−s}, summed over degree-one 𝔭 over p ≡ 1 (mod 8), plus a function holomorphic and bounded on
Re s ≥ ½ + ε (the terms from 𝔭𝔭̄, from 𝔭^k with k ≥ 2, and from p ≡ 5 (mod 8), which enter only through N𝔭² = p²).
Since χ₈(𝔭) = 1 exactly on these 𝔭,

    Σ_{𝔭 | p≡1(8)} ψ(𝔭) N𝔭^{−s} = ½ Σ_{𝔭∤2} (ψ(𝔭) + ψχ₈(𝔭)) N𝔭^{−s} + (holomorphic) ,

so F_ψ(s) = L(s, ψ)^{1/2} L(s, ψχ₈)^{1/2} G_ψ(s) with G_ψ holomorphic and non-vanishing on Re s > ½ + ε. [REV-P 6.2, applied by INT31] Put a_n(ψ) = Σ_{N𝔞 = n} g(𝔞)ψ(𝔞). It is multiplicative on ℕ, |a_n(ψ)| ≤ τ(n), and for a prime
p, a_p(ψ) = 1[p ≡ 1 (mod 8)]·(ψ(𝔭) + ψ(𝔭̄)), a class function of Frob_p in the ray class field K_𝔪 of ℚ(i), which
is Galois over ℚ because 𝔪 is a rational integer. So a(ψ) is a frobenian multiplicative function (Loughran–Matthiesen,
J. Eur. Math. Soc. 26 (2024), Definitions 2.1, 2.6, 2.7 [numbers corrected in 0.9.1]). Its mean is ½ if ψ ∈ {1, χ₈} and 0 otherwise (by Chebotarev in
K_𝔪, the primes over p ≡ 1 (mod 8) are equidistributed in H₈, and ψ ∉ {1, χ₈} is non-trivial on H₈). Their Lemma 2.8
gives Σ_{n≤x} a_n(ψ) = c_ψ x (log x)^{m−1} + O(x (log x)^{m−2}) with m the mean, and c_1 > 0. Hence (a) with
C_g = c_1, and (b) in the weaker form S_g(X; ψ) ≪ X/log X, which is all that is used. For (a): on the
support, χ₈ ≡ 1, so S_g(X; χ₈) = S_g(X; 1) identically. [Wording corrected in 0.9.1: for a
frobenian function the Euler product converges only conditionally.] Since a(1) ≥ 0 has mean ½ ≠ 0, the constant C_g is
positive by the last sentence of Loughran–Matthiesen's Lemma 2.8, which gives it as a convergent Euler product. The two supports differ only at p ≡ 5 (mod 8), where g_A adds the primitive
ideals 𝔭^{2k} and 𝔭̄^{2k} (k ≥ 1) and ψ(𝔭^{2k}) = 1 for ψ ∈ {1, χ₈}; the local factor is
1 + 2 Σ_{k≥1} p^{−2k} = (p² + 1)/(p² − 1). ∎

### 4.4 The congruence conditions

**Lemma 5.** Let 𝔪 = 2^K Π_{q∈Q} q^J. Let Ψ be a function of the normalised generator π that factors as
Ψ = Ψ₂ · Ψ_odd with Ψ₂ depending on π mod 2^K and Ψ_odd = Π Φ_q as in (C). Then for g ∈ {g_A, g_F}

    Σ_{N𝔞≤X} g(𝔞) Ψ(π_𝔞) = δ_odd(g) · ⟨Ψ₂⟩_{H₈} · S_g(X; 1) (1 + o(1)),

where ⟨Ψ₂⟩_{H₈} is the average of Ψ₂ over the residues x = u + iv mod 2^K with u odd, v even and N(x) ≡ 1 (mod 8),
and δ_odd(g) is a product over q ∈ Q of local densities that **does not depend on whether g = g_A or g_F**.

*Proof.*
- *Normalisation.* The class of 𝔞 in Cl_𝔪 = (ℤ[i]/𝔪)^×/μ₄ determines π mod 𝔪 up to ±1 once we pick the
  representative ≡ ±1 (mod 2); Ψ is invariant under π ↦ −π. So for 𝔞 coprime to Q, Ψ(π_𝔞) is a function on Cl_𝔪.
- *Primes q ∈ Q dividing 𝔞.* Inert q (≡ 7 mod 8) never divide a supported 𝔞. A split q (≡ 1 mod 8) may; split
  the sum by (j, side) with 𝔮^j ∥ 𝔞 or 𝔮̄^j ∥ 𝔞 (primitivity forbids both). For fixed (j, side), 𝔞 = 𝔮^j 𝔞′ with
  𝔞′ coprime to q, and Φ_q(π) is a function of the class of 𝔞′ in Cl_𝔪 (the generator of 𝔮^j is fixed). The
  sums with j > j₀ are bounded by Σ_{j>j₀} q^{−j} S_g(X/q^j; 1) ≪ q^{−j₀} X/√log X uniformly, so the
  decomposition converges uniformly and it suffices to treat finitely many (j, side).
- *Fourier expansion.* On Cl_𝔪 write the resulting function as Σ_ψ â(ψ) ψ. By Lemma 4 only ψ ∈ {1, χ₈} contribute
  to the main term, and since both give S_g(X; 1), the main term is (â(1) + â(χ₈)) S_g(X; 1) =
  (average over H₈ of the function) · S_g(X; 1), since â(1) + â(χ₈) = |Cl_𝔪|^{−1} Σ_x f(x)(1 + χ₈(x)) and
  [Cl_𝔪 : H₈] = 2 [REV-P 6.2, applied by INT31].
- *Factorisation.* χ₈ has 2-power conductor, so H₈ = H₈,₂ × (odd part) under Cl_𝔪 ≅ (2-part) × (odd part) / μ₄,
  and the average over H₈ factors as ⟨Ψ₂⟩_{H₈} times the plain average of Ψ_odd (with the j-weights). The odd
  averages involve only q ∈ Q, where (S_A) and (S_F) agree (no q ∈ Q is ≡ 5 mod 8), and the j-weights come from
  the local factor at q, which is the same for g_A and g_F. So δ_odd(g_A) = δ_odd(g_F). ∎

(The μ₄-quotient couples the 2-part and the odd part of a character, but Ψ is a function of the normalised
generator, which is a 2-adic choice; the factorisation above is of the function on (ℤ[i]/𝔪)^× before taking the
quotient, as in r30 POSITIVE_PROPORTION.md Step 3.)

### 4.5 Conclusion

- 𝒯(X): Ψ = Φ (tier-A tests) with g_A. By Lemma 2, Φ₂ = 1 on H₈, so ⟨Φ₂⟩_{H₈} = 1. [REV-P 7.2, applied by INT31] δ_odd > 0, because π ≡ 1 (mod q) passes the test at every q ∈ Q (no table contains 1, and the test
  is skipped when q | s).
- 𝒯_{𝒦_B}(X): Ψ = Φ · 1_{s≡4 (8)} with g_F. Here 1_{s≡4(8)} = (1 − λ)/2 on H₈, and λ is a non-trivial character of
  the 2-part of H₈ (Lemma 3), so ⟨1_{s≡4(8)}⟩_{H₈} = ½ exactly.
- [REV-P 6.2, applied by INT31] Classes with N a square number O(√X log X) and are removed at no cost.

Therefore 𝒯_{𝒦_B}(X)/𝒯(X) → ½ · δ_odd C_{g_F}/(δ_odd C_{g_A}) = ½ Π_{p≡5(8)} (p² − 1)/(p² + 1). ∎

## 5. Proof of Theorems P′ and P″

**Splitting off the 5-part.** Write 𝔞 = 𝔟 𝔞′ with 𝔟 the part at primes ≡ 5 (mod 8) (a product of 𝔭^{2k} or 𝔭̄^{2k})
and 𝔞′ supported on primes ≡ 1 (mod 8). Put P = N𝔟 = Π_{p∈S} p^{e_p}. For fixed 𝔟, the classes with that 5-part are
counted by g_F applied to 𝔞′ (norm ≤ X/P), with Ψ shifted by the fixed generator of 𝔟; the odd and 2-adic averages
are unchanged by the shift (averages over a coset of the same subgroup). The tail over P > Y contributes
≪ Σ_{P>Y} (2^{ω(P)}/P) X/√log X + X^{3/4+ε} (split at P = √X), which tends to 0 relative to 𝒯(X) as Y → ∞,
uniformly in X; this justifies exchanging the limit and the sum over 𝔟 (dominated convergence).

**The conditions as characters of 𝔞′.** For p ∈ S, d = sqf(N) is the squarefree part of N′ = N𝔞′ (p ∤ N′), so
(d/p) = (N′/p) = χ_p(𝔞′) with χ_p := (·/p) ∘ N, a ray class character of conductor p that is non-trivial on H₈
(it takes both values on primes over ℓ ≡ 1 (mod 8)). The sign is λ(𝔞) = λ(𝔟)λ(𝔞′) with λ(𝔟) = (−1)^{Σ e_p/2}
(Lemma 3).

**Independence.** For distinct p ∈ S, the characters χ_p (conductor p) and λ (2-power conductor) are independent on
H₈: a product λ^ε Π_{p∈T} χ_p lies in {1, χ₈} only if ε = 0 and T = ∅, by comparing conductors. So by Lemma 4 and
Lemma 5, among classes with 5-part 𝔟 the events "(N′/p) = ε_p for p ∈ S" and "λ(𝔞′) = ±1" have joint limiting
frequency 2^{−|S|−1} for each choice of signs.

**Theorem B′ classes.** Theorem B′ (LAWS.md §1) gives ⟨c, s0⟩ = λ(𝔞′) when every (N′/p) = 1. So the closed share
among classes with 5-part 𝔟 is ½ · 2^{−|S|}. Summing with the local weights of Lemma 4 (each p ∈ S with e_p = 2k
weighs 2p^{−2k} relative to S = ∅):

    𝒯_{B∪B′}/𝒯 → [½ Π_{p≡5(8)} (1 + ½ · 2/(p² − 1))] / Π_{p≡5(8)} (1 + 2/(p² − 1)) = ½ Π_{p≡5(8)} p²/(p² + 1).

**OP-law classes.** The OP law (LAWS.md §2) closes the class when every (N′/p) = −1 and (−1)^{Σ e_p/2} = −1; the
latter depends only on 𝔟. The share with 5-part 𝔟 is 2^{−|S|} 1_{Σ e_p/2 odd}, and summing:

    κ_OP = ½ [Π (1 + 1/(p² − 1)) − Π (1 − 1/(p² + 1))] / Π (1 + 2/(p² − 1))
         = ½ [Π p²/(p²+1) − Π p²(p²−1)/(p²+1)²] = 0.04449.

The two sets are disjoint (all (N′/p) = +1 versus all −1, with S ≠ ∅). ∎

**What is left over.** [REV-P 6.2, applied by INT31] Classes not reached by the three laws: F with s ≡ 0 (mod 8)
(0.4533); classes with S ≠ ∅, every (d/p) = +1 and B′ sign +1 (0.0232); classes with S ≠ ∅, every (d/p) = −1 and
Σ e_p/2 even (0.0018); classes with mixed (d/p) (0.0007). Total 0.4790 = 1 − 0.5210. Raising κ means a law on F with
s ≡ 0 (mod 8): see LAWS.md §3 and STRUCTURE.md.

## 6. Ordering by height (outline)

Ordering by H = max(m, n) (or by max(r, s)) instead of N replaces the disc N(π) ≤ X by a region of the plane that
is a finite union of sectors scaled by H. Twisting Lemma 4 by the Größencharacters ψ_k(π) = (π/|π|)^{4k} (k ≠ 0)
gives series holomorphic on Re s = 1 with the same structure, so arg π is equidistributed in every class of Lemma 5
(Hecke). The sector conditions therefore multiply 𝒯 and 𝒯_𝒦 by the same factor, and κ is unchanged. Not written
in detail.

## 7. What a referee must check

1. Lemma 1 and the definition of tier A: every test in gen_census1000.py `closed()` is a support condition or a
   congruence condition of the stated shape, invariant under π ↦ −π, π̄; the primes of modp_classes.txt are all
   ≡ ±1 (mod 8).
2. Lemma 2 and r30 rho2.txt (2-adic tests ⇔ s ≡ 0 (mod 4)).
3. Lemma 3: λ is a character of G (the additivity lemma) and its values on primes.
4. Lemma 4: the Selberg–Delange input (zero-free region, growth, the form ζ^z G̃), and the local factor at
   p ≡ 5 (mod 8).
5. Lemma 5: the treatment of q ∈ Q dividing 𝔞 and the factorisation of the H₈-average.
6. §5: dominated convergence over the 5-part, and the independence of λ and the χ_p.
7. That Theorem B, Corollaries 2 and 4 (r30 PROOF.md) and LAWS.md §1–§2 are correct; Theorem P inherits their
   status.

## 8. References used

- G. Tenenbaum, *Introduction to analytic and probabilistic number theory*, Part II, Chapter 5 (Selberg–Delange).
- J.-P. Serre, "Divisibilité de certaines fonctions arithmétiques", Enseignement Math. 22 (1976) (frobenian
  supports); R. W. K. Odoni (same circle of ideas). Not opened this round; quoted.
- Hecke L-functions of imaginary quadratic fields: zero-free regions and equidistribution in sectors (Hecke);
  standard, not opened.
- Gauss's quartic criterion for 2: as in r30 PROOF.md §9.
- [REV-P 6.2, applied by INT31] D. Loughran, L. Matthiesen, Frobenian multiplicative functions and rational points in
  fibrations, J. Eur. Math. Soc. 26 (2024) 4779–4830 (arXiv:1904.12845), Definitions 2.1, 2.6, 2.7 [numbers corrected in 0.9.1], Lemma 2.8
  (read in the arXiv text by REV-P).
