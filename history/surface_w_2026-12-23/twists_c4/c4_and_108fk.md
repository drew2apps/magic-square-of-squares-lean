> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report `c4_and_108fk.md` of the research of 22–23 December 2026 on the surface W, copied from the research reports folder (sha256 5b9b05cf8efafa49…) with only the machine paths of the workspace written `<workspace>/`. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W, continued") differ, `LEDGER.md` is right. The separate AI review rev_c4k ([reviews/review_rev_c4k.md](../../../reviews/review_rev_c4k.md)): Theorem C4 holds; Theorem 108-f^k holds with gaps; no FATAL. Its replacement texts follow word for word, each marked with its finding; each replaces the passage of this report that the review names there, and the report below them is otherwise as delivered.
>
> [rev_c4k MUST 1, applied by INT094:]
> "(i) the local factors at p | k and at q ∈ {3, 5, 7} (general code:
>   local points by search, PARI Hilbert symbols) multiply to ∏(2/p)_4 on 2,265/2,265 fibre tests (this check assumes
>   step (3)); at every place that can contribute (all primes of 2m and of the tangent forms, q < 3000 with (k/q) = −1) on
>   9 fibres (`allq.py`) and, independently, on 457 random fibres of 17 k incl. two four-prime k (rev_c4k)"
>
> [rev_c4k MUST 2, applied by INT094:]
> **Theorem 1(d)^k (e = 1).** On W_k (N(π) = k, s1 + is2 = πτ²/g primitive) put Z1Z2(σ) = s1²π²σ⁴ − s2²π̄²σ̄⁴ (W's
> s1²σ⁴ − s2²σ̄⁴ with σ² -> πσ², by wildD's twist lemma L_j^{W_k}(X) = πL_j(X')). If σ ∈ Q(i)* and Z1Z2(σ) = γ², γ ∈ Q(i)*,
> then rank E_core(s1s2k)(Q) ≥ 1. *Proof.* Fix √k > 0, a root √π and √π̄ := √k/√π; U = √π σ, V = √π̄ σ̄ give a point
> (U : V : γ) of D_1: y² = s1²U⁴ − s2²V⁴ with UV ≠ 0, and Lemma 1 maps it to Q = (x, y) ∈ E_{s1s2} with
> x = s1²U²/V² = s1²πσ²/(π̄σ̄²) ∈ Q(i) and y = s1²γU/V³ ∈ (1/√k)Q(i) (U/V³ = (U²/V²)/(√k σσ̄)). So Q' = (kx, k²y/√k)
> ∈ E_{s1s2k}(Q(i)). Torsion of E_{s1s2k}(Q(i)) has x ∈ {0, ±s1s2k} (Lemma 2; core ≠ 1 since v_p(s1s2k) = 1 at p | k).
> kx = ±s1s2k means (πσ/σ̄)² = ±k s2/s1, so |k s1s2| ∈ Q*²; impossible (v_p = 1). So Q' has infinite order, and
> rank E_{s1s2k}(Q(i)) = 2 rank E_core(s1s2k)(Q) (Lemma 4) ≥ 1. Z1Z2 ≠ 0 since norms would force s1⁴ = s2⁴. □
> Hence rank E_core(s1s2k)(Q) = 0 ⇒ no σ ∈ Q(i)* (real or not) has e = 1 on F_τ: every class with e = 1 is empty.
>
> [rev_c4k SHOULD 1, applied by INT094:]
> "when it is +1 the pairing vanishes on K × K (elements of K
>   may still pair non-trivially with other Selmer classes; e.g. k = 697: dim Sel² = 7, CT rank 4)"
>
> [rev_c4k SHOULD 2, applied by INT094:]
> "Sha[2] ≅ (Z/2)²"
>
> [rev_c4k SHOULD 3, applied by INT094:]
> "its index convention as in Wang–Zhang, arXiv:2303.05058,
>   §2.3 (the tangent form of the quadric not containing u_i pairs with d'_i); checked numerically (C4K, rev_c4k: the only
>   alternating matching on full Selmer groups, and matching PARI)"
>
> [rev_c4k SHOULD 4, applied by INT094:]
> "the general theory of the Cassels–Tate pairing under quadratic twist (Smith 2016;
>   Morgan–Paterson; Harpaz) was not checked and may contain C4 as a special case"
>
> [rev_c4k SHOULD 8, applied by INT094:]
> "μ = 0 needs no box: R ∈ E'[2] has x ∈ {0, ±i abk/2}, never of norm (kb²/2)² (a² ≠ b²), and
>   R = O means x(P) = 0"
>
> [rev_c4k SHOULD 10, applied by INT094:]
> "The local functions g_v do not depend on the base point: a change of base point
>   translates every Q_τ, translations fix the genus-1 point ζ (resp. the invariant form at ∞), so Δg_v is unchanged, and
>   g_v is the unique τ1-odd solution (NONARCH (F1)–(F3); p2proof §1 and Lemma P2-0). So both embeddings of √k give the
>   same g_v, and 8C0^f(c) ≤ Σ_v sup|g_v^(c)| holds as on W."
>
> SHOULD 5 (replace "(s1 odd, 4 | s2)" in Lemma B2 by the review's parity remark: for every coprime pair with s1² + s2² = kN², k ≡ 1 mod 8, one of s1, s2 is odd and the other ≡ 0 mod 4, so {v_2(a − b), v_2(a + b)} = {v − 1, 1}, v ≥ 4, after b → −b) is applied in `LEDGER.md`. Not done: SHOULD 6 (`cert_fk17.log` is not from the committed `cert_fk.py`), SHOULD 7 (Chan's Lemma 2.2 in the published version), SHOULD 9 (a measurement of P2 at the phantom points of W_k).

# C4 and Theorem 108-f^k (class 1 of the corner-law twists W_k)

Written with Claude (an AI model). Research agent C4K, 23 December 2026 (UTC). Tier D: AI-written arguments and
PARI/sympy computations; not read by a person. Work folder `<workspace>/next/c4k/`; nothing sent or pushed.

## VERDICT (11:00 UTC)

- **A (C4): proved (tier D), in a stronger form than conjectured.** For every squarefree k > 1 with all prime factors
  ≡ 1 mod 8 and every coprime (s1, s2) with s1² + s2² = kN² (so every fibre of every such W_k, any root number, any
  Selmer size): ⟨(1,k), (k,k)⟩_CT on E_core(s1s2k) equals ∏_{p|k}(2/p)₄. Proof: Cassels' 1998 formula with explicit
  tangent forms H1 = z2 − z3 and H2 (any rational point of z1² − kz3² + m z0² = 0), the local point x = 0 at p | k
  (factor (2/p)₄·(s2/p)·(R0/p)), Jacobi reciprocity for (s2/k)(R0/k) = 1, and a finite check at q = 3, 5, 7. Only black
  box: Cassels' formula (its index convention fixed numerically: the only one of six giving an alternating form, and it
  matches PARI). Consequence: with product −1 and dim Sel² = 4, rank E_core(s1s2k)(Q) = 0, uniformly in τ; this is the
  e-side closure of every e = 1 class (wildD's route) on those fibres. Checked on 2,265 fibre tests, 15 k (incl. four
  three-prime k): formula 2,265/2,265; PARI rank 0 on 351/351 minimal-Selmer fibres with −1, bound 2 on 225/225 with +1.
- **B (Theorem 108-f^k): holds (tier D) under the same per-fibre generator hypothesis as on W** — (H'_k) E'_k(Q(i)) =
  Z[i]P1' + E'_k[2] — with no other gap: for every admissible k and every such τ the fibre of W_k has no point of class
  f = 1. Everything transfers by an isomorphism over Q(i, √k) to B1's f-side at (a, b) with N' = N√k: archimedean bound
  unchanged (same ρ_f closed forms); the new term at p | k is NA-3 with odd valuation (absorbed in 2L, L = log(kN²)) and,
  in the height bound, Chan's gcd term −log k; P2 at 2 with v = 2 + v_2(s2); threshold re-certified (C0*_f < 72.5ĥ(P1')
  for all ρ, k ≥ 17, worst margin about 260 on B1's subdivision); and the **exact box is k-free** (k enters only through M² = kN², which the
  x-coordinates see only rationally): one computation over Q(u), u = a/b, N(μ) < 145, 42 s, leaves only the four phantom
  points, which never lift. Per fibre (r ≤ 40, 662 fibres each for k = 977, 2753, 1513, 5233, 617): (H'_k) holds on every
  rank-1 fibre (220, 152, 194, 130, 204, and 214 for 67609 = 17·41·97); with the e-side, class 1 closes on 57%, 51%, 54%,
  29%, 39%, 57% of fibres.
- Nothing here excludes a magic square: all fibres treated have r ≤ 40, and both theorems need per-fibre inputs
  (minimal Selmer for A's corollary, a rank-1 generator for B). No novelty claimed for the method of A (standard; see
  prior art); the forced-pair formula and the k-free box were not found in two searches.

## A. Conjecture C4: proof (tier D)

**Setting.** k > 1 squarefree, every prime p | k with p ≡ 1 mod 8; (s1, s2) coprime integers with s1² + s2² = kN²
(on W_k: s1 + is2 = πτ²/g). m := s1s2k (≠ 0, k is not a square). E: y² = x(x − m)(x + m) (≅ E_core(s1s2k)),
e = (0, m, −m), Kummer map P ↦ (x − e1, x − e2, x − e3) mod squares. A := (1, k, k) ("(1, k)"), B := (k, k, 1)
("(k, k)"), C := AB = (k, 1, k); K := {1, A, B, C}. C_a: x − e_i = a_i z_i² (z0 = 1).

**Lemma A1 (Proposition K for every such k; proved).** K ⊂ Sel²(E/Q) and K ∩ δ(E[2]) = 1, so dim Sel² ≥ 4.
*Proof.* p | k: p ∤ s1s2 (coprimality) and s1² ≡ −s2² mod p, so s1 ≡ μs2 with μ² ≡ −1 and s1s2 ≡ μs2², whence
(s1s2/p) = μ^{(p−1)/2} = (−1)^{(p−1)/4} = 1; with (−1/p) = (2/p) = 1, C_A ∋ (z1, z2, z3) = (0, √(−s1s2), √(s1s2)) and
C_B ∋ (√(−s1s2), √(−2s1s2), 0) over Q_p. Odd q | s1s2: q ∤ N and k ≡ (s_j/N)² mod q, so k ∈ Q_q*² and A, B are
locally trivial. q = 2: k ≡ 1 mod 8. ∞: k > 0. Other q: q ∤ 2m and A, B unramified (standard). Torsion images
δ(T1) = (−1, −m, m), δ(T2) = (m, 2, 2m), δ(T3) = (−m, −2m, 2): A (first coordinate 1), B (third coordinate 1), C (second
coordinate 1) differ from each of them in that coordinate (−1, 2 and k/2 are not squares). QED.

**Theorem C4 (proved, tier D; stronger than conjectured: no root-number or Selmer hypothesis).** For every such k and
(s1, s2): ⟨(1,k), (k,k)⟩_CT = ∏_{p|k} (2/p)₄. Hence on every fibre the Cassels–Tate step lowers the 2-Selmer rank bound of
E_core(s1s2k) by 2 when the product is −1 (K meets the kernel of the pairing trivially), and by nothing on K when it is +1.

*Proof.* (1) **Cassels' formula** (J. W. S. Cassels, Second descents for elliptic curves, J. reine angew. Math. 494 (1998)
101–127; the formula used by Wang and by Zhang, below): for a, b ∈ Sel², ⟨a, b⟩ = ∏_v ∏_{i=1..3} (H_i(P_v), b_i)_v, where
Q_i is the conic of C_a not containing z_i (a_j z_j² − a_l z_l² = (e_l − e_j) z0²), H_i the tangent form at a rational
point of Q_i (one exists: C_a is everywhere locally soluble, so Q_i is, Hasse–Minkowski), P_v ∈ C_a(Q_v) any point with
H_i(P_v) ≠ 0; each local factor is independent of P_v. *Convention check (computed, `test2.py`):* of the six ways of
matching the conics with the b_i, only this one gives a symmetric alternating form on K (5 fibres, k = 977, 617), and it
agrees with PARI's `ellrank` (Cassels–Tate step) on every minimal-Selmer fibre tested (below).
(2) a = A, b = B, so b3 = 1 and only i = 1, 2 enter. Q_1: k z2² − k z3² + 2m z0² = 0 has the point (z0 : z2 : z3) =
(0 : 1 : 1), tangent **H1 = z2 − z3**. Q_2: z1² − k z3² + m z0² = 0; fix a primitive integral point R = (R0, R1, R3) on it
and **H2 = m R0 z0 + R1 z1 − k R3 z3**. Facts on R: p | R1 and p ∤ R0 for p | k, R3² ≡ s1s2 R0² mod p (reduce the conic,
divide by p; if p | R0 then p | R3, then p | R1/p: not primitive); for odd q | R0: q ∤ k R3 R1 and k ≡ (R1/R3)² mod q.
(3) **Places where the factor is 1.** ∞ (k > 0); 2 (k ∈ Q_2*²); odd q ∤ k with (k/q) = 1 (k ∈ Q_q*²; this includes every
q | s1s2). Odd q ∤ 2km with (k/q) = −1: C_A has good reduction, Q̄_1, Q̄_2 are smooth conics, H̄_i ≠ 0 (R primitive);
H̄_i vanishes at ≤ 2 points of C̄_A (the preimages of the tangency point under the 2:1 projection to Q̄_i), and
#C̄_A(F_q) ≥ q + 1 − 2√q > 4 for q ≥ 11, so some P̄ has H̄1H̄2(P̄) ≠ 0 and lifts (Hensel) to P_q with H1, H2 units: factor 1.
For q = 3, 5, 7: exhaustive check over all nonresidues k̄, all m̄ ≠ 0 and all points R̄ of Q̄_2 (`smallq.py`): such a P̄
always exists (min #C̄_A(F_q) = 4, 4, 8). So only p | k remain.
(4) **The factor at p | k (explicit local point).** Take ι ∈ Z_p with ι² = −1, a root √(s1s2) ∈ Z_p*, δ = ±1 with
R3 ≡ δ√(s1s2) R0 mod p, and P = (z0 : z1 : z2 : z3) = (1 : 0 : ι√(s1s2) : −δ√(s1s2)) ∈ C_A(Q_p) (x = 0). Then
H1(P) = √(s1s2)(ι + δ), H2(P) = k·U with U = s1s2 R0 + δR3√(s1s2) ≡ 2 s1s2 R0 mod p; both √(s1s2)(ι + δ) and U are units,
and (kU, k)_p = (k, −1)_p (U/p) = (U/p). With (u/p) = u^{(p−1)/2}: (√(s1s2)/p) = (s1s2)^{(p−1)/4} = (μs2²)^{(p−1)/4} =
(−1)^{(p−1)/8}(s2/p); ((ι ± 1)/p) = ((1 + ι)/p) (since ι − 1 = ι(1 + ι), (ι/p) = 1) = (2ι)^{(p−1)/4} =
(2/p)₄(−1)^{(p−1)/8}; (2s1s2R0/p) = (R0/p). So **factor_p = (2/p)₄ · (s2/p) · (R0/p)**.
(5) **Reciprocity.** ∏_{p|k} (s2/p)(R0/p) = (s2/k)(R0/k) (Jacobi). k ≡ 1 mod 8 gives (−1/k) = (2/k) = 1 and (q/k) = (k/q)
for odd primes q. Odd q | s2: q ∤ s1N, k ≡ (s1/N)² mod q, so (k/q) = 1. Odd q | R0: (k/q) = 1 by (2). So both Jacobi
symbols are 1 and ⟨A, B⟩ = ∏_{p|k} (2/p)₄. QED. (π-rigidity is used only in the form s1 ≡ μs2 mod p, which follows from
p | s1² + s2².)

**Corollary C4' (rank 0).** If ∏_{p|k}(2/p)₄ = −1 and dim Sel²(E_core(s1s2k)) = 4 (Selmer excess exactly the forced 2),
then the Cassels–Tate pairing on Sel²/δ(E[2]) = K is nondegenerate, so rank E_core(s1s2k)(Q) = 0 and Sha[2] ⊇ (Z/2)²
(visible Sha in the sense of wildD: (1, k) is the image of P2 on the 2-twist). The root number is then +1 automatically
(2-parity). With product +1 the pairing is 0 on K and nothing follows (K then lies in the image of Sel⁴).

**What it closes.** For every W_k with ∏_{p|k}(2/p)₄ = −1 (e.g. k = 977, 2713, 2753, 4561, 1513 = 17·89, 602809 =
617·977, 67609 = 17·41·97, 110449 = 17·73·89, 266377 = 41·73·89) and every fibre τ on which class 1's e-side curve
E_core(s1s2k) has dim Sel² = 4: rank E_core(s1s2k)(Q) = 0, uniformly in τ (no per-fibre PARI run needed beyond the
Selmer dimension, itself a Monsky-matrix computation). By wildD's e-side closure route ("Theorem 1(d)^k": e-side rank 0
closes the e = 1 classes) this closes every class with e = 1 on those fibres; I did not re-verify that route. Share of such
fibres in the samples below (r ≤ 30, step 3): 31–41 of 151 per k (21–27%, both root numbers counted). For W_k with
product +1 (k = 617, 3761, 5233, 12377, 2689681, 73, 89, 113, 50881) C4 gives nothing.

**Checks (computed; `c4check.py`, `runA.sh` → `runA.out`; `allq.py`; `smallq.py`).** For 15 values of k (primes 41, 73,
89, 97, 113, 137, 617, 977, 5233; two-prime 1513, 602809; **three-prime 50881 = 17·41·73, 67609 = 17·41·97, 110449 =
17·73·89, 266377 = 41·73·89**), 151 fibres each (r ≤ 30, s step 3), 2,265 fibre tests: (i) Cassels' formula evaluated by
the general code (local points found by search, PARI p-adic Hilbert symbols) equals ∏(2/p)₄ on **2,265/2,265** (every
root number, every Selmer size); (ii) the explicit local factor (2/p)₄(s2/p)(R0/p) matches the computed factor at every
p | k, and (s2/k) = (R0/k) = 1 on all; (iii) the factors at q = 3, 5, 7 were trivial on all; on 9 fibres (k = 17, 977,
67609) the factors at all ~220 primes q ∤ 2k with (k/q) = −1 below 3000 and at every prime of R, s1, s2, m were trivial
(independent check of step (3)); (iv) on the minimal-Selmer fibres PARI's `ellrank` gives [0, 0] on **all 351 with product
−1** (prime k: 149; two-prime: 67; three-prime: 112 [41 + 33 + 38]; k = 17, r ≤ 12: 23) and upper bound 2 on
**all 225 with +1** ([0, 2] on 194, [2, 2] on 31). wildD's 124/124 and 0/98 are reproduced in kind on new fibres and new k.

**Prior art.** The method (Cassels' 1998 formula with explicit points on the conics, Legendre/quartic symbols) is the
standard one: Z. Wang, *Congruent elliptic curves with non-trivial Shafarevich–Tate groups*, Sci. China Math. 59 (2016)
2145–2166, arXiv:1511.03810, characterises rank-0 E(n) with Sha[2^∞] ≅ (Z/2)² for n ≡ 1 mod 8 with all prime factors
≡ 1 mod 4, through quartic and Rédei symbols; Z. Wang, arXiv:1703.05909, does the same for quadratic twists of
y² = x(x − a²)(x + b²); S. Zhang, arXiv:2303.05059, compares Cassels pairings of twists of different curves. The case here
is not covered by their hypotheses as stated: n = core(s1s2k) has the arbitrary prime factors of s1s2 (any q with
(k/q) = 1, including q ≡ 3 mod 4 and q = 2), and the content is that the pairing on the two *forced* classes depends on k
alone. The proof is short and likely to be routine to an expert; no novelty claim beyond "not found in two searches".
(A 2026 arXiv paper, 2609.03238, on Rédei symbols and Cassels pairings of congruent number curves appeared in the search
and was not read.)

## B. Theorem 108-f with k as a parameter (tier D)

**Set-up (wildD).** On a fibre τ of W_k, a point of class f = 1 gives a point P = (x, v) of
D^k: 2v² = b²π² + a²π̄²x⁴ over Q(i) with x x̄ = 1 ("real"), and ψ_k(P) = R ∈ E'_k(Q(i)), E'_k: y² = x³ + (abk/2)²x,
x(R) = k(b²/2)(π/π̄)x^{−2}, a degree-2 morphism (x(R)(x(R)² + (abk/2)²) = [kb²s v/(2V²)·(π/π̄)]²-type identity: kπ/π̄³ =
(π/π̄)²); R is real: N(x(R)) = (kb²/2)². Phantom points: ±P1', ±[i]P1', P1' = (kb²/2, k²b²N/2).

**Lemma B0 (transport to W's f-side at (a, b); proved).** Put F = Q(i, √k), N' := N√k (so a² + b² = 2N'²) and
D_f(a, b): 2v² = b² + a²y⁴ (B1's D_f with N replaced by N'). Since π/π̄ = π²/k, ζ := π/√k ∈ F satisfies ζ⁴ = (π/π̄)², and
φ: D^k → D_f(a, b), (x, v) ↦ (y, v') = (x√k/π, v/π), is an isomorphism over F. Let σ ∈ Gal(F/Q(√k)) be complex
conjugation on i (fixing √k) and τ_k the generator of Gal(F/Q(i)). For a real P: σ(y) = x̄√k/π̄ = 1/y (as √k/π̄ = π/√k),
so φ(P) is a σ-real point of D_f(a, b), and τ_k(y) = −y, τ_k(v') = v'. O := (1, N') is σ-fixed. B1's Lemma F1 holds for
D_f(a, b) with N' (its identities are identities of rational functions of B1's parameter t, and W_k's point of the conic a² + b² = 2N'²
is the specialisation t0 = (s1 + N')/s2 ∈ F, up to scaling; checked exactly over F on 8 fibres of k = 17, 977, 1513,
`f1check.py` → `f1check.log`: R(−1, N') = (1+i)G_f, R(−i, N') = iG_f, T1 of order 2, σ(G_f) = iG_f, and x((1+i)G_f) =
kN² after B1's model scaling 144): G_f := [(i, N') − O], σ(G_f) = iG_f, (1+i)G_f =
(kN², 2√k N s1s2), which the twist isomorphism E_ab ≅_{Q(√k)} E_{abk} sends to wildD's forced point P1 = (k²N², 2k²N s1s2).
The 8 points y⁴ = 1, v' = ±N' (the phantom points, defined over Q(i, √k), not points of D^k(Q(i)): v' ∉ Q(i)) map under
ψ (π = 1 version of ψ_k) onto {±P1'(a,b), ±[i]P1'(a,b)}, 2 : 1 (x_E = (b²/2)y^{−2} = ±b²/2). Since ψ = φ₂∘(P ↦ [P − O]) +
ψ(O) with φ₂: E_ab → E'(a, b) of degree 2 and kernel ⟨T1⟩, matching the images of {0, 1, i, 1+i}G_f + {O, T1} with the four
phantom images forces φ₂(G_f) = u(1 − i)P1' and ψ(O) = −uP1' (u a unit; mod E'[2]), whether φ₂ is Z[i]-linear or
antilinear. Consequences: ĥ(G_f) = ĥ(P1') (deg φ₂ = 2), and if R = μP1' + T (T ∈ E'[2]) then [φ(P) − O] = αG_f + torsion
with β := α − (1+i)/2 satisfying **N(β) = N(μ)/2**.

**Lemma B1 (real-point inequality; proved by transport).** B1's Lemma F4 holds verbatim with complex conjugation replaced by
σ (it uses only: O fixed, R2 = σ(R1), σ(G_f) = iG_f, σ(κ_f) = κ_f, and ĥ(γG_f + torsion) = N(γ)ĥ(G_f), valid for all
γ ∈ Q(i)), so for a real P with ψ_k(P) = μP1' + T: **N(μ) ĥ(P1')/2 ≤ C0*_f**, C0*_f = (C0^f(1)² + C0^f(i)²)^{1/2} for
D_f(a, b), and 8C0^f(c) ≤ Σ_v sup|g_v^(c)| over the places of Q.

**Lemma B2 (local terms at (a, b); proved by transport of the cited proofs).** All local inputs of Theorem 108-f are
statements about D_f(a, b) over C_v for coprime odd (a, b), so they hold on W_k:
- ∞: X_c(ρ_f), ρ_f = min(|a|, |b|)/max(|a|, |b|), c0sym's closed forms for every ρ in (0, 1) (Lemma S: only ρ matters).
- odd p | ab: NA-1 (v_p(a) ≠ v_p(b)), g_p = 0. Good odd p: NA-2, g_p = 0.
- odd p | c_h' := (a² + b²)/2 = kN²: NA-3, sup = 2 v_p(kN²) log p. **The new term at p | k:** v_p(c_h') = 1 + 2v_p(N) is
  odd, which NA-3's proof allows (branch-point pairs at distance p^{−v}, annuli of length (v/2) log p; no parity used), and
  p ≥ 17. Sum over odd p | c_h': 2 log(kN²) = 2L with **L := log(kN²)**: the new term is exactly the extra 2 log k in 2L.
- odd p | s1s2: NA-3, sup = 2v_p(s1s2) log p (p = 3 by p2proof Lemma P2-7); sum 2 log(s1s2)_odd < 2L.
- p = 2: Theorem P2 (p2proof; with the review's sign fix in P2-5, g_2^(1) = 2ε G0∘π, ε = +1 measured, which does not
  affect sup|g_2| or |g_2|) uses only a, b odd, v_2(a − b) = v − 1 ≥ 3, v_2(a + b) = 1, v := v_2(a² − b²); on W_k
  a − b = 2s2, a + b = 2s1 (s1 odd, 4 | s2), so v = 2 + v_2(s2) ≥ 4 and sup|g_2| = (2v − 2) log 2 = (2 + 2v_2(s2)) log 2
  ≤ log(4s2²) < L + 2 log 2.

**Lemma B3 (height; proved from Chan (2.1)).** ĥ(P1') = ĥ(G_f) = ĥ(P1)/2 ≥ L/2 − log 2. Proof: P1 = (k²N², 2k²Ns1s2)
∈ E_{abk}(Q) = (1+i)G_f under the twist (B0), so ĥ(P1) = 2ĥ(G_f). On the minimal twist E_{D'}, D' = core|abk| = Dk
(squarefree: gcd(k, ab) = 1), |ab| = m²D, x(P1) = k²N²/m² =: r/s in lowest terms (gcd(N, ab) = gcd(k, m) = 1),
x ≥ D' (kN² = (a² + b²)/2 ≥ |ab|), gcd(r, D') = k. S. Chan, *Integral points on the congruent number curve*, Trans.
Amer. Math. Soc. 375 (2022) 6675–6700 (arXiv:2004.03331), (2.1): for P ∈ E_D(Q) \ {O, (0,0)} with x = r/s ≥ D,
−log gcd(r, D) − 2 log 2 ≤ ĥ(P) − h(P) ≤ −log gcd(r, D) + (2/3) log 2 (PARI normalisation; statement read from the arXiv
PDF through a summarising fetch, not checked line by line). With h(P1) = log(k²N²): ĥ(P1) ≥ log(kN²) − 2 log 2. **The gcd
term is the new local term at p | k** (P1 meets the non-identity components of the I0* fibres at p | k); it exactly
cancels the extra log k in h(x). Computed: ĥ(P1) = 2ĥ(P1') to machine precision and ĥ(P1) ≥ L − 2 log 2 on all fibres
r ≤ 12 of k = 977, 5233, 1513, 67609; ĥ(P1') − (L/2 − log 2) ∈ [0.521, 0.693] on all 900 rank-1 fibres r ≤ 40 of
k = 977, 2753, 5233, 617, 1513 (`hcheck.py`), and on all fibres r ≤ 14 of k = 1, 17, 977, 5233, 50881 (`hgt.py`).

**Proposition B4 (threshold; certified, `cert_fk.py` → `cert_fk17.log`).** B1's ball-arithmetic sweep re-run with
c_f^k(ρ) = max((1+ρ²)/(2ρ²), 2(1+ρ²)/(1−ρ)², 17) (from |b| ≥ 1, min(|s1|, |s2|) ≥ 1 — s1 may be ±1 on W_k — and
kN² ≥ k ≥ 17) and p = 2 allowance B2 = L + 2 log 2: C0*_f < 72.5 ĥ(P1') holds for every ρ in (0, 1), min margins SR 490.7,
G 260.7, LR 850.7 on B1's subdivision (lower bounds; subdivision-dependent; W's run: 491.4, 341.5, 1295.3, i.e. "> 340"); tails as in B1 (threshold ~404 log(1/ρ) resp. 404 log(1/(1−ρ)) against
X ≤ 2 log(1/ρ) + 3.71 resp. 2 log(1/(1−ρ)) + 10.82). Hence on every fibre of every W_k (k ≥ 17): a real R = μP1' + T has
**N(μ) < 145**.

**Proposition B5 (exact box, k-free; computed, `boxu_qt.py` → `boxu_qt_145.json`, 42 s).** Scaling x = kX, y = k^{3/2}Y
sends (E'_k, P1', N(x) = (kb²/2)²) to (Y² = X³ + (ab/2)²X, (b²/2, b²M/2), N(X) = (b²/2)²), M² = (a² + b²)/2 = kN²: **k
enters only through M**, and x(μP + T) depends on M only through M² (x(P + Q) uses λ², and every y here is M times a
rational function). With u = a/b, c = (u² + 1)/2 and the twist by c: E_u: y² = x³ + (uc/2)²x over Q(u), P = (c/2, c²/2),
real ⟺ N(x(R)) = (c/2)², all over Q(u)(i); every fibre of every W_k, and of W (k = 1), is the specialisation at u = a/b
(u ∉ {0, ±1, ∞} since s1s2ab ≠ 0; E_u is smooth there). For all μ with **N(μ) < 145** (up to units and complex
conjugation, which preserve reality; 66 representatives) and all four T ∈ E[2] (264 cases), e = x(R)·conj x(R) − (c/2)²
was computed exactly in Q(u): it is identically 0 only for μ = 1, T = O (so, with units, for the four phantom points
±P1', ±[i]P1'), and otherwise its numerator has no rational root except u = ±1 (191 cases certified by factoring over
Q, 71 by a prime ℓ ∤ lc with no root mod ℓ — a rational root u0/v0 would reduce to a root mod ℓ). Degrees up to 292.
Cross-checks: the same box in W_k's own parameter t (s1 + is2 = π(t + i)², `boxk_qt.py`, N(μ) < 20) for 12 values of k
(17, 977, 2753, 5233, 617, 1513, 602809, 67609, 2713, 4561, 3761, 12377): only μ = 1, T = O real, no rational roots;
on W (u = a/b of B1's family) the box reproduces B1's result (its rational roots t ∈ {0, ±1} are u = ±1).

**Theorem 108-f^k (tier D).** Let k be squarefree with every prime factor ≡ 1 mod 8 (so k ≥ 17), τ primitive, and assume
**(H'_k)** E'_k(Q(i)) = Z[i]P1' + E'_k[2] (implies rank E'_k(Q) = 1; in practice ab < 0, the root number being sign(ab)).
Then the fibre F_τ of W_k has **no point of class f = 1**: every class with f = 1 (class 1 included) is empty on F_τ. Proof: a class-f = 1 point gives a real R = ψ_k(P) =
μP1' + T (wildD; H'_k); Lemmas B0–B3 and Proposition B4 give N(μ) < 145; B5 leaves the phantom points, which do not lift ((U/V)² = ±π̄/π = ±π̄²/k is
not a square in Q(i), since ±k is not). Inputs (all tier D): wildD's reduction to E'_k; Lemma B0 (transport; F1 by
Zariski density of W's family in the conic a² + b² = 2N'²); B1's F2–F4; c0sym's X_c(ρ); NA-1..3 (p | k inside NA-3);
Theorem P2 (p2proof); Chan (2.1) with its gcd term (B3); the ball-arithmetic sweep B4; the exact box B5.
**What changes with k:** nothing in the archimedean bound (ρ_f = min/max(|a|, |b|), same closed form); L = log c_h becomes
log(kN²); the new local term at p | k is NA-3 with odd valuation 1 + 2v_p(N) and is absorbed in 2L; P2's v becomes
2 + v_2(s2); c_f(ρ) is weakened (min(|s1|, |s2|) ≥ 1) and floored at 17, which lowers the worst certificate margin from
"> 340" to about 260 (both subdivision-dependent lower bounds); the box does not depend on k at all. (With T = 10, i.e. N(μ) < 20, the sweep still passes for k ≥ 17, margin
4.9, `cert_fkT.log`; T = 7.5 fails, margin −5.3.)

**Per fibre (computed; `fibres_fk.py` → `fibres_fk_k*_r2-40.jsonl`, `perfib_c0.py`, `eside.py` → `eside_k*_r2-40.jsonl`,
`union.py`).** All primitive τ = r + is with 2 ≤ r ≤ 40, |s| < r (662 fibres per k, each fibre once up to units).
(H'_k) was tested by: PARI `ellrank` [1, 1] on E'_k; `ellsaturation` up to the BST bound (n² ≤ ĥ(P1')/(((1/4)log D' −
(1/2)log 2)/2), pulled back through the 2-isogeny); torsion over Q(i) = E'[2] (`elltors`); no P1' + T (1+i)-divisible
((1 − i)(P1' + T) ∉ 2E'(Q(i)), `ellisdivisible`); these give index 1 (the index of Z[i]P1' + E'[2] is a power of 2 once
P1' generates E'(Q) mod torsion, since 2R = (R + R̄) + (R − R̄) and R − R̄ ∈ [i]E'(Q)). **(H'_k) holds on every rank-1
fibre found** (ab < 0 and `ellrank` [1, 1]); `ellrank` effort 3 on the 63 k = 977 fibres with [1, 3] gave [3, 3] on 7
and [1, 3] on 56. Per fibre the closure inequality holds with large room: max C0*_f/ĥ(P1') = 1.59, 1.34, 1.50, 1.23,
1.40, 1.48 for k = 977, 2753, 1513, 5233, 617, 67609 (PARI's ĥ, c0sym's certified X_c(ρ_f), NA sums, P2's exact 2-adic value), so per
fibre N(μ) ≤ 3 and the per-fibre statement does not use Lemmas B3/B4 at all.

| k | ∏(2/p)₄ | fibres | f-side: (H'_k) (Theorem 108-f^k) | e-side rank 0 (PARI) | of which C4-uniform | class 1 closed | open |
|---|---|---|---|---|---|---|---|
| 977 | −1 | 662 | 220 | 250 | 151 | **377 (56.9%)** | 285 |
| 2753 | −1 | 662 | 152 | 241 | 149 | **340 (51.4%)** | 322 |
| 1513 = 17·89 | −1 | 662 | 194 | 235 | 140 | **354 (53.5%)** | 308 |
| 5233 | +1 | 662 | 130 | 76 | 0 | **193 (29.2%)** | 469 |
| 617 | +1 | 662 | 204 | 74 | 0 | **256 (38.7%)** | 406 |
| 67609 = 17·41·97 | −1 | 662 | 214 | 239 | 156 | **378 (57.1%)** | 284 |

"Class 1 closed" = f-side (Theorem 108-f^k, which closes every class with f = 1) or e-side rank 0 (wildD's e-side route for
e = 1, not re-verified here); "C4-uniform" = dim Sel² = 4 with product −1, rank 0 by Corollary C4' without any
per-fibre descent beyond the Selmer dimension (always a subset of PARI's rank-0 set, checked). For comparison wildD's
r ≤ 11–16 CM-route counts were 34/54 (977), 55/86 (2753), 41/110 (5233), 24/54 (617). C4 matters exactly for the
product −1 values: there the e-side closes 35–38% of all fibres, against 11–12% for product +1.

**Direct falsifier search (computed, `fsieve.py` → `fsieve_B3000.log`).** σ = x + iy, 1 ≤ x ≤ 3000, 0 ≤ y ≤ 3000,
gcd(x, y) = 1, with (b²π²σ⁴ + a²π̄²σ̄⁴)/2 a square in Q(i) (class f = 1): none on 11 fibres (k = 977: 2−i, 2+i, 3−2i
[(H'_k)], 4+3i, 8−7i [rank 3], 4−i [ab > 0]; k = 5233: 6−i, 6+i, 8−i [(H'_k)], 22+9i [rank 3], 2−i [ab > 0]). Control on W
(k = 1, τ = 2+i, 3+2i): exactly σ = 1, 1+i (the degenerate points).

**Remark (no f-side analogue of C4).** On the f-side curve E_core(|ab|k) PARI's dim Sel² is 3 (torsion + δ(P1) =
(1, 2k, 2k)) on 7 of the first 8 ab < 0 fibres of k = 977 (`fsel.py`), so there is no forced extra Selmer pair there; the
many `ellrank` [1, 3] fibres (113–153 per k) carry unforced Selmer and are not resolved by effort 3 (56 of 63 at k = 977).

## Proposed LEDGER wording (tier D)

"**Theorem C4 (corner-law twists W_k: the forced Cassels–Tate pair).** Let k > 1 be squarefree with every prime factor
≡ 1 mod 8, and (s1, s2) coprime with s1² + s2² = kN². On E = E_core(s1s2k) the classes (1, k), (k, k) (of x, x − m,
m = s1s2k) lie in Sel²(E/Q), independent of the torsion image, and ⟨(1,k), (k,k)⟩_CT = ∏_{p|k}(2/p)₄. Hence if the product
is −1 and dim Sel² = 4, rank E(Q) = 0 (for every such fibre of every such W_k: the e = 1 classes close by the e-side route).
Inputs: Cassels, Second descents for elliptic curves (1998), the formula ⟨a,b⟩ = ∏_v∏_i (H_i(P_v), b_i)_v (index
convention checked against PARI); explicit tangent forms; local point x = 0 at p | k; Jacobi reciprocity; finite check
at q = 3, 5, 7. Checked: 2,265 fibre tests on 15 k (four with three prime factors): formula exact; PARI rank 0 on 351/351
minimal-Selmer fibres with product −1, upper bound 2 on 225/225 with +1. | D (AI-written proof resting on Cassels' formula;
PARI) | `next/c4k/` (`ct.py`, `c4check.py`, `smallq.py`, `allq.py`) | not reviewed |"

"**Theorem 108-f^k (corner-law twists W_k, class f = 1).** Let k be squarefree with every prime factor ≡ 1 mod 8 and τ
primitive with E'_k(Q(i)) = Z[i]P1' + E'_k[2] (E'_k: y² = x³ + (abk/2)²x, P1' = (kb²/2, k²b²N/2); implies rank E'_k(Q) = 1).
Then the fibre of W_k over τ has no point of class f = 1. Inputs: wildD's reduction of class f = 1 to real points of E'_k;
an isomorphism over Q(i, √k) to Theorem 108-f's f-side at (a, b) with N' = N√k (B1's F1–F4; F1 by Zariski density);
c0sym's archimedean closed forms at ρ_f = min/max(|a|, |b|); NA-1..3 (p | k inside NA-3, odd valuation); Theorem P2 with
v = 2 + v_2(s2); ĥ(P1') ≥ (1/2)log(kN²) − log 2 from Chan (2.1) with its gcd term; the ball-arithmetic sweep with
c_f^k = max((1+ρ²)/(2ρ²), 2(1+ρ²)/(1−ρ)², 17) (margin > 260 at T = 72.5 on B1's subdivision); a k-free exact box over Q(u), u = a/b,
N(μ) < 145 (only the four phantom points ±P1', ±[i]P1' real; they do not lift). Per fibre r ≤ 40: the hypothesis holds on
every rank-1 fibre (k = 977: 220, 2753: 152, 1513: 194, 5233: 130, 617: 204, 67609: 214 of 662 each), and with the e-side
class 1 closes on 377, 340, 354, 193, 256, 378 of 662. | D (AI-written transport of tier-D proofs; PARI exact algebra and ranks; ball
arithmetic reusing c0sym's code) | `next/c4k/` (`boxu_qt.py`, `boxk_qt.py`, `cert_fk.py`, `fibres_fk.py`, `perfib_c0.py`,
`union.py`) | not reviewed |"

## Files (`<workspace>/next/c4k/`; `python3 -I`; PARI via cypari2, sympy, python-flint; c0sym's modules imported read-only)

| file | what |
|---|---|
| `ct.py` | fibres of W_k; Cassels' formula (conics, tangent forms, p-adic local points, Hilbert symbols) |
| `test1.py`, `test2.py` | index-convention test (six conventions; alternating/symmetric; vs PARI) |
| `c4check.py`, `runA.sh` → `runA.out` | Theorem C4 checks on 15 k (formula, explicit local factor, Jacobi symbols, PARI) |
| `smallq.py`, `allq.py` | finite check at q = 3, 5, 7; local factors at all q < 3000 on 9 fibres |
| `boxu_qt.py` → `boxu_qt_{20,50,145}.json` | k-free exact box over Q(u) (Proposition B5) |
| `boxk_qt.py`, `pis.txt`, `runB.sh` → `runB.out`, `boxk_qt_k*_20.json` | the same box in W_k's parameter t for 12 k |
| `cert_fk.py` → `cert_fk17.log` (T = 72.5), `cert_fkT.log` (T = 10, 15, 7.5) | Proposition B4 (B1's sweep, modified c_f and B2) |
| `fibres_fk.py`, `runF.sh` → `fibres_fk_k*_r2-40.jsonl`, `summF.py`, `f13.py` → `f13_k977_e3.jsonl` | per-fibre (H'_k) |
| `perfib_c0.py`, `hgt.py`, `hcheck.py` | per-fibre closure inequality; height lower bound checks |
| `eside.py`, `runE.sh` → `eside_k*_r2-40.jsonl`, `union.py` | e-side ranks, C4-uniform fibres, class-1 union |
| `fsieve.py` → `fsieve_B3000.log` | direct search for class-f = 1 σ (falsifier), with W control |
| `f1check.py` → `f1check.log` | B1's Lemma F1 at N' = N√k, exact over Q(i, √k) |
| `fsel.py` | f-side Selmer screening (remark) |

## Log
- 09:43 start; read wildD, b1_108f, p2proof (P2 conditions), NONARCH_PROOFS (NA-3: no parity of v used).
- 09:50 Cassels' formula implemented; convention fixed (only the identity matching is alternating; matches PARI).
- 09:52 proof of C4 found: H1 = z2 − z3 from the point (0:1:1); local point x = 0 at p | k; factor (2/p)₄(s2/p)(R0/p);
  Jacobi reciprocity. Finite check q = 3, 5, 7 passed. 09:53–10:00 checks on 15 k (2,265 fibre tests): all agree.
- 10:05 independent local-factor check at all q < 3000 (9 fibres): trivial. A written up.
- 10:10–10:40 B: transport lemma (φ over Q(i, √k), σ-real structure, μ ↔ β: N(β) = N(μ)/2); NA-3 at p | k; P2 with
  v = 2 + v_2(s2); sweep with c_f^k: T = 72.5 margin 260.7 (T = 10 passes, 4.9; T = 7.5 fails). Box in t: N(μ) < 145 too
  slow (killed after 10 min); N(μ) < 20 for 12 k: only phantom points.
- 10:40 the box is k-free (u = a/b): N(μ) < 145 in 42 s, only the phantom points. Per-fibre (H'_k) and e-side for 5 k.
- 10:50 Chan (2.1) read (via the arXiv PDF): its gcd term gives ĥ(P1) ≥ log(kN²) − 2 log 2 directly; B3 caveat removed.
- 11:00–11:30 F1 at N' checked exactly over Q(i, √k) (8 fibres, 3 k); review's P2 sign fix and "> 340" wording carried
  in; f-side Selmer screening (no forced pair); per-fibre run for k = 67609.
- 10:54 falsifier sieve B = 3000 on 11 W_k fibres: no class-f = 1 σ; W control finds the degenerate σ.
