Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (the "wall" session); source file `r30/op/OP_ANALOGUE.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# The opposite-parity analogue of Theorem B: local terms and the Selmer criterion

AI-written and unreviewed. Status words are no stronger than what is shown. Nothing here was pushed or sent.

## Setting

- m : n coprime, of opposite parity. Let e be the even one, with 4 | e (tier A forces mn ≡ 0 mod 4).
- N = m² + n² ≡ 1 (mod 8). a = m² − n² is odd: a ≡ 1 (mod 8) if n is even, and a ≡ −1 (mod 8) if m is even.
- d = sqf(N) ≡ 1 (mod 8), with N = d f² and f odd.
- E′: y² = Π(x − e_i), with e = (−2Nm²n², −2Nm⁴, −2Nn⁴).
- Classes in (x − e1, x − e2, x − e3) coordinates: c = (1, 2d, 2d) and s0′ = (2d, 1, 2d).
- D_c (with x = u² + e1, z = 1): u² + 2Nam² = 2d v² and u² − 2Nan² = 2d w².
- Q_r: v² − w² = d f⁴ a z², which has the global point P_r = (f m², f n², 1).
- The claim from round 29 §3: ⟨c, s0′⟩ = Π_v T_v, where T_v = (L(P_v), 2d)_v, L = (v + w − fNz)(v − w − faz), and
  P_v ∈ D_c(ℚ_v) is any local point.
  - This is Cassels' formula with the tangent lemma, exactly as for Theorem B (PROOF.md §5).
  - Its application to s0′ (which cone carries s0′) is not re-derived here. It was checked numerically: 11/11 ratios
    per place in round 29, and 44/44 product values against r27's cassels_own.

## Lemma 1: a parametrisation that gives every local term in closed form

On Q_r, put X = v + w and Y = v − w, so XY = f² N a z². Every point with X ≠ 0 and z = 1 is X = fNt, Y = fa/t for
one t ∈ K^×, and t = 1 is P_r.

1. (X − fNz)(Y − faz) = XY − z(faX + fNY) + f²Na z² = −z(faX + fNY − 2f²Na z) on Q_r.
   - The bracket is the tangent l_r of Q_r at P_r, so L = −z·l_r on Q_r. This is the OP form of PROOF.md §6, Step 2.
2. At X = fNt and Y = fa/t, L = f²Na (t − 1)(1/t − 1) = −f² N a (t − 1)²/t.
3. From v = f(Nt + a/t)/2, using 2d f² = 2N and 4am² = 2a(N + a):

       u² = 2d v² − 2Nam² = N G(t) / (2t²),   G(t) = N²t⁴ − 2a²t² + a² = (Nt² − a)² + 4a n² t² = (Nt² + a)² − 4a m² t².

So D_c(ℚ_v) with z = 1 and X ≠ 0 corresponds to t ∈ ℚ_v^× with 2N·G(t) ∈ ℚ_v^{×2}, and

    T_v = (−N a t, 2d)_v.                                   (★)

Checked by verify_op_t.py (vt.txt): at each place, local points come from random t and from the proofs' t, and every
sampled value of (★) agrees with the predictions below. See the numerical section.

## Proposition 2: the 2-adic term is (−1)^{e/4}

- d ≡ 1 (mod 8) is a 2-adic square, so (·, d)_2 = 1. Also (−1, 2)_2 = 1, and N ≡ 1 and a ≡ ±1 (mod 8) give
  (N, 2)_2 = (a, 2)_2 = 1. So by (★), T_2 = (t, 2)_2.
- For a 2-adic unit t, (t, 2)_2 = 1 if t ≡ ±1 (mod 8), and −1 if t ≡ ±3 (mod 8). Equivalently, it is 1 if t² ≡ 1
  (mod 16) and −1 if t² ≡ 9 (mod 16).
- **Case n even** (e = n, ν = v_2(n) ≥ 2, n = 2^ν n′). Put A = Nt² − a. For a unit t, Nt² runs over all of 1 + 8ℤ_2
  (since N ≡ 1 mod 8), so A runs over all of 8ℤ_2.
  - G = A² + 4a n² t², and the second term has valuation 2 + 2ν.
  - Choose A = 2^{1+ν} A′ with A′ odd (possible because 1 + ν ≥ 3). Then G = 2^{2+2ν}(A′² + a n′² t²).
  - Here A′² + a n′² t² ≡ 2 (mod 8), so v_2(G) = 3 + 2ν is odd. Choosing A′ mod 16 makes A′² + a n′² t² ≡ 2
    (mod 16), so 2G is a square, and then u exists (N is a 2-adic square).
  - Then t² = (A + a)/N with a ≡ N ≡ m² (mod 16), because n² ≡ 0 (mod 16).
    - If 8 | n, then A ≡ 0 (mod 16), so t² ≡ 1 and T_2 = 1.
    - If n ≡ 4 (mod 8), then A ≡ 8 (mod 16), so t² ≡ 9 and T_2 = −1.
  - t ≠ 1, since t = 1 gives A = 2n², of valuation 1 + 2ν ≠ 1 + ν.
- **Case m even** (e = m): the same argument with A = Nt² + a, −a in place of a, and m in place of n, using the third
  form of G.
- Cassels' local term does not depend on the local point, so T_2 = (−1)^{e/4}. ∎

## Proposition 3: the term at p | d is (2/p)₄

- Here p^k ∥ N with k odd, and p ≡ 1 (mod 8) (tier A puts odd powers only on such primes). Write d = p d″.
- **A point.** Choose a unit t with 2t² ≡ 1 (mod p); this is possible since (2/p) = 1. Then G ≡ a²(1 − 2t²) (mod p^{2k}).
  - Adjusting t mod p² gives v_p(1 − 2t²) = 1, with any unit part.
  - So v_p(2NG) = k + 1 is even, and its unit part can be made a square. This gives a point of D_c(ℚ_p).
- **The value.** By (★), T_p = (−p^k N′ a t, 2p d″)_p with N′ = N/p^k. This equals (2d″/p)(−N′at/p), since k is odd
  and (−1/p) = 1.
  - (2/p) = 1.
  - a ≡ 2m² (mod p), because n² ≡ −m², so (a/p) = 1.
  - N′ = d″ f′² (with f = p^{(k−1)/2} f′), so (N′/p)(d″/p) = 1.
  - (t/p) = (t²/p)₄ = (2⁻¹/p)₄ = (2/p)₄.
- So T_p = (2/p)₄. ∎

## Proposition 4: the term at p ≡ 5 (mod 8) is 1 when (2d/p) = 1

- Here p^k ∥ N with k even (tier A), so p ∤ d, and 2d is a p-unit.
- By (★), T_p = (2d/p)^{v_p(Nat)}, which is 1 when (2d/p) = 1. ∎
- (This needs only that D_c(ℚ_p) ≠ ∅, i.e. c ∈ Sel². That holds in every sample, 0 exceptions in the recount, but an
  OP version of Theorem 1 is not written.)

## The product (Gauss)

- Let π = x + iy be the one of m + in and n + im whose imaginary part is the even number e. Write π = unit · Π π_j over the
  Gaussian primes, each normalised so that π_j = a_j + i b_j with a_j odd and b_j even.
  - For p ≡ 1 (mod 8): 4 | b_j, and (2/p)₄ = (−1)^{b_j/4} (Gauss's criterion, PROOF.md §9).
  - For p ≡ 5 (mod 8): b_j ≡ 2 (mod 4). Since gcd(m, n) = 1, p enters as π_j^k (never π_j π̄_j), with k even.
    π_j² has imaginary part 2a_j b_j ≡ 4 (mod 8) and an odd real part.
  - The additivity lemma of PROOF.md §9 (for a, c odd and b, d ≡ 0 mod 4, the imaginary part of (a + ib)(c + id) is
    ≡ b + d mod 8) then gives

        (−1)^{e/4} = Π_{p ≡ 1 (8)} (2/p)₄^{k_p} · (−1)^{Σ_{p ≡ 5 (8)} k_p/2}.

- So Π_v T_v = (−1)^{e/4} · Π_{p | d} (2/p)₄ = (−1)^{Σ_{p ≡ 5 (8)} k_p/2}, if the remaining places give 1.
  - Places p ∤ 2N: round 29 observed T_p = 1 at every sampled place, and verify_op_t.py samples only 2 and p | N.
  - These places are **not proved here**. The route is that of PROOF.md §8(i)–(ii): show L(P) is a p-unit at a
    suitable point, using (★) with t a unit and t ≢ 1.
- This gives round 29's sign law ⟨c, s0′⟩ = (−1)^{Σ_{p≡5(8)} k_p/2}, modulo:
  - the claim in the Setting (the Cassels formula for s0′);
  - the places p ∤ 2N;
  - c ∈ Sel².

## Proposition 5: the Selmer criterion, "only if" at p ≡ 5 (mod 8)

**Claim.** If p ≡ 5 (mod 8), p^k ∥ N with k ≥ 2 even, and (2d/p) = −1, then D_{s0′}(ℚ_p) = ∅. So s0′ ∉ Sel²(E′).

**The curve.** D_{s0′} is x − e1 = 2dU², x − e2 = V², x − e3 = 2dW². Homogenised:

    V² − 2dU² = 2Nam² Z²,   U² − W² = a f² n² Z².

**Proof.**
- Take a primitive integral point. If p | Z, then mod p we get V² ≡ 2dU² and U² ≡ W². Since 2d is a non-residue, this
  forces U ≡ V ≡ W ≡ 0, contradicting primitivity. So Z is a unit; take Z = 1.
- The form V² − 2dU² is anisotropic mod p, and its value has valuation k. So min(v(U), v(V)) = k/2, and v(U), v(V) ≥ k/2.
- The second equation has valuation k on the right (v_p(f) = k/2). If v(W) < k/2, the left side would have valuation
  2v(W) < k, which is impossible. So v(W) ≥ k/2.
- Write U = p^{k/2}U₁, V = p^{k/2}V₁, W = p^{k/2}W₁ with U₁, V₁, W₁ ∈ ℤ_p. Exactly,
  V₁² − 2dW₁² = (V² − 2dW²)/p^k = 2a(Nm² + d f² n²)/p^k = 2a N N′, with N′ = N/p^k. This has valuation k ≥ 2, and the
  form is anisotropic, so V₁ ≡ W₁ ≡ 0 (mod p).
- Then U₁² = W₁² + a f′² n² ≡ a f′² n² ≡ 2m²·f′²·(−m²) = −2(m² f′)² (mod p), using a ≡ 2m² and n² ≡ −m². Here
  f′ = f/p^{k/2} and m are units.
- But (−2/p) = −1 for p ≡ 5 (mod 8). So no U₁ exists. ∎

**The "if" direction** (s0′ ∈ Sel² when (2d/p) = 1 for every p ≡ 5 (mod 8) dividing N) is **not proved here**.
- It needs D_{s0′}(ℚ_v) ≠ ∅ at 2, ∞, p | amn and p | N.
- At p ≡ 5 (mod 8) the reduction is singular: the pencil's two singular members coincide, because N′ = d f′². So
  Hasse–Weil does not apply directly, and a lifting argument is needed.
- Evidence: s0_local.py found local points at every bad place whenever the criterion holds. The repository's
  full_selmer2 agrees with the criterion on 44/44 random OP survivors (round 29) and on 14/14 in vop5.

## How much the analogue adds, with partners counted

- Theorem B′ needs (d/p) = 1 for every p ≡ 5 (mod 8) dividing N. The analogue needs (2d/p) = 1, i.e. (d/p) = −1,
  for every such p. Theorem B needs no such p at all.
  - The two members of a partner class share N: for the odd member m : n, (m² + n²)/2 = R² + S², which is the OP
    member's N.
  - So a class gets a −1 from the analogue only when B and B′ say nothing.
- Heuristic share of partner classes where the analogue gives −1: 0.0445. This uses independent local factors at
  p ≡ 5 (mod 8), with weights (p−1)/(p+1) for k = 0 and 2(p−1)p^{−k}/(p+1) for even k ≥ 2, sign (−1)^{k/2}, and ½ for
  each (d/p).
- Observed in the recount: 3/120, 3/120 and 7/100, i.e. 13/340 = 3.8%. It never overlapped a B/B′ −1.
- B ∪ B′ ∪ analogue, heuristic: 0.4758 + 0.0445 = 0.520. Observed: (63 + 69 + 53)/340 = 54.4%.

## Numerical checks (this round)

- **verify_op_t.py → vt.txt.** For 5 random OP survivors (both parity cases, one with e ≡ 4 mod 8; the 6th was cut off by a 900 s timeout), at 2 and at every p | N, it sampled local points from random
  t and from the proofs' t. Every sampled value of (★) matched the prediction: (−1)^{e/4} at 2, (2/p)₄ at p | d, 1
  otherwise.
- **s0_local.py → s0_local.txt.** For the 4 round-29 ratios with s0′ ∉ Sel, the only place without a local point of
  D_{s0′} is the p ≡ 5 (mod 8) prime with (2d/p) = −1 (5, 5, 13, 5).
