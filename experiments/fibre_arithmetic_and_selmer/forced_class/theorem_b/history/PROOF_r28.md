Written with Claude (an AI model), 6 December 2026 (UTC), research round r28 (the "wall" session); source file `r28_wall/proof/PROOF.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Theorem B: the sign of ⟨(1, 2b, 2b), (N, 1, N)⟩ on the family F, and an infinite family of closed edge ratios

AI-written (Claude), 6 December 2026. **Unreviewed: no person has checked any of this.** Tier: a C candidate after
review, not before. No novelty claim (§13 lists what was opened). Status words: "proved" below means "a written
argument exists here and every step was also checked numerically"; it does not mean "reviewed".

The conductor asked for the prime case N = p. The same argument gives every N in the family, so it is written for
the whole family, with the prime case as Corollary 1.

## 1. Statements

**Notation.** Let r be odd and s ≡ 0 (mod 4), with r, s > 0 and gcd(r, s) = 1. Put N = r² + s², t = rs, m = r + s,
n = |r − s|. Then m, n are odd and coprime, b := m² + n² = 2N, and a := m² − n² = 4t. Assume

- **(F1)** every prime dividing N is ≡ 1 (mod 8), and
- **(F2)** N is not a square.

Every ratio of the family F of r27 item 3 arises this way (r27 wrote x, y for r, s).
- E′ = E_a of the repository: y² = (x − e1)(x − e2)(x − e3), with e1 = −2b m²n², e2 = −2b m⁴, e3 = −2b n⁴.
- c = (1, 2b, 2b) is the forced class.
- s0 = (N, 1, N).
- Classes are written by their components at x − e1, x − e2, x − e3.
- d = sqf(N) is the squarefree part, so N = d f² with f > 0. Then d > 1, d ≡ 1 (mod 8), and 2b = 4N, so c = (1, d, d) and
  s0 = (d, 1, d) mod squares.
- (2/p)₄ is the rational quartic symbol 2^((p−1)/4) mod p, for p ≡ 1 (mod 8).

**Theorem B.** Under (F1) and (F2), c and s0 lie in Sel²(E′), and

    ⟨c, s0⟩ = Π_{p^e ∥ N} (2/p)₄^e = (−1)^{s/4}.

The second equality is Gauss's criterion (§7). In words: the pairing is −1 exactly when s ≡ 4 (mod 8).

**Corollary 1 (the conductor's target).** If N = p is prime (p ≡ 1 mod 8), then ⟨c, s0⟩ = (2/p)₄.

**Corollary 2.** If moreover s ≡ 4 (mod 8), then c is not the Kummer class of any point of E′(ℚ). So the 2-covering
D of c (r27 item 1, §1) has no rational point. So no 3×3 magic square of squares has edge ratio m : n, degenerate
solutions included.
- The step "a magic square at m : n gives a rational point of D" is the repository's: the five-form system of
  docs/G1_FULL_SYSTEM.md with X = t², as restated in r27 item 1 §1.
- The step "⟨c, s⟩ = −1 for some s ∈ Sel² ⇒ c ∉ image of E′(ℚ)/2" is the standard property that the Cassels–Tate
  pairing vanishes on the image of E′(ℚ).

**Corollary 3 (infinitely many ratios that pass every tier-A congruence test and carry no magic square).**
- Let π0 = r0 + i s0′ be any member of F with s0′ ≡ 4 (mod 8) whose ratio m0 : n0 passes the tier-A tests (§8).
- Let M be the product of the 34 primes of modp_classes.txt.
- Let α = a + bi be the explicit Gaussian prime of §8, with a ≡ 1, b ≡ 0 (mod 8M), 0 < b < a and q = N(α) prime.

Then for infinitely many k ≥ 1, π0 α^k = r_k + i s_k defines a ratio m_k : n_k that:
- passes every tier-A test (the 484 classes, cond8, cond32, the primes 5 mod 8, and IsMSS.edge_norm), and
- carries no magic square of squares.

This needs no Hecke theorem and no prime-value hypothesis. Its only inputs are Theorem B for N = N0 q^k and one
explicit prime, q. Thirteen census pairs can serve as seeds π0 (§8). The conductor's Hecke route, through Gaussian
primes π′ ≡ π0, also works, but needs only Corollary 1.

## 2. Setup

**The model.** Scale x by 16 (a square, so Kummer classes do not change) and shift by e1. Then E′ ≅ Y² = X(X − α)(X − γ)
with α = (e2 − e1)/16 = −N t m² and γ = (e3 − e1)/16 = N t n², so γ − α = 2N² t. The 2-covering of c = (1, d, d) is

    D_c:  X = u²,   u² − α z² = d v²,   u² − γ z² = d w²      (in P³ with coordinates u, v, w, z).

Its three conics, each obtained by forgetting one coordinate, are:
- Q_s (forgets w): u² − d v² = α z². This is the conic paired with s3.
- Q_m (forgets v): u² − d w² = γ z². This is paired with s2.
- Q_r (forgets u): v² − w² = (2N² t/d) z² = 2N t f² z². This is paired with s1.

Q_r has the rational point P_r = (v, w, z) = (f m², f n², 2), because f²(m⁴ − n⁴) = f²·4t·2N = 4·2N t f².

**Membership.**
- c ∈ Sel²(E′) by r27 item 1, Theorem 1: (F1) gives (P5), and m, n odd with b = 2N ≡ 2 (mod 16) gives (P2).
- s0 ∈ Sel²(E′) by r27 item 3, Part A, which used only (F1), m, n odd, and N not a square.
- Both proofs are in the r27 tarball, and both are unreviewed.

## 3. The formula used

**Cassels' formula.** As stated by Fisher, Schaefer and Stoll, "The yoga of the Cassels–Tate pairing" (LMS J. Comput.
Math. 2010; arXiv:0710.2079), §3, with their Theorem 5.2 identifying it with the Cassels–Tate pairing.

How it was read: through a web-fetch tool that returns a model-written summary of the arXiv PDF. A direct download
was refused by this machine's proxy. So the statement below is that summary's reading plus the conventions of the
two programs; a reviewer must check it against the paper (§10, item 1).

A second fetch this round (pdf.arxiv.org/pdf/0710.2079, again through the summarising tool, asked for verbatim
quotes) returned these phrases, attributed to §3 and §5: "Cassels defines ⟨a, a′⟩Cas = ∏_v (f(P_v), M)_{A_v}";
"div(f_j) = 2D_j where [D_j] ↦ T_j = (θ_j, 0) under the isomorphism of Pic⁰(C) and E"; M = k∘r∘w(a′), the class of
a′ in A×/(A×)²; "In the case m = 2, Cassels gives an explicit construction of the f_j", which the paper does not
reproduce; and Theorem 5.2: "⟨a, a′⟩Cas = ⟨a, a′⟩2 = ⟨a, a′⟩1 = ⟨a, a′⟩CT", for a ∈ S^m(K, E), a′ ∈ S²(K, E).
So the shape (component j of f against component j of M) is the paper's. That the tangent of the conic forgetting
coordinate j has divisor 2D_j with [D_j] ↦ T_j is not stated there; it is the reviewer's item 1.

The formula: ⟨a, a′⟩ = Π_v (f(P_v), M)_{A_v}, for any choice of local points P_v ∈ C(ℚ_v) of the covering C of a
(away from zeros and poles of the f_j). Here:
- f = (f1, f2, f3), with div f_j = 2𝒟_j and [𝒟_j] ↦ T_j;
- M = (s1, s2, s3) is a′;
- the j-th components are paired by the quadratic Hilbert symbol.

With full 2-torsion over ℚ, f_j can be taken to be the tangent line, at a rational point, of the conic that forgets
coordinate j. This is the assignment of the repository's rank_second.DFull (docstring: F_v − F_w ~ T1,
F_u − F_w ~ T2; pairing (b2, l_v/l_w)(b1, l_u/l_w)) and of r27's cassels_own.py. The two programs agree on 3,726
pairings (r27 item 2), and on every pairing computed in this round (§8, §9).

For our classes (s1, s2, s3) = (d, 1, d), this gives

    ⟨c, s0⟩ = Π_v (l_s(P_v), d)_v · (l_r(P_v), d)_v,                                  (1)

where l_s is the tangent of Q_s at a rational point P_s, and l_r is the tangent of Q_r at P_r. The Q_m term carries
s2 = 1, so it drops out.

P_s exists by Hasse–Minkowski, because D_c(ℚ_v) ≠ ∅ for every v (c ∈ Sel²) and D_c(ℚ_v) maps to Q_s(ℚ_v). Its
coordinates are never needed below.

## 4. Two identities that remove the non-polynomial conic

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
- Normalise every local point to z = 1. Then the Q_s factor of (1) is Π_v (−2z0, d)_v = 1, by the product formula.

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

## 5. Places where the symbol in (2) is 1 for any point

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

## 6. The local computations

Throughout, (L, d)_q = (−1)^{v_q(L)} for an inert odd q, and the existence of each local point is by Hensel's lemma.

**(i) Inert q ∤ 2 N t m n.**
- D_c has good reduction at q: it is the intersection of two quadrics whose coefficients d, α, γ, α − γ are q-units.
  So D_c mod q is a smooth genus-1 curve, and it has an 𝔽_q-point P̄ by Hasse–Weil.
- Let T be a local parameter at a lift. Along the lifts of P̄, L = (q-unit)·T^k, where k is the order of vanishing of
  L at P̄.
- Choose a lift with T ∈ q² ℤ_q, or any lift if k = 0. Then v_q(L) is even, and the term is 1.
- No smallness of q is needed: the curve has at least one 𝔽_q-point.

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

**Assembling.** By (2) and §5, ⟨c, s0⟩ = Π_{p^e ∥ N} (2/p)₄^e. This proves the first equality of Theorem B.

## 7. Gauss's criterion and the form (−1)^{s/4}

**The prime case.** For p = a² + b² ≡ 1 (mod 8) with b even, 2 is a quartic residue mod p iff 8 | b. This is
Gauss's criterion (classical; e.g. Lemmermeyer, *Reciprocity Laws*, Ch. 5; not re-read this round). Since b² ≡ 0
(mod 8), b ≡ 0 (mod 4), so (2/p)₄ = (−1)^{b/4}.

**The composite case.**
- Write r + is = ± Π π_j, with each π_j = a_j + i b_j, a_j odd and 4 | b_j, one factor for each prime of N counted with
  multiplicity. This is possible because gcd(r, s) = 1 and every prime of N is 1 mod 8.
- If a, c are odd and b, d ≡ 0 (mod 4), then (a + ib)(c + id) has imaginary part ad + bc ≡ d + b (mod 8).
- So s/4 mod 2 is additive over the factors, and an overall sign does not change it.
- Hence Π (2/p)₄^e = (−1)^{s/4}. ∎

## 8. Corollary 3 in detail (checked by corollary/corollary.py; output corollary.out)

**The tier-A tests,** copied from the repository's gen_census1000.py `closed()`:
- m/n mod p is not in the classes of modp_classes.txt, for each of its 34 primes (the test is skipped when p | n);
- not cond8, and not cond32 (both conditions mod 8);
- no prime ≡ 5 (mod 8) in the list `five` divides m² + n² exactly once;
- plus IsMSS.edge_norm: m² + n² is a square mod 7, 17, 31 and 47, and every prime ≡ 5 (mod 8) divides it to an even
  power.

On F:
- the last two clauses hold automatically, because m² + n² = 2N with (F1);
- the rest depend only on (m mod 8M, n mod 8M);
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
the ratio passes the same tier-A tests as m0 : n0, and Theorem B with Corollary 2 closes it.

**Seeds.** corollary.out lists the 31 census pairs in F; on each of them DFull, cassels_own and Theorem B agree. Of
these, 20 have s ≡ 4 (mod 8) and so pairing −1, and **13** of those 20 have N prime:
377:337, 393:287, 493:123, 527:343, 557:357, 563:235, 571:381, 581:275, 581:285, 595:533, 751:359, 961:119, 971:51.

The other 7 have N composite (521:95, 675:101, 755:91, 779:301, 795:157, 805:227, 981:301). This differs from the
conductor's "15 of those 20", and is worth a recount on the conductor's side.

For each of the 13 seeds, every k ≤ 40 in the octant (between 9 and 40 values of k per seed, 443 in all, m up to about 3,100 digits) passed
every check of the script.

## 9. Numerical checks of the proof itself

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

## 10. What a reviewer must check

1. **Cassels' formula and its assignment.** That the tangent of the conic forgetting coordinate j is a valid f_j
   for T_j in FSS's Theorem 5.2 form, with component j of a′ paired against it. The fetch summary did not show this
   pairing explicitly. Equivalently, that rank_second.DFull is correct. A wrong assignment would pair l_s with s2 = 1
   or l_m with d. The numerical agreement on 2,384 + 460 cases with DFull argues against it, but is not a proof.
2. **Lemma 1** and its sign conventions (½·grad as the tangent form, as in both programs).
3. **The product formula** for (−2z0, d) and the claim that norms from ℚ_v(√d) pair trivially with d.
4. **§5:** the list of places that can contribute, especially that no prime of t is inert.
5. **§6 (i):** good reduction of D_c at q ∤ 2Ntmn, and the lifting along a local parameter that makes v_q(L) even.
6. **§6 (ii), (ii′):** the congruences, and the existence of u, v with v ≡ 0 (mod q).
7. **§6 (iii):** that t is a square mod p for p ≡ 1 (mod 8); the choice of κ with nκ ≡ m; the valuation
   bookkeeping when p² | N; and that the chosen points avoid the zeros of l_s.
   - For example, if t is a rational square, Q_s has rational points with u = 0, which is why u = p^k ≠ 0.
8. **§7:** Gauss's criterion and the additivity mod 8.
9. **Corollary 2's two steps:** the repository's reduction (magic square ⇒ rational point of D, with the point at
   infinity absent because 2b is not a square) and the vanishing of the pairing on E′(ℚ).
10. **Corollary 3:** that the tier-A tests are exactly those listed (gen_census1000.py, IsMSS.edge_norm, and nothing
    else meant by "tier A"); the octant argument; and the primality certificate of q (PARI isprime; ask for an
    explicit certificate if needed).

## 11. Where it could still be wrong

The proof rests on r27's unreviewed items 1 and 3 (Part A). Every individual step agrees with the computations.

The one input that this machine could not read from the source is the exact form of Cassels' formula. It is taken
from the conventions of two independent programs that agree with each other.

## 12. Past the prompt: the same sign outside F (group E)

**Setting.** Keep r odd, s ≡ 0 (mod 4), gcd(r, s) = 1, N not a square, but replace (F1) by
- **(E1)** every prime p ≡ 5 (mod 8) divides N to an even power (the P5 clause of edge_norm), and
- **(E2)** (d/p) = 1 for each such p.

Every prime of N is 1 mod 4, so under (E1) every prime of d is 1 mod 8, d ≡ 1 (mod 8), and N ≡ 1 (mod 8).

**Theorem B′ (written here, unreviewed; one hypothesis is only observed).** Under (E1), (E2), and if s0 ∈ Sel²(E′):

    ⟨c, s0⟩ = Π_{p ≡ 1 (8), p^e ∥ N} (2/p)₄^e = (−1)^{s/4 + Σ_{p ≡ 5 (8)} e_p/2}.

*Proof.* c ∈ Sel² by r27 item 1, Theorem 1 ((E1) is (P5); N ≡ 1 (mod 8) gives (P2)). Sections 3–5 and 6 (i), (ii),
(ii′) never used (F1) beyond d ≡ 1 (mod 8). Section 6 (iii) applies unchanged at the primes p ≡ 1 (mod 8). At a
prime p ≡ 5 (mod 8) dividing N, the argument of 6 (iii) breaks (t is not a square mod p, since (2/p) = −1), but by
(E2) d is a p-adic square, so (L, d)_p = 1 at any point (§5, third bullet). For the second equality: in
r + is = ±Π π_j, a prime p ≡ 5 (mod 8) enters as π^{e_p} with π = a + ib, a odd, b ≡ 2 (mod 4); then π² has
imaginary part 2ab ≡ 4 (mod 8), so each π² adds 1 to s/4 mod 2, by the additivity of §7. ∎

**What is only observed.**
- s0 ∈ Sel² is a hypothesis. In every sampled ratio, s0 ∈ Sel² (repository full_selmer2) held exactly when (E2)
  held: 300 of 300 in group E (r, s < 2000) and 150 of 150 in group E2 (at least two primes 5 mod 8, r, s < 6000).
  Group E2 separates "every (d/p) = 1" from "the product of the (d/p) is 1": 49 ratios had product 1 but some
  (d/p) = −1, and none of them had s0 ∈ Sel².
- In group O (some p ≡ 5 mod 8 to an odd power), c ∉ Sel² in 300 of 300, as r27 item 1 predicts.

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

## 13. Prior art: what was opened

No wording about novelty is made anywhere in this round. What was looked at:
- **Fisher, Schaefer, Stoll, arXiv:0710.2079** (LMS JCM 2010): opened twice, both times through the summarising fetch
  tool, never as the PDF itself (direct downloads from arxiv.org, pdf.arxiv.org, cambridge.org and Fisher's
  homepage were refused by this machine's proxy, 403). Used for §3.
- **Fisher, arXiv:2208.14977** ("On binary quartics and the Cassels–Tate pairing"): opened through the same tool in
  r27/r28. Lemma 6.3 and Corollary 7.3 compute the pairing on quadratic twists with explicit local points; it is
  the closest technique seen, and a reviewer should compare §4–§6 with it.
- **arXiv:2609.03238** (congruent number curves, Rédei symbols and Cassels pairings): opened through the tool. It
  uses quartic and Rédei symbols for the Cassels pairing on congruent number curves; the closest in spirit to
  Theorem B. Not read in full.
- **arXiv:2609.09351** (Auel–Singer): opened through the tool; no Selmer or Cassels–Tate content was seen.
- **Not opened:** Cassels 1998 (the explicit 2-descent pairing paper), Fisher 2017, Wang 2016, Zhang
  arXiv:2303.05059 (a web search for the number found nothing), Lemmermeyer's *Reciprocity Laws* (Gauss's criterion
  is quoted from memory), Monsky, Bastien, Stevenhagen.
- Web searches this round: "arXiv Cassels-Tate pairing quartic residue symbol 2-Selmer elliptic curve family
  Rédei" (hits: 2208.14977, 2609.03238, 0710.2079, 2302.01640 not opened) and "arXiv 2303.05059" (no relevant hit).
  The prompt's other search terms (magic squares of squares, families of elliptic curves) were not searched
  separately this round.

## Files

All scripts take the repository path (and the r27 directory) as arguments and run with python3 -I.
- prime/prime_check.py: outputs pc_0.txt to pc_3.txt.
- proof/verify_local.py: outputs vl_prime.txt, vl_comp.txt, vl_comp200.txt.
- corollary/corollary.py: output corollary.out.
- beyond/beyond_F.py, analyze_E.py, census_E.py: §12; outputs bF_E.txt, bF_E2.txt, bF_O.txt, census_E.txt.
- repro/: the DFull reproducers (repro/NOTE.md).
