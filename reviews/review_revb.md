> Integrator's note (INT31, release 0.9.1; written with Claude, an AI model): the report of REV-B, the separate hostile AI review of Theorem B and its inputs (research rounds 27–28 of the "wall" session), copied from the conductor's reports folder (`reports/revb.md`; sha256 1945468ee9590dc0…) with only the machine paths of the conductor's workspace replaced by `<workspace>/`. Section numbers of PROOF.md in it are those of round 28's file (`experiments/fibre_arithmetic_and_selmer/forced_class/theorem_b/history/PROOF_r28.md`); its replacement texts §5.1–5.6 are applied word for word in `theorem_b/PROOF.md` (round 30's numbering), each marked "[REV-B 5.x, applied by INT31]". Its programs are in [checks/revb/](checks/revb/README.md) (the arXiv sources it opened, `revb/arxiv/`, are not committed). Its verdicts are an AI review's, not a person's; the tiers stayed D until the owner's decision of 7 December 2026 (tiers C and D as in `LEDGER.md`, section "The forced Cassels–Tate class").

# REV-B report: hostile review of Theorem B (forced Cassels–Tate class on E′) and inputs

AI review (Claude), not a person's. Started 2026-12-06 01:45 UTC. Hard stop 05:30 UTC.
Findings are appended as they come. Scratch: <workspace>/revb/.

## 1. The tangent lemma (brief item 1) — HOLDS, with the assignment PROOF.md uses

Script: <workspace>/revb/tangent_lemma.py (own, sympy 1.14, exact). Output: tangent_lemma.out (all True).

Setting. E: Y² = (X−θ1)(X−θ2)(X−θ3). D_c: X − θ_j = c_j y_j² (homogenised with z). Over Q̄ put ρ_j = √c_j·y_j.
The check uses a generic point of the whole family (θ1, √c_j, y_j free; θ2, θ3 solved), so identities hold on every member.

What was verified, as exact rational-function identities:
1. ψ(P) = (X + ρ1ρ2 + ρ1ρ3 + ρ2ρ3, (ρ1+ρ2)(ρ1+ρ3)(ρ2+ρ3)) lies on E and 2ψ(P) = π(P) = (X, ρ1ρ2ρ3).
   So ψ: D_c → E is an isomorphism over Q̄ with [2]∘ψ = π. It is unique up to translation by E[2].
   So Σ n_i P_i ↦ Σ n_i ψ(P_i) is the canonical Pic⁰(D_c) ≅ E.
2. Deck transformations: negating every ρ_i except ρ_k is translation by T_k = (θ_k, 0). (This is the Weil-pairing
   fact e_2(T_k, T_j) = −1 for k ≠ j, checked directly.)
3. Let σ_a negate y_a only. Its orbits {P, σ_a P} are the fibres of the projection from the vertex of the cone that
   forgets y_a. Verified: ψ(σ_a P) + ψ(P) = T_a for a = 1, 2, 3, and ψ(σ_z P) + ψ(P) = O (σ_z: z ↦ −z).
4. A tangent line of a smooth conic meets it in 2·(point) (checked by parametrising: l = −2(AU0 + BV0 t)²/(A + Bt²)).
   D_c avoids all four cone vertices (each vertex gives −c_j ≠ 0 or −(θ_i − θ_j) ≠ 0 in some equation).
   So the tangent plane H_a of the cone forgetting y_a, at a point over p0, cuts D_c in 2·G_a, where
   G_a = φ_a*(p0) is a fibre {P0, σ_a P0} (or 2P0 at a branch point).

Conclusion (the lemma). Take the reference divisor G_z (a fibre of the projection forgetting z). Then
   f_j := l_{y_j} / l_z  has  div f_j = 2(G_{y_j} − G_z)  and  [G_{y_j} − G_z] ↦ T_j.
So f_j satisfies FSS §3 (i). (ii) is empty here (θ_j rational). (iii) holds after scaling one f_j by a constant,
and constants do not change Π_v by the product formula. All four conics are everywhere locally soluble when D_c is,
so by Hasse–Minkowski the four tangent planes can be taken over ℚ.
Since s1 s2 s3 is a square, the l_z factor drops: (f(P_v), M)_v = Π_j (l_{y_j}(P_v), s_j)_v, with any homogeneous
representative of P_v.

For D_c in PROOF.md (y1 = u, y2 = v, y3 = w): Q_r (forgets u) ↔ s1, Q_m (forgets v) ↔ s2, Q_s (forgets w) ↔ s3.
This is exactly the assignment of PROOF.md §2 and formula (1). Signs: none matter (2-torsion; and the l_z and
constant factors cancel). A wrong assignment (e.g. swapping 1 and 2) would give l_u/l_z the class T_1 but pair it
with s2. So item 10.1 of PROOF.md is settled by this computation, not by program agreement.

Remark. With reference G_w instead: [G_v − G_w] = T1, [G_u − G_w] = T2, [G_z − G_w] = T3. This matches the DFull
docstring as quoted in PROOF.md ("F_v − F_w ~ T1, F_u − F_w ~ T2"). Its pairing (b2, l_v/l_w)(b1, l_u/l_w) equals
(l_u, b1)(l_v, b2)(l_w, b3) because b1b2 ≡ b3. So it is the same correct formula, though the docstring's labels would
suggest the opposite pairing if read naively. (DFull code itself not yet read at this point.)

## 2. Independent pairing code (brief item 2)

Code: <workspace>/revb/cas.py (own; written before reading cassels_own.py or DFull).
- Pairing: FSS §3 formula with f_j from §1 above: ⟨c, s⟩ = Π_v Π_j (l_{y_j}(P_v), s_j)_v.
  Conic points by PARI qfsolve. Local points by p-adic/real search on X, then PARI p-adic square roots.
- Places: ∞, 2, primes of the discriminant, of c, of s, of the contents of the l_j, and all primes ≤ 47.
  Justification for omitting other q: there D_c has good reduction, s is unramified, each l_j reduces to a
  nonzero tangent form, so at most 12 points of D_c(𝔽_q) are zeros of the relevant l_j, and q + 1 − 2√q > 12 for q ≥ 23.
- Each local term is computed at two independently chosen local points; they must agree.
- Selmer group: own computation (local Kummer images from random local points, F2 linear algebra).

Internal checks (props.py, seed 7, 12 random coprime m:n with m < 120, Sel² dim 3–6; output props_seed7.out):
| assignment | pairings | asymmetric | ⟨a,a⟩ = −1 | torsion pairs −1 | local term point-dependent |
|---|---|---|---|---|---|
| right (l_{y_j} ↔ s_j) | 229 | 0 | 0 | 0 | 0 |
| swap 1↔2 | 229 | 40 | 22 | 42 | 152 |
| cyclic | 229 | 41 | 26 | 52 | 142 |
So the assignment of §1 gives an alternating pairing that kills torsion and has point-independent local terms;
the wrong assignments do not. This is a numerical check of the lemma independent of DFull and cassels_own.

### 2a. Results of my own code (before reading DFull or cassels_own)

Family F (family.py; ratios built as products of Gaussian primes of norm ≡ 1 mod 8, random exponents 1–3;
includes N = 17, 17³; seeds 11 and 12; files fam_s11.tsv, fam_s12.tsv):
- 320 ratios (160 + 160), m up to 58,621; 63 + 70 = 133 of them have a square factor in N (some p² | N).
- c and s0 everywhere locally soluble on all 320 (own local-point search; no Selmer code used).
- My ⟨c, s0⟩ = (−1)^{s/4} = Π (2/p)₄^e on **320 of 320**. Value −1 on 83 + 88 = 171.
- Every local term agreed at two independent local points (320 of 320).
- Note: with my (qfsolve) tangent points the −1 local terms often sit at primes outside N (e.g. 5:3 has its −1 at
  v = 5). Only the product is meaningful; PROOF.md's place-by-place pattern belongs to its specific f.

Other ratios (other.py, seed 21; other_s21.tsv): Sel² computed by my own code; c paired with every basis element.
- OPP (opposite parity, 4 | mn, P5): 60 ratios. E (odd–odd, some p ≡ 5 mod 8 to an even power): 56 distinct ratios.
- 623 pairings c × basis in all; every local term point-independent.
- Controls: N a square (c trivial; 6 ratios) and b a square (Pythagorean m:n; 6 ratios): every pairing +1.
  (For b square, c ∈ Sel² in all 6 and pairs trivially with all of Sel²; not explained here.)
- Theorem B′ (§12): on group E, s0 ∈ Sel² ⟺ (E2) held on 56 of 56; where s0 ∈ Sel², my ⟨c, s0⟩ equals
  Π_{p≡1(8)} (2/p)₄^e = (−1)^{s/4 + Σ e_p/2} on 28 of 28 (8 of them −1).

### 2b. Comparison with the repository's DFull and r27's cassels_own (read only after 2a was recorded)

Driver: <workspace>/revb/cmp_prog.py (run with python3 -I -B; nothing written to the repository).
- Family: 320 of 320 ratios, ⟨c, s0⟩: mine = DFull = cassels_own (cmp_fam.tsv).
- Other ratios: 623 of 623 pairings c × (my Sel² basis) on 128 ratios (OPP, E, controls): all three agree (cmp_other.tsv).
- Reading of the two programs: both use the assignment of §1. cassels_own: (l_s, s3)(l_m, s2)(l_r, s1) with
  l_s forgetting us (= y3), l_m forgetting um (= y2), l_r forgetting u (= y1). DFull: (b2, l_v/l_w)(b1, l_u/l_w),
  which equals (l_u, b1)(l_v, b2)(l_w, b3). DFull also checks local constancy over several points and sign choices.
- Neither program includes all small good primes in its place set. That is fine: at an odd prime q of good
  reduction of D_c with s unramified and l_j primitive mod q, v_q(l_j(P)) is even for every P ∈ D_c(ℚ_q)
  (div l_j = 2·fibre; Weierstrass preparation in the residue disc), so the term is 1. My code includes primes ≤ 47
  anyway; no −1 term ever appeared at such a prime outside 2mnab.

### 2c. PARI consistency checks (extended)

- ellrank's s (the rank of Sha[2]/2Sha[4], from PARI's own Cassels pairing) on every family ratio with
  81 ≤ m < 221 (pari_sha.py; pari_sha_81_161.out, pari_sha_161_221.out): 471 ratios with s_par ≡ 4 (mod 8),
  every one with s ≥ 2 (s = 2: 377, s = 4: 94); 454 with s_par ≡ 0 (mod 8), s ∈ {0, 2, 4, 6}. No conflict with
  Theorem B. With the conductor's m < 80 run: 552 predicted −1, all with s ≥ 2.
- Analytic order of Sha (BSD, rank 0; conditional on BSD and on PARI's numerics; pari_bsd.py, pari_bsd2.py):
  5:3 → 4, 13:5 → 36, 37:13 → 4, 27:13 → 4, 29:5 → 4, 31:9 → 16, 35:11 → 36, 35:27 → 16 (conductors up to 2.7·10¹³).
  All have s_par ≡ 4 (mod 8) and 4 | Sha_an, as Theorem B requires. Every other family curve with m < 40 and
  conductor ≤ 3·10⁹ had L(E,1) = 0 (rank ≥ 1), so it gives no test.

- Theorem 1 re-tested with my own local-point search (thm1_check.py, seed 31): 362 random coprime m:n, m < 3000:
  ELS ⟺ (P5) ∧ (P2) on 362 of 362 (74 soluble). A failed search is not a proof of insolubility; this is a
  second program on a small sample, beside r27's 1,216,587-ratio run.

## 3. Line-by-line review (brief item 3)

### 3.1 r27 item 1, Theorem 1 (D ELS ⟺ (P5) ∧ (P2)) — HOLDS
Every case of §3 was re-derived by hand.
- §3.3: the affine conic t² − 2w² = 2m² over 𝔽_p has p − χ(2) points; minus ≤ 2 with w = 0 and ≤ 2 with t = 0, this
  leaves ≥ 2 for p ≥ 5; p = 3 handled separately (2·2 ≡ 1). Correct.
- §3.5 k even: the count (p − 2 − χ(−2) − s(χ(2) + 1))/4 is right (Σχ(x−1) = −χ(−2), Σχ(x+1) = −χ(2),
  Σχ(x²−1) = −1 over x ≠ ±1). k odd, p ≡ 5 (8): cases (i)–(iv) cover ℚ_p ∪ {∞}; zeros of ℓ0, ℓ1 fall under (i).
- §3.6: all four 2-adic cases checked, including the j = 0, 2, ≥ 4 and e = 1, 2, ≥ 3 sub-cases for b ≡ 10 (16).
- Numerics: my own local search agrees on 362 of 362 random ratios (§2c), beside r27's run.
No wording change needed.

### 3.2 r27 item 3, Part A (s0 ∈ Sel² on F) — HOLDS; Part C — HOLDS
- The covering D0 is right: x − e1 ≡ N(X+1), x − e2 ≡ N(n²X + m²), x − e3 ≡ N(m²X + n²) (mod squares).
- t = 1 gives (n, m√N); places ∞, 2, split q; q | xy; q | m or n with (2/q) = ±1; p | N with the
  explicit t² = 2 + δ (identities w1² = 4N²r², w2² = N²(8xy + 4Nn²r²)/m² checked). All correct.
- Part C ((1 + 4i)^k, k odd) is elementary and correct.
- Numerics: c and s0 everywhere locally soluble on my 320 family ratios.

### 3.3 PROOF.md Theorem B
- §2 model: α = −Ntm², γ = Ntn², γ − α = 2N²t, Q_r: v² − w² = 2Ntf²z², P_r = (fm², fn², 2): all re-derived. Correct.
- §3 formula (1): correct, and now proved rather than assumed: see §1 of this report (tangent lemma) and §4 below
  (Shukla–Stoll state the same assignment explicitly).
- §4 Lemma 1: correct (polarisation of the norm form). Step 1 needs z0 ≠ 0 for the point P_s: true, because
  z0 = 0 forces u0² = d v0² and d is not a square. Not stated; add it.
- Step 1's product-formula step: correct. (l_s(P_v), d)_v = (−2zz0, d)_v · (N(η), d)_v and (N(η), d)_v = 1.
- Step 2 and (2): correct. The dropped factor (−1, d)_v is 1 at every v (d > 0, d ≡ 1 mod 8, primes of d ≡ 1 mod 4).
- §5 list of places: correct. q | t is never inert ((N/q) = (s²/q) or (r²/q)); q | m or n gives (N/q) = (2/q);
  q | f with (d/q) = −1 is inside (iii) (e even).
- **§6 (i): the argument as written has a gap.** "Along the lifts of P̄, L = (q-unit)·T^k" is false in general:
  in the residue disc L(T) = Σ a_i T^i with a_0, …, a_{k−1} ∈ qℤ_q, not necessarily 0 (e.g. L = q + T, k = 1,
  T = q² gives v(L) = 1). And "T ∈ q²ℤ_q" gives v(L) = k·v(T), which is odd for v(T) = 3, k odd.
  The claim is true, by a simpler argument (replacement text in §5.1 below): on D_c, z·l_r = −L_hom, and the
  zeros of l_r are the two points over P_r, which have u = ±mnf√d ∉ 𝔽_q; D_c has no 𝔽_q-points with z = 0.
  So L is a q-adic unit at every point of D_c(ℚ_q). No lifting or smallness of q is needed.
- §6 (ii), (ii′): congruences re-derived (t ≡ ∓r², n² ≡ 4r² or m² ≡ 4r², N ≡ 2r², w or v ≡ ±2fr²). Correct.
  The sign of n = |r − s| never matters (only n² enters).
- §6 (iii): correct, including p² | N. e odd: v_p(d) = 1, L = f²·(−4mtτ)(1 + O(p)), term (m/p)(τ/p) = (2/p)₄.
  e even: d a p-unit (square or not), v_p(L) = 2v_p(f) even, term 1. τ, κ exist (ι is a square as p ≡ 1 (8)).
  Points avoid l_s = 0 by varying k (infinitely many distinct points). Correct.
- §7: Gauss's criterion is classical (quoted); checked numerically on all 19,950 primes p ≡ 1 (8) below 1.02·10⁶.
  Additivity mod 8 and the unit (±1, never ±i) re-derived. Correct.
- Edge cases attacked: 3 always divides tmn (so never case (i)); 5 always divides tmnN; 17 | N is case (iii)
  ((2/17)₄ = −1, 17 = 1 + 4²); points at infinity (z = 0) exist over ℚ_v only where d is a square, where every term is 1;
  l_s = 0 and L = 0 are finite sets; the choice of local points is free (the Q_s product is 1 for any choice, and
  each local term of the full formula is independent of P_v, which my code checks at two points per place).

### 3.4 Corollaries
- Corollary 1: immediate. HOLDS.
- Corollary 2, step 1 (magic square ⇒ rational point of D): this is in Lean, tier A: `IsMSS.fullSquares`
  (G1Bridge.lean) gives `FullSquares m n t` with t = (h + f)/(b − d), whose `DiagonalSquares` part says
  m² + n²t², n² + m²t², (m² + n²)(t² + 1)/2 are squares in ℚ; X = t² is then a point of D (z2² = 4·the third).
  Hypotheses: (b + d)n = (h + f)m, h + f ≠ 0, b ≠ d. D is symmetric in m, n, so the order of the ratio does not matter.
  Degenerate t (0, ±1, ∞) are included because D(ℚ) = ∅ outright. Step 2 is the standard property (quoted).
  HOLDS, given Theorem B.
- Corollary 3: HOLDS. Independent checks (cor3_check.py):
  - the 484 classes over 34 primes; 0 in no class; closed under r ↦ −r and r ↦ r⁻¹ (all 34 primes);
  - 7, 17, 31, 47 are among the 34 primes, so the mod-p square clause of edge_norm is also fixed by residues mod 8M;
  - closed() of gen_census1000.py, IsMSS.ratio_not_in_class, IsMSS.isSquare_ratio_norm,
    IsMSS.even_padicValNat_ratio_norm and edge_norm are the per-ratio tests I found in Lean/code; the other
    IsMSS theorems constrain pairs of ratios or the centre root, not one ratio;
  - q = (1 + 187·8M)² + (8M)²: 155 digits, q ≡ 1 (mod 16), 0 < 8M < 1 + 1496M; PARI isprime = 1 and an ECPP
    certificate from PARI primecert, validated by primecertisvalid (21 steps, 0.3 s);
  - census pairs in F: 31; with s ≡ 4 (8): 20; of these N prime: 13, exactly PROOF's list; the 7 composite match too.
    PROOF's count (13) is right; the conductor's "15" is not;
  - each seed passes closed() and edge_norm; 443 members π0α^k (k ≤ 40, in the octant) all pass the residue,
    gcd, s_k ≡ 4 (8), norm and test checks (same count as PROOF);
  - octant argument: arg α ≈ 1/187 < π/4, so every open octant is hit once per turn: correct.
  - gcd(r_k, s_k) = 1 argument correct (π0 and α are primes of distinct norms; no conjugate pair).
  Remark: the 7 composite-N seeds would also work (N0 q^k is not a square when N0 is not), so 20 seeds are available.
  Wording: §8's "the last two clauses hold automatically" should name them (see §5.4 below).

### 3.5 Theorem B′ (§12) — HOLDS as a conditional statement
- Hypotheses (E1), (E2), and s0 ∈ Sel² (assumed). Under (E1), N ≡ 1 (8), so c ∈ Sel² by Theorem 1.
- §§3–5, 6 (i), (ii), (ii′) use only d ≡ 1 (mod 8), d > 0, and q ∤ N where needed: true under (E1).
- At p ≡ 5 (8), p | N: (E2) makes d a p-adic square, so the term is 1. At p ≡ 1 (8): §6 (iii) unchanged.
- Second equality: π² for p ≡ 5 (8) has imaginary part 2ab ≡ 4 (mod 8). Correct.
- What is assumed: s0 ∈ Sel² (only observed to follow from (E2): 56 of 56 in my sample; Part A's argument at
  p ≡ 5 (8) does not apply). Census 933:331: my code also gives c, s0 ELS and ⟨c, s0⟩ = −1; 879:697 gives +1.
- My code: 28 of 28 group-E ratios with s0 ∈ Sel² agree with B′.

- Check of the §6 (i) replacement (check6i.py): 60 family ratios, every inert q < 280 with q ∤ 2Ntmn
  (1,698 places, small q included), 6 random local points each: L is a q-adic unit at 10,188 of 10,188 points.

## 4. Prior art (brief item 4): what was opened

Searches (arXiv API, export.arxiv.org, 6 Dec 2026; raw XML in <workspace>/revb/arxiv/q_*.xml):
ti:"Cassels-Tate" (15 hits); abs:"Cassels-Tate" AND quartic (1: 2208.14977); abs:"Cassels-Tate" AND Redei (0);
abs:"Cassels" AND "quartic residue" (1, not relevant); abs:"Cassels-Tate pairing" AND family (2, not relevant);
abs:"Selmer" AND "biquadratic residue" (0); abs:"Tate-Shafarevich" AND "quartic residue" (0);
abs:"congruent number" AND Cassels (2: 2609.03238, 2609.23419); abs:"Selmer" AND "quartic symbol" (0);
abs:"magic square(s) of squares" (8); abs:"magic square" AND elliptic (1, F-theory); abs:"magic square" AND Selmer (0).

Opened as LaTeX source (arxiv.org/e-print, each in its own directory under revb/arxiv/):
- **FSS, arXiv:0710.2079** (local copy <workspace>/untrusted/fss/src/main.tex): §3 read in full. It gives
  ⟨a,a′⟩ = Π_v (f(P_v), M)_{A_v} with conditions (i)–(iii) on f_j, and Theorem 5.2 (Cas = CT). It does not say
  which tangent is f_j. Condition (iii) (f1f2f3 a square) is not used by PROOF.md; it does not change the value
  (constants cancel by the product formula).
- **Shukla–Stoll, arXiv:2302.01640** ("The Cassels-Tate pairing on 2-Selmer groups of elliptic curves"), §2.3
  eq. (cas): H_i := (β_jΓ_j² − β_kΓ_k²)/(e_j − e_k) + T², L_i the tangent of H_i at a point, and
  ⟨a,a′⟩_Cas = Π_v Π_i (L_i(q_v), β′_i), citing Cassels 1998, Lemma 7.4; on D_a, x − e_i = β_iΓ_i²/T².
  So H_i is the quadric without Γ_i, paired with component i: the same assignment as §1 of this report.
  Their Theorem "cas=ctp" proves ⟨,⟩_Cas = ⟨,⟩_CT. This is a second, published statement of the assignment.
- **Fisher, arXiv:2208.14977**: a general formula through binary quartics (no conics). Its twist lemma (Lemma
  "prop:22") is a tool for that formula. No family law or quartic symbol was seen. PROOF.md §13's description
  ("computes the pairing on quadratic twists with explicit local points; the closest technique") overstates it.
- **Xu, arXiv:2609.03238** (congruent number curves, Rédei symbols, Cassels pairings): for n a product of primes
  ≡ 1 (mod 8), explicit Cassels pairing matrices in quartic and Rédei symbols, with D_2 = diag([2/p_i]_4) and
  c_ℓ + [2/ℓ]_4 = e_ℓ; uses tangent forms and explicit local points. Same kind of law ((2/p)₄ at p | n), other
  curves (y² = x³ − n²x). E′ here is not of that form (α ≠ −γ).
- **Lei–Xu, arXiv:2609.23419** (3/5-congruent numbers, A_m: y² = x(x − m)(x + 4m)): "Cassels' tangent–Hilbert
  symbol formula" with explicit tangent forms; "at every other good prime the tangent value has even valuation".
  Same technique; other curves.
- **Auel–Singer, arXiv:2609.09351**: geometry of the magic-square-of-squares surface; no Selmer or Cassels content;
  no infinite family of excluded edge ratios.
Not opened: Cassels 1998 itself; Wang 2016; Wang–Zhang; Zhang 2026 (cited by Xu); Lemmermeyer (Gauss's criterion).
Titles/abstracts only: 1809.03067, 1908.03236, 2310.12164 (magic squares of squares; nothing on edge ratios seen).
Conclusion: the technique (explicit Cassels pairings in quartic symbols on families) is in the recent literature
on congruent-number-type curves. No source seen treats E′, this family, or edge ratios of magic squares of squares.
That is a statement about what was opened, not a novelty claim.

## 5. Replacement text

### 5.1 PROOF.md §6 (i), replace the whole item by:
**(i) Inert q ∤ 2Ntmn.** D_c has good reduction at q: q is odd and d, α, γ, α − γ are q-units. On D_c,
z·l_r = −(v + w − fNz)(v − w − 2ftz) (Lemma 1, Step 2). Mod q, l_r is the tangent of the smooth conic
v² − w² = 2Ntf²z² at the point (fm², fn², 2), so on D_c mod q it vanishes only at the two points over that point,
where u² = Nm²n² = d(fmn)². Since d is not a square mod q and q ∤ fmn, these points are not 𝔽_q-rational. D_c has
no 𝔽_q-point with z = 0 (that needs u² = dv² = dw² with d a non-square). So every point of D_c(ℚ_q), scaled to be
primitive, has z a unit, and after scaling to z = 1 the number L(P) is a q-adic unit. Hence (L(P), d)_q = 1 at
every point P ∈ D_c(ℚ_q), and such points exist because c ∈ Sel². No smallness of q and no lifting is needed.

### 5.2 PROOF.md §4 Step 1, add after "Normalise every local point to z = 1.":
Here z0 ≠ 0: z0 = 0 would give u0² = d v0², impossible since d > 1 is squarefree.

### 5.3 PROOF.md §3, replace the paragraphs "How it was read: …" and "A second fetch this round …" by:
How it was checked. FSS §3 and Theorem 5.2 were read from the LaTeX source (arXiv:0710.2079). FSS do not say which
tangent is f_j. The assignment is (a) derived by an exact computation in the REV-B review (tangent_lemma.py):
with l_{y_j} the tangent plane of the cone that forgets y_j and l_z that of the cone that forgets z,
div(l_{y_j}/l_z) = 2(G_{y_j} − G_z) with [G_{y_j} − G_z] ↦ T_j; and (b) stated by Shukla and Stoll
(arXiv:2302.01640, §2, eq. (cas), citing Cassels 1998, Lemma 7.4), who also prove that this pairing is the
Cassels–Tate pairing. Since s1s2s3 is a square, l_z drops out of the product.
(And in §10 item 1 and §11, replace "not stated there; it is the reviewer's item 1" / "could not read" accordingly.)

### 5.4 PROOF.md §8, replace "the last two clauses hold automatically, because m² + n² = 2N with (F1);" by:
the clause on the 19 primes ≡ 5 (mod 8) and the P5 clause of edge_norm hold automatically on F, because
m² + n² = 2N with (F1). The clause "m² + n² is a square mod 7, 17, 31, 47" is not automatic (5:3 fails it mod 7),
but 7, 17, 31, 47 are among the 34 primes, so it depends only on (m mod 8M, n mod 8M), like the class test,
cond8 and cond32;

### 5.5 PROOF.md §13, replace the Fisher 2208.14977 bullet by:
Fisher, arXiv:2208.14977: a general formula for the pairing through binary quartics, with no conics; its twist
lemma is a tool for that formula. No family law with quartic symbols in it (source read in REV-B). Closer in kind:
Xu, arXiv:2609.03238 ((2/p)₄ on the diagonal of Cassels pairing matrices of congruent number curves y² = x³ − n²x,
n a product of primes ≡ 1 mod 8) and Lei–Xu, arXiv:2609.23419 (the same tangent–Hilbert method on y² = x(x−m)(x+4m)).

### 5.6 Optional, Corollary 2: add "(the edge ratio defined, i.e. h + f ≠ 0 and b ≠ d, as in IsMSS.fullSquares)"
and cite IsMSS.fullSquares / DiagonalSquares (Lean, tier A) for step 1 in place of the prose reduction.

## 6. Verdicts (AI review (Claude), not a person's)

| Claim | Verdict | Tier I would give |
|---|---|---|
| Tangent lemma / assignment in (1) | holds (exact computation; agrees with Shukla–Stoll eq. (cas)) | C |
| r27 item 1, Theorem 1 | holds | C |
| r27 item 3, Part A | holds | C |
| r27 item 3, Part C | holds | C |
| Theorem B, first equality (Π (2/p)₄^e) | holds with gaps: §6 (i) argument wrong as written, claim true (5.1); z0 ≠ 0 unstated (5.2) | C after 5.1–5.3; Cassels' formula (FSS Thm 5.2 / Shukla–Stoll) quoted |
| Theorem B, second equality ((−1)^{s/4}) | holds (Gauss's criterion quoted; checked numerically to 10⁶) | C |
| Corollary 1 | holds | C |
| Corollary 2 | holds given Theorem B; step 1 is Lean (IsMSS.fullSquares) | C |
| Corollary 3 | holds; wording 5.4 | C (primality: PARI ECPP certificate, validated by PARI only) |
| Theorem B′ | holds as a conditional theorem (assumes s0 ∈ Sel²) | C for the conditional statement; "(E2) ⟹ s0 ∈ Sel²" stays D (computed) |
| PROOF §13 description of 2208.14977 | overstated; 5.5 | — |

If the owner counts FSS Theorem 5.2 / Shukla–Stoll's theorem as "a quoted theorem the review could not check",
Theorem B and its corollaries would be D (second kind). The statements were read from source; their proofs were not
re-checked. The repository's practice (e.g. DES-32, "C … Cassels' formula quoted") suggests C.

## 7. What a person must still check

1. Cassels' formula as the Cassels–Tate pairing: FSS Theorem 5.2 and Shukla–Stoll's Theorem (cas = ctp). Statements
   read from LaTeX source here; proofs not re-checked. Also the standard fact that the pairing is trivial on the
   image of E′(ℚ) (FSS §3, first paragraph, states the S⁴ criterion).
2. The tangent lemma (§1): the sympy identities are exact, but the surrounding facts are standard and were not
   re-proved: Pic⁰ of a torsor is E via the sum map of any ψ with [2]∘ψ = π; the 2-covering's torsor structure;
   tangent plane of a quadric cone cuts 2·(ruling) on the curve. One page by hand.
3. The replacement argument for §6 (i) (5.1). Short; checked numerically on 10,188 points.
4. Gauss's criterion for (2/p)₄: quoted, not opened (checked numerically for p < 1.02·10⁶).
5. The ECPP certificate of q with a second, independent verifier (only PARI's primecertisvalid was used).
6. That "tier A" for Corollary 3 means exactly closed() plus edge_norm (the per-ratio tests I found).
7. One worked example end to end by hand, e.g. 5:3 (N = 17): ⟨c, s0⟩ = (2/17)₄ = −1, Sha_an = 4.

## 8. Process notes
- All my scripts and outputs: <workspace>/revb/ (tangent_lemma.py/.out, cas.py, props.py,
  family.py, other.py, cmp_prog.py, pari_sha.py, pari_bsd*.py, cor3_check.py, thm1_check.py, census_e.py,
  check6i.py; data fam_s11.tsv, fam_s12.tsv, fam_all.tsv, other_s21.tsv, cmp_fam.tsv, cmp_other.tsv,
  pari_sha_*.out, props_seed7.out; arxiv/ with the API XML and e-print sources).
- Untrusted code run: cassels_own.py, witness.py, els_D2.py (r27) and rank_second.py/rank_indep.py/sigma_exact.py
  (repository), imported by cmp_prog.py only, after reading them, with python3 -I -B (no .pyc written; no --write).
  I did not run corollary.py, verify_local.py or prime_check.py; I wrote my own checks instead.
- Slip: one heredoc wrote other.py, other_s21.tsv, other_s21.log into <workspace>/ (outside scratch) for about a
  minute; they were moved into <workspace>/revb/. Nothing else outside scratch and this report was touched.
- Nothing pushed, sent or posted. arXiv was queried with mathematical search terms only.

Ended 2026-12-06 ~02:15 UTC.
