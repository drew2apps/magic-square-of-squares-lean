> Integrator's note (INT31, release 0.9.1; written with Claude, an AI model): the report of REV-P, the separate hostile AI review of Theorem P (positive proportion; research round r31, with rounds r29, r30 and r32), copied from the conductor's reports folder (`reports/revp.md`; sha256 e624dfc58eb2809c…) with only the machine paths of the conductor's workspace replaced by `<workspace>/`. Its replacement texts §6.2 and §7.2 are applied in `experiments/fibre_arithmetic_and_selmer/forced_class/positive_proportion/THEOREM_P.md`, each marked "[REV-P 6.2 (or 7.2), applied by INT31]". Its programs and small outputs are in [checks/revp/](checks/revp/README.md) (outputs over 1 MB not committed). Its verdicts are an AI review's, not a person's; Theorems P, P′, P″ stayed tier D until the owner's decision of 7 December 2026 (tiers C and D as in `LEDGER.md`, section "The forced Cassels–Tate class").

# REV-P report: hostile review of Theorem P (positive proportion) and its inputs

AI review (Claude), not a person's. Started 2026-12-06 04:52 UTC. Hard stop 09:30 UTC.
Findings are appended as they come. Scratch: <workspace>/revp/. Untrusted files read before any run;
every run with python3 -I -B, scratch outside <workspace>/untrusted/.

Files under review: r31/THEOREM_P.md; r30/proportion/POSITIVE_PROPORTION.md, check_rho2.py, rho2.txt;
r29/NOTE.md §1; r32/O4.md; and the data r29/density/ (d32000b.txt).

## 0. How this review was run (04:55 UTC)

- Read: THEOREM_P.md (all), POSITIVE_PROPORTION.md, check_rho2.py, rho2.txt, r29 NOTE.md, r29 density/density.py
  and the summary lines of d32000b.txt, r31 LAWS.md, r32 O4.md, r30 PROOF.md §1, the repository's
  gen_census1000.py, G1Norm.lean (`IsMSS.edge_norm`), docs/G1_FULL_SYSTEM.md Result 1b, LEDGER rows 333 and 363.
- Computation: Claude Science's container kernel (Python 3.13, gcc), cells recorded by the plugin; my own code,
  written before reading any wall script except density.py and check_rho2.py (both read, neither run).

## 1. Own computations (04:58–05:05 UTC)

Code: <workspace>/revp/count.c (own; C; tier-A tests re-typed from gen_census1000.py `closed()` plus
the full P5 clause of `IsMSS.edge_norm`; factorisation by trial division; quartic symbol (2/p)₄ = 2^((p−1)/4) mod p).
It enumerates (r, s), r odd, s even, coprime, N = r² + s² ≤ X, and writes every tier-A class. Outputs:
fast_1e8.txt, fast_1e9.txt, fast_1e10.txt (764,120 classes, squares included), both_1e8.txt (see 1.2).

### 1.1 Constants (primes p ≡ 5 mod 8 below 10⁷; tail below 10⁻⁸)
- Π₅ = 0.9066163; κ_B = 0.4533081; κ_B′ = 0.4764722; κ_OP = 0.0444947; κ_B′ + κ_OP = 0.5209669.
- All four agree with THEOREM_P.md to the digits it gives.
- My derivation (independent of the file): primitive ideals of ℤ[i] coprime to 1+i; local factor at p ≡ 1 (8) the
  same for F and for tier A; at p ≡ 5 (8) tier A adds 𝔭^{2k}, 𝔭̄^{2k}: 1 + 2Σ_k p^{−2k} = (p²+1)/(p²−1). B′ and OP
  weights by the generating functions Σ_k p^{−2k} = 1/(p²−1) and Σ_k (−1)^k p^{−2k} = −1/(p²+1). Same formulas.
- **Error found (THEOREM_P §5, "What is left over").** The line "classes with S ≠ ∅ whose law gives +1 (0.0463)"
  is wrong. 0.0463 is the share of all classes with S ≠ ∅ and every (d/p) = +1, of which B′ closes half. The
  leftover is 0.02316 (B′-type, sign +1) + 0.00183 (OP-type, sign +1) = 0.0250; mixed (d/p): 0.00073.
  Check: 0.45331 + 0.0250 + 0.0007 = 0.4790 = 1 − 0.5210. As printed the three leftovers sum to 0.5003.

### 1.2 Partner invariance of tier A (a referee point of THEOREM_P §1)
- All 34 class tables are invariant under x ↦ −x, x ↦ 1/x and the partner map x ↦ (x+1)/(x−1); none contains
  0, 1 or −1 (exhaustive check). cond8/cond32 close both members exactly when s ≡ 2 (mod 4) (my own enumeration
  mod 64, both signs of s). P5 and the "five" clause see the same N (2N for the odd member; 2 is not ≡ 5 mod 8).
  So `closed()` is partner-invariant, provably: tier A of either member = tier A of the class.
- Empirical: with `closed()` evaluated on both members of every coprime (r, s) with N ≤ 10⁸ (19.6 million pairs
  scanned): 0 disagreements.
- So "tier-A class" (both members pass) and "tier-A ratio" (one member passes) are the same set, and Lemma 1's
  bijection makes partner classes, odd ratios and OP ratios three labellings of one set.

### 1.3 Agreement with r29's data
- My classes with odd height m = r + s ≤ 31622 (53,437, squares included) are exactly r29's odd-odd lines of
  d32000b.txt with m ≤ 31622: same set, and same in_F, quartic product Q and s mod 8 on every line.
- My classes with OP height max(r, s) ≤ 31622 (103,858) are exactly r29's OP lines with m ≤ 31622.
- So the r29 data are reproduced by a second program, and r29's OP list is the partner image of its odd list.

### 1.4 Shares (non-square tier-A classes; mine)
| ordering | T | in F | sign −1 in F | K_B | K_B ∪ K_B′ | K_OP | all three |
|---|---|---|---|---|---|---|---|
| N ≤ 10⁸ | 7,615 | 0.9125 | 0.5031 | 0.4591 | 0.4818 | 0.0440 | 0.5258 |
| N ≤ 10⁹ | 77,217 | 0.9075 | 0.5023 | 0.4559 | 0.4780 | 0.0467 | 0.5247 |
| N ≤ 10¹⁰ | 748,201 | 0.9023 | 0.5007 | 0.4518 | 0.4756 | 0.0478 | 0.5234 |
| odd height m ≤ 31622 | 49,446 | 0.9086 | 0.5001 | 0.4544 | 0.4766 | 0.0461 | 0.5227 |
| odd height m ≤ 10⁵ | 480,036 | 0.9027 | 0.5004 | 0.4517 | 0.4754 | 0.0476 | 0.5230 |
| OP height ≤ 70710 | 479,953 | 0.9029 | 0.5003 | 0.4517 | 0.4754 | 0.0475 | 0.5229 |
| limit claimed | | 0.9066 | 0.5 | 0.4533 | 0.4765 | 0.0445 | 0.5210 |

- Checked on all 764,120 classes: 4 | s and N ≡ 1 (mod 8) (Lemma 2); (−1)^{s/4} = Π_{p≡1(8), e odd}(2/p)₄ ·
  (−1)^{Σ_{p≡5(8)} e_p/2} (Lemma 3 with PROOF.md §9/§13), 0 failures; the three sets are pairwise disjoint.
- Reading: at 10¹⁰ the data sit on the other side of the limits (in F 0.9023 < 0.9066; K_OP 0.0478 > 0.0445).
  This is the expected direction of the leading secondary term: a class with 5-part of norm P is counted at
  N′ ≤ X/P, weight ~ (X/P)/√log(X/P), which favours the 5-parts by a factor 1 + log P/(2 log X). A first-order
  model with that factor alone (my own, cell "Finite-X first-order model") gives at 10¹⁰: in F 0.8981, K_B 0.4491,
  K_B∪K_B′ 0.4743, K_OP 0.0483, and reaches the limits only like 1/log X (still 0.9027 at 10²⁰). The data lie
  between that model and the limits. **Consistent with the stated κ; the data cannot confirm a limit, and the
  convergence is very slow (relative error ~1/log X).** The r29 match at H = 32000 (0.4536 vs 0.4533) is partly
  luck of the crossing: at N ≤ 10¹⁰ the same share is 0.4518.


(about 05:06 UTC: the session was restarted by the server; the N ≤ 10¹¹ count was lost and is being rerun.)

### 1.5 The three sign laws on actual tier-A classes, with a third program
Driver: <workspace>/revp/laws_check.py (own); pairing and local solubility by REV-B's own code
<workspace>/revb/cas.py (written by REV-B before it read any wall program). Classes: the smallest-N
tier-A classes of each type from my count (fast_1e8.txt). Odd member: c = (1, d, d), s0 = (d, 1, d). OP member:
c = (1, 2d, 2d), s0′ = (2d, 1, 2d). Output laws_check.tsv.
| type (my classification) | n | s0 ∈ Sel² (odd) | ⟨c, s0⟩ | s0′ ∈ Sel² (OP) | ⟨c, s0′⟩ |
|---|---|---|---|---|---|
| F, s ≡ 4 (8) (K_B) | 3 | 3 | −1 ×3 | 3 | +1 ×3 |
| F, s ≡ 0 (8) | 2 | 2 | +1 ×2 | 2 | +1 ×2 |
| S ≠ ∅, all (d/p) = +1, B′ sign −1 (K_B′) | 8 | 8 | −1 ×8 | 0 | — |
| same, B′ sign +1 | 4 | 4 | +1 ×4 | 0 | — |
| S ≠ ∅, all (d/p) = −1, Σe_p/2 odd (K_OP) | 8 | 0 | — | 8 | −1 ×8 |
| same, Σe_p/2 even | 4 | 0 | — | 4 | +1 ×4 |
| mixed (d/p) | 3 | 0 | — | 0 | — |
- 32 of 32 as THEOREM_P's three sets require, including the Selmer criteria (Lemma A′, Lemma O3) and the
  disjointness. A larger random sample (N ≤ 10⁹, with REV-B's local-consistency flag) is running (laws_check2.py).
- The first K_B′ class is the census's 933 : 331 (r = 301, s = 632), as in PROOF.md §13.

## 2. Line-by-line review of r31 THEOREM_P.md (05:08–05:10 UTC, written after the reading of 04:52–05:05)

### §0 table and constants
- Constants: right (§1.1 above). The sentence "the recount observed 54.4% for the three laws together on 340
  classes" is r30's sample, not checked here; my own count gives 0.5234 at N ≤ 10¹⁰ on 748,201 classes.
- "P0 … proved (standard analytic upper bound)": see §3.
- "P″ … proved modulo one transferred formula (LAWS.md §2.4, outlined)": r32 O4.md claims to close it (§4).

### §1 Setting
- Lemma 1 (classes ↔ pairs {𝔞, 𝔞̄} of primitive ideals coprime to 1 + i, 𝔞 ≠ (1)): **holds**. Checked: 𝔞 ≠ 𝔞̄
  for every such 𝔞 (𝔞 = 𝔞̄ forces s = 0 or r = ±s, impossible with r odd, s even, coprime, s > 0).
- Tier A as (S_A) + (C) + N not a square: **holds as a description of `closed()` + `IsMSS.edge_norm`**, with three
  precisions the file should state:
  1. (C) at q ∈ Q is a condition on π mod q only (J = 1): the test reads m/n mod q and R/S mod q, and "n % p" is a
     condition on π mod q. "Together with 7, 17, 31, 47" is redundant: these four are in modp_classes.txt, and
     the edge_norm square conditions there are implied by the tables (Result 1b, `G1.isSquare_norm_mod`).
  2. `closed()`'s "five" clause is implied by (S_A) (and "n % p != 0" is vacuous there: p | n and p | m² + n²
     would give p | m).
  3. The referee point "every census test is of the form (S_A) or (C), invariant under π ↦ −π and π ↦ π̄" is now
     checked (§1.2 above): the 34 tables are invariant under x ↦ −x, x ↦ 1/x and the partner map, so `closed()` is
     partner-invariant and Φ is a function on ℤ[i]/q invariant under ±, conjugation and swapping r, s. 0
     disagreements between the members over all 1.96·10⁷ pairs with N ≤ 10⁸.
- "No q ∈ Q is ≡ 5 (mod 8)": checked (all 34 are ≡ ±1 mod 8).
- "Theorem B with Corollaries 2 and 4 closes every class of F ∩ tier A with s ≡ 4 (mod 8)": holds given those
  results; Corollary 4 uses `fullSquares_partner` (Lean) with t ≠ 1 from (F2), read and correct. Corollary 4 was
  "not reviewed" by REV-B; the argument is three lines and I find it correct.

### §2 Theorem P0 — holds; it is the repository's existing bound, not a stronger statement (see §3)
- The proof is right in substance. Two wording points: "Σ h(B)B^{−s} = … = ½ log ζ(s) + O(1)" should read
  "log F(s) = ½ log ζ(s) + ½ log L(s, χ₋₄) + ½ log L(s, χ₈) + ½ log L(s, χ₋₈) + (holomorphic on Re s > ½)", which is
  what Selberg–Delange needs; and "r₂(B) ≤ 4τ(B)" is not used. Cleanest citation: h is a frobenian multiplicative
  function on ℕ of mean ½ (h(p) = 2·1[p ≡ 1 mod 8]), so Loughran–Matthiesen, JEMS 26 (2024) 4779–4830, Lemma 2.8,
  gives Σ_{B≤x} h(B) = c x (log x)^{−1/2} + O(x (log x)^{−3/2}).

### §3 Statements — hold as definitions; one wording fix
- 𝒦_OP is defined with "(2d/p) = 1 (equivalently (d/p) = −1)": correct for p ≡ 5 (mod 8).
- Theorem P says "the lower density … is at least 0.4533": correct reading (the limit exists for 𝒦_B; the closed set
  contains 𝒦_B).
- Ordering: by N = r² + s² = (m² + n²)/2 only. The file should say in the theorem statement itself that the
  ordering is by N, and that the height ordering is §6 (outline).

### §4.1 Lemma 2 — holds (checked: rho2 re-derived by my own enumeration; 4 | s and N ≡ 1 mod 8 on all 764,120
classes). check_rho2.py was read, not run: it execs the two one-line defs from gen_census1000.py; my re-typed
cond8/cond32 give the same table.

### §4.2 Lemma 3 — holds
- G is closed under multiplication (real part odd since vv′ ≡ 0 mod 16; imaginary part ≡ v + v′ mod 8), and λ is
  well defined on G. λ(𝔭) = (2/p)₄ for p ≡ 1 (8) (Gauss; classical) and λ(𝔭²) = −1 for p ≡ 5 (8): both checked,
  and the resulting product formula holds on all 764,120 classes (§1.4).
- λ is only defined on H₈'s classes; the "extension to Cl_(16)" is harmless because g vanishes off H₈.
- "λ restricted to H₈ is non-trivial (… by Chebotarev in ℚ(ζ₈, 2^{1/4}))": true, but Chebotarev is not needed:
  λ(𝔭₁₇) = −1 (17 = 1 + 4², s = 4) and λ(𝔭₇₃) = +1 (73 = 3² + 8²).

### §4.3 Lemma 4 — holds; the analytic input is a citable published lemma
- The decomposition Σ_{𝔭 | p ≡ 1 (8)} ψ(𝔭)N𝔭^{−s} = ½ Σ_{𝔭∤2} (ψ + ψχ₈)(𝔭) N𝔭^{−s} + (holomorphic on Re s > ½)
  is right (inert primes have N𝔭 = p²; degree-one primes over p ≡ 5 (8) cancel).
- z = ½ exactly when ψ ∈ {1, χ₈}; z = 0 otherwise (ψ ∉ {1, χ₈} ⇔ ψ non-trivial on H₈, because the primes over
  p ≡ 1 (8) meet every class of H₈). C_{g_A}/C_{g_F} = Π (p²+1)/(p²−1): right (the two Dirichlet series differ by
  an absolutely convergent Euler product on Re s > ½).
- Citation: the file quotes "Tenenbaum, Part II, Chapter 5" and "Serre 1976, Odoni (not opened)". A cleaner and
  checkable route: put a_n(ψ) = Σ_{N𝔞 = n} g(𝔞)ψ(𝔞). It is multiplicative on ℕ, |a_n| ≤ τ(n), and
  a_p(ψ) = 1[p ≡ 1 (8)]·(ψ(𝔭) + ψ(𝔭̄)) is a class function of Frob_p in the ray class field of ℚ(i) mod 𝔪 (Galois
  over ℚ because 𝔪 is rational). So a(ψ) is a frobenian multiplicative function in the sense of
  Loughran–Matthiesen Def. 2.5–2.6, of mean ½ for ψ ∈ {1, χ₈} and 0 otherwise, and their Lemma 2.8 (proved from
  Tenenbaum Thm II.5.3) gives Σ_{n≤x} a_n(ψ) = c_ψ x (log x)^{m−1} + O(x (log x)^{m−2}), with c > 0 for ψ = 1 (real,
  non-negative, m ≠ 0). For m = 0 this gives O(x/log x), weaker than the file's (log X)^{−3/2} but enough.
  (I read Lemma 2.8's statement and definitions from the arXiv text, v2; I did not re-derive its proof.)
- So the only quoted analytic input is a published lemma whose hypotheses I checked here. This is the basis of
  the tier recommendation in §6.

### §4.4 Lemma 5 — holds, with one slip in the proof
- Normalisation, the j-decomposition at split q ∈ Q (uniform tail Σ_{j>j₀} q^{−j}), and the factorisation of the
  H₈-average: right. The μ₄ point is handled correctly: the preimage of H₈ in (ℤ[i]/𝔪)^× is μ₄-stable and a
  product (2-part with N ≡ 1 mod 8) × (odd part); on its "odd real part" half (a product set) Φ_odd depends on the
  odd component only and λ, Φ₂ on the 2-component only.
- **Slip:** "(â(1) + â(χ₈)) S_g(X; 1) = 2 · (average over H₈ of the function) · S_g(X; 1)". With
  â(ψ) = |Cl|^{−1} Σ f ψ̄, â(1) + â(χ₈) = (2|H₈|/|Cl|)·avg_{H₈} f = avg_{H₈} f, since [Cl : H₈] = 2. Delete the
  "2 ·". (The lemma's statement has no 2 and is right: f ≡ 1 must give S_g(X; 1). The factor cancels in every
  ratio, so no κ changes.)

### §4.5 Conclusion — holds
- "Squares N are O(√X)": the number of primitive (r, s) with r² + s² = k² ≤ X is O(√X log X); harmless.

### §5 Theorems P′, P″ — the counting holds; one arithmetic error in the closing paragraph
- Splitting off the 5-part, the tail bound (Σ_{P>Y} 2^{ω(P)}/P · X/√log X + X^{3/4+ε}, split at P = √X), the
  dominated convergence, χ_p = (·/p)∘N as a ray class character of conductor p non-trivial on H₈, independence of
  λ and the χ_p by conductors, the shares ½·2^{−|S|} and 2^{−|S|}·1[Σ e_p/2 odd], and both closed forms: all
  re-derived; right.
- Disjointness: right (and checked on the data).
- **"What is left over" is wrong** (§1.1): replace by "F with s ≡ 0 (mod 8): 0.4533; classes with S ≠ ∅ and every
  (d/p) = +1 whose B′ sign is +1: 0.0232; classes with S ≠ ∅ and every (d/p) = −1 with Σe_p/2 even: 0.0018; mixed
  (d/p): 0.0007 (total 0.4790)."

### §6 Ordering by height — outlined only (as the file says)
- The outline is the standard route (Größencharacters (π/|π|)^{4k}, Weyl's criterion in angle uniformly over the
  classes of Lemma 5, then sandwich the region {|π| ≤ Hρ(θ)} between unions of sectors; √log(H²ρ²) ~ √log H² makes
  the factor ∫ρ² cancel). Not covered by Loughran–Matthiesen Lemma 2.8 (infinite-order characters).
- Data agree (§1.4: odd height and OP height give the same shares as N within 0.001 at comparable sizes).

## 3. P0 against the repository's density statements (05:10 UTC)

- **Same statement, same proof.** MS.md §8.2 (LEDGER row "Moonshot arithmetic"; RESULTS_INDEX R-085-DENS, tier D;
  BEYOND_THE_WALL "Density bound") bounds A(X) = {coprime n < m ≤ X : every q ≡ 5 (mod 8) has even exponent in
  m² + n²} by Σ_{N ≤ 2X²} r₂(N)·1_good(N) ≪ X²/(log X)^{1/2}, with the same multiplicative g (g(p) = 2 on p ≡ 1 (8))
  and Shiu/Halberstam–Richert in place of Selberg–Delange. P0 counts {c ∈ Sel²(E′)} ⊂ A(H) (by Theorem 1, which is
  P5 ∧ P2) with the same function and the same exponent. P0 bounds a set contained in A(H) by the bound already
  proved for A(H); it is not stronger. Density zero itself is Result 1b (R-G1-DENS, argued). The rate is also a
  special case of Loughran–Smeets 2016 Thm 1.2 with Δ = 1/2 (LEDGER row "Δ = 1/2", counting bound tier E).
- The only new words in P0 are "c ∉ Sel²(E′), D_c has no ℚ_p-point": Theorem 1's "only if" direction, which REV-B
  passed.
- **Recommendation:** no new LEDGER row for P0. Add one sentence to THEOREM_P §2: "This is MS.md §8.2
  (R-085-DENS), restated for c ∈ Sel²(E′) by Theorem 1; we include it only for the framing." Its tier is that of
  R-085-DENS.

## 4. What P′ and P″ inherit (05:11 UTC)

- **P′ needs Theorem B′ without hypothesis** (LAWS.md §1, Lemma A′). I read Lemma A′ against PROOF.md §3 (Part A)
  place by place: the only place where Part A uses (F1) is "p | N", and only through (2/p) = 1; at p ≡ 5 (8) with
  (E1), N = p^{2e}N₁ and N is a ℚ_p-square iff (d/p) = 1, which is (E2), so t = 1 gives a point. **Lemma A′ holds.**
  Theorem B′'s sign (PROOF.md §13) was passed by REV-B as a conditional statement; Lemma A′ removes the condition.
  Numerics (§1.5 and below): s0 ∈ Sel² and ⟨c, s0⟩ = −1 on every K_B′ class tested; s0 ∉ Sel² whenever some
  (d/p) = −1.
- **P″ needs Theorem OP** (LAWS.md §2: Lemmas O1–O3 "proved", O4 "outlined"; r32 O4.md: O4 "proved").
  - O4.md §1 (Lemma T for c = (1, δ, δ), any δ): REV-B's tangent-lemma computation was done at a generic point of
    the family with c_j free (REV-B report §1), so it covers δ = 2d. Holds.
  - O4.md §2: I re-derived the cone Q_r for the OP member (v² − w² = (γ − α)/δ · z² = d f⁴ a z², point (f m², f n², 1)),
    the tangent identity N(z0ξ − zξ0) = −z z0 · (tangent form) on the conic, and the two product-formula drops
    ((−2z0, 2d) and (−2, 2d)). **Lemma O4 holds as a transfer of PROOF.md §5–§6**, on the same quoted inputs
    (FSS's formula and its assignment) as Theorem B.
  - Not reviewed here (outside this brief): LAWS.md Lemmas O1–O3 and r30 OP_ANALOGUE.md Propositions 2, 3, 5 (the
    2-adic term (−1)^{e/4}, the term (2/p)₄ at p | d, the "only if" of the Selmer criterion). No separate review has
    read them. O4.md §3 (Lemma F1) is not used by Theorem P and was not reviewed.
  - Numerics: REV-B's code (a third program, beside r29's cassels_own and the closed form) gives ⟨c, s0′⟩ = −1 and
    s0′ ∈ Sel² on every K_OP class tested, +1 on the Σe_p/2-even controls (§1.5 and below).
- So P″ is "proved given Theorem OP", and Theorem OP is AI-written with one AI read of its transfer step (this one)
  and none of its local computations.

## 5. Prior art (searches 05:05–05:12 UTC; arXiv pages fetched where named)

- **Magic squares of squares, positive proportion or edge ratios:** none found. Searched arXiv/web for positive
  proportion and density statements on 3×3 magic squares of squares and on edge ratios. Found only: Rome–Yamagishi
  arXiv:2406.09364 (n × n magic squares of squares exist for n ≥ 4; no 3×3 density statement), Hill
  arXiv:2510.08286 (claimed non-existence; already discussed in the repository), and survey material. No novelty is
  claimed by me either way: absence in a few searches proves nothing.
- **The analytic input:** Loughran–Matthiesen, "Frobenian multiplicative functions and rational points in
  fibrations", arXiv:1904.12845 v2, J. Eur. Math. Soc. 26 (2024) 4779–4830. Definitions 2.1, 2.5–2.6 and Lemma 2.8
  (read in the arXiv text) are a Selberg–Delange theorem for complex-valued frobenian multiplicative functions over
  ℚ, with twists by characters allowed. As shown in §2 (Lemma 4) it applies to the Gaussian ideal sums of Theorem P
  through a_n(ψ) = Σ_{N𝔞=n} g(𝔞)ψ(𝔞). Serre 1976 (frobenian supports) and Tenenbaum II.5 are the classical sources
  it rests on. This is the citation THEOREM_P should use; it makes Lemma 4 a checked application of a published
  lemma rather than "standard, not opened".
- **Closest analogues in method (explicit Cassels–Tate values by quartic/Rédei symbols, then densities):**
  - Z. Wang, arXiv:1511.03810 and arXiv:1511.03813 (Sci. China Math.): congruent number curves E(n), n ≡ 1 (8)
    with prime factors ≡ 1 (4); rank 0 with Sha[2^∞] ≅ (ℤ/2)², and its distribution, by counting prime factors by
    residues mod 16 and residue symbols (abstracts and search snippets only).
  - S. Xu, arXiv:2609.03238 (Sept 2026): Cassels pairing matrices for congruent number curves with entries in
    quartic and Rédei symbols, governing fields, densities via Chebotarev (abstract and one search snippet read).
    Lei–Xu arXiv:2609.23419: higher descent for the 3/5 congruent number problem (abstract read; no density
    statement). These are the two the conductor cited; neither treats magic squares.
  - Poonen–Stoll (Annals 1999): a positive proportion of hyperelliptic Jacobians with non-square Sha, via the
    Cassels–Tate pairing; a different family and method.
- Reading: the shape "an explicit Cassels–Tate value is a Hecke/quartic character on a frobenian family, so a
  positive proportion is closed" is known in the congruent-number literature. Its application to the edge-ratio
  family of the magic square of squares was not found. The analytic step is routine for a specialist.

### 1.6 The sign-law check, larger random samples (05:12 UTC)
Driver laws_check2.py (same as 1.5, random sample by seed, REV-B's local-consistency flag recorded).
- N ≤ 10⁹ (seed 11; laws_check2.tsv): 25 each of K_B, K_B′, K_OP and 8 each of the four "+1" controls and of
  "mixed": 107 of 107 as predicted; every local term point-independent.
- N ≤ 10¹⁰ (seed 23; laws_check3.tsv; largest N = 9,997,849,409): 200 K_B (⟨c, s0⟩ = −1), 200 K_B′ (s0 ∈ Sel², −1,
  s0′ ∉ Sel²), 200 K_OP (s0 ∉ Sel², s0′ ∈ Sel², ⟨c, s0′⟩ = −1); 50 each of F with s ≡ 0 (8), B′-sign +1, OP-sign +1
  (all +1) and mixed (neither s0 nor s0′ in Sel²). **850 of 850 as THEOREM_P's three sets require**; every pairing
  locally consistent at two independent points per place.
- So on the classes Theorem P″ counts, the three laws (as computed by a program independent of the wall session's)
  close exactly K_B ∪ K_B′ ∪ K_OP in these samples. This is numerical support for Theorems B, B′, OP on the counted
  sets, not a proof.

## 6. Verdicts, tiers, replacement text (AI review (Claude), not a person's)

### 6.1 Verdict per statement
| statement | verdict | tier I would give |
|---|---|---|
| P0 (c ∈ Sel²(E′) for ≪ H²/√log H ratios) | holds; **the same statement and proof as MS.md §8.2 (R-085-DENS)**, restated through Theorem 1; not stronger | no new row; R-085-DENS's tier |
| Lemma 1 (classes ↔ primitive ideal pairs) | holds | C |
| Tier A = (S_A) + (C) + N non-square; partner invariance | holds (34 tables symmetric under ±, inversion, partner map; 0 member disagreements to N ≤ 10⁸) | C (finite exact check + argument) |
| Lemma 2 (ρ₂ = 1) | holds (re-derived) | C |
| Lemma 3 (λ = (−1)^{s/4} a character; values on primes) | holds (Gauss's criterion quoted, classical; identity checked on 764,120 classes) | C |
| Lemma 4 (Selberg–Delange with frobenian support, Hecke twists) | holds; as written it cites "Tenenbaum Part II Ch. 5" and unopened Serre/Odoni; replace by Loughran–Matthiesen Lemma 2.8 (§6.2) | C after the replacement |
| Lemma 5 (congruence conditions) | holds with one slip (spurious factor 2 in the proof; statement right) | C after the fix |
| **Theorem P** (κ_B = 0.45331, ordered by N) | **holds with small gaps** (citation of the analytic lemma; factor-2 slip in Lemma 5's proof; δ_odd > 0 unstated, §7.2), all closed by §6.2 and §7.2; given Theorem B, Corollaries 2 and 4 | **C**, as an implication from Theorem B; the same tier as Theorem B (REV-B: C, Cassels' formula quoted) |
| **Theorem P′** (κ = 0.47647) | **holds** given Theorem B′ (PROOF.md §13, REV-B: C as conditional) and Lemma A′ (LAWS.md §1; read here: holds) | **C**, same caveat |
| **Theorem P″** (κ = 0.52097) | the counting **holds**; it rests on Theorem OP. [Revised 05:24 UTC, §4b:] Theorem OP read here in full (Lemma O4, O2, O3, Props 2, 3, 5): holds (the gap I first reported in §4b is retracted in §4c) | **C** on the same terms as P, P′ (first separate read of Theorem OP: a second reader is prudent) |
| §5 "What is left over" | **fails** (0.0463 should be 0.0250; the three leftovers must sum to 0.4790) | replace (§6.2) |
| §6 ordering by height | outlined only (as the file says) | not a claim; data agree (§1.4) |
| r30 POSITIVE_PROPORTION.md | an outline, superseded by THEOREM_P; numbers consistent ("κ ≈ 0.0225 more" for B′ should be 0.0232) | — |
| r30 ρ₂ = 1 (check_rho2.py, rho2.txt) | holds (my own enumeration mod 64 agrees) | C (finite check) |
| r29 NOTE §1 (heuristic) | the local factor (p²−1)/(p²+1) is right (P(v_p = 0) = (p−1)/(p+1), P(v_p even ≥ 2) = 2/(p+1)², re-derived); data reproduced exactly by my program | heuristic, superseded |
| LAWS.md §1 Lemma A′ ((E1) ∧ (E2) ⇒ s0 ∈ Sel²) | holds (read against PROOF.md §3; 200 + 50 classes numerically) | C |
| r32 O4.md §1–§2 (Lemma O4) | holds as a transfer of PROOF.md §5–§6 (REV-B's tangent lemma was computed for general c_j) | C on the same quoted inputs as Theorem B |

Whether C or D (second kind) for the analytic step: the only quoted analytic theorem is Loughran–Matthiesen
Lemma 2.8 (itself from Tenenbaum Thm II.5.3). Its statement and definitions were read from the arXiv text and its
hypotheses were checked here for the functions used. The repository's practice for quoted, read and checked
theorems (Cassels' formula in Theorem B) is C. If the owner counts L–M Lemma 2.8 as "a quoted theorem the review
could not check", Theorems P, P′ and P″ become D (second kind). As THEOREM_P is written today (no exact theorem cited;
Serre/Odoni and Hecke "not opened"), D (second kind) is the honest label until the citation is fixed.

### 6.2 Replacement text for THEOREM_P.md (plain English; for the integrator)

**§0, table rows.** Replace the status column by:
- P0: "the repository's density bound (MS.md §8.2, R-085-DENS), restated for c ∈ Sel²(E′) by Theorem 1; not a new
  statement".
- P: "proved, given Theorem B and Corollaries 2 and 4; ordered by N".
- P′: "proved, given Theorem B′ (PROOF.md §13) and Lemma A′ (LAWS.md §1); ordered by N".
- P″: "proved given Theorem OP (LAWS.md §2, r32 O4.md); Theorem OP's local computations are not yet reviewed".
- height ordering: "outlined (§6); not claimed".

**§1, the referee point.** Replace by: "Checked by REV-P: each of the 34 class tables is invariant under x ↦ −x,
x ↦ 1/x and the partner map x ↦ (x + 1)/(x − 1), and contains none of 0, 1, −1; cond8 and cond32 close both
members exactly when s ≡ 2 (mod 4). So `closed()` is partner-invariant and Φ is a function of π mod 2³·Π_{q∈Q} q,
invariant under π ↦ −π, π ↦ π̄ and r ↔ s. A second program found no member disagreement among the 1.96·10⁷ pairs
with N ≤ 10⁸. The primes 7, 17, 31, 47 are already in modp_classes.txt."

**§2, after the proof of P0.** Add: "This is the bound of MS.md §8.2 (R-085-DENS; a special case of
Loughran–Smeets 2016, Theorem 1.2, with Δ = 1/2), restated for the set where c ∈ Sel²(E′); that set lies inside
the set MS.md counts. It is stated only for the framing." In the proof, replace "= ½ log ζ(s) + O(1)" by "equals
½ log(ζ(s)L(s, χ₋₄)L(s, χ₈)L(s, χ₋₈)) plus a function holomorphic on Re s > ½", and delete "r₂(B) ≤ 4τ(B)".

**§3, Theorem P.** Begin: "Order tier-A partner classes by N = r² + s² = (m² + n²)/2."

**§4.2, last sentence.** Replace "(it takes both values on primes, by Chebotarev in ℚ(ζ₈, 2^{1/4}))" by "(λ(𝔭) = −1
for 17 = 1² + 4², and λ(𝔭) = +1 for 73 = 3² + 8²)".

**§4.3, proof of Lemma 4, the analytic step.** Replace the sentences from "Hecke L-functions of ℚ(i) …" to
"… gives (b)." by: "Put a_n(ψ) = Σ_{N𝔞 = n} g(𝔞)ψ(𝔞). It is multiplicative on ℕ, |a_n(ψ)| ≤ τ(n), and for a prime
p, a_p(ψ) = 1[p ≡ 1 (mod 8)]·(ψ(𝔭) + ψ(𝔭̄)), a class function of Frob_p in the ray class field K_𝔪 of ℚ(i), which
is Galois over ℚ because 𝔪 is a rational integer. So a(ψ) is a frobenian multiplicative function (Loughran–Matthiesen,
J. Eur. Math. Soc. 26 (2024), Definitions 2.5–2.6). Its mean is ½ if ψ ∈ {1, χ₈} and 0 otherwise (by Chebotarev in
K_𝔪, the primes over p ≡ 1 (mod 8) are equidistributed in H₈, and ψ ∉ {1, χ₈} is non-trivial on H₈). Their Lemma 2.8
gives Σ_{n≤x} a_n(ψ) = c_ψ x (log x)^{m−1} + O(x (log x)^{m−2}) with m the mean, and c_1 > 0. Hence (a) with
C_g = c_1, and (b) in the weaker form S_g(X; ψ) ≪ X/log X, which is all that is used." Keep the local-factor
computation at p ≡ 5 (mod 8).

**§4.4, proof of Lemma 5, Fourier step.** Replace "= 2 · (average over H₈ of the function) · S_g(X; 1)" by
"= (average over H₈ of the function) · S_g(X; 1), since â(1) + â(χ₈) = |Cl_𝔪|^{−1} Σ_x f(x)(1 + χ₈(x)) and
[Cl_𝔪 : H₈] = 2".

**§4.5.** Replace "Squares N are O(√X)" by "Classes with N a square number O(√X log X)".

**§5, "What is left over".** Replace the paragraph by: "Classes not reached by the three laws: F with s ≡ 0 (mod 8)
(0.4533); classes with S ≠ ∅, every (d/p) = +1 and B′ sign +1 (0.0232); classes with S ≠ ∅, every (d/p) = −1 and
Σ e_p/2 even (0.0018); classes with mixed (d/p) (0.0007). Total 0.4790 = 1 − 0.5210."

**§0, the comparison line.** Replace "These match the heuristics of rounds 29–30 (0.4533, 0.4758, 0.0445, 0.520)" by
"Rounds 29–30 predicted the same constants. A second program (REV-P) finds, at N ≤ 10¹⁰ on 748,201 tier-A classes:
0.4518, 0.4756, 0.0478, 0.5234. The approach to the limits is slow (relative error of order 1/log X), and the
leading correction has the sign seen."

**§8, references.** Add: "D. Loughran, L. Matthiesen, Frobenian multiplicative functions and rational points in
fibrations, J. Eur. Math. Soc. 26 (2024) 4779–4830 (arXiv:1904.12845), Definitions 2.1, 2.5–2.6, Lemma 2.8 (read in
the arXiv text by REV-P)."

### 6.3 What a person must check
1. Loughran–Matthiesen Lemma 2.8: its statement in the published version, and that a_n(ψ) meets its hypotheses
   (frobenian at primes in K_𝔪/ℚ; |a_n| ≤ τ(n); bounded at prime powers). Read here from arXiv v2 only.
2. Lemma 5's handling of μ₄ (the "odd real part" half of the preimage of H₈ is a product set) and of split q ∈ Q
   dividing 𝔞 (the j-decomposition). One page.
3. §5's dominated convergence over the 5-part (tail split at P = √X).
4. The inputs: Theorem B (Cassels' formula as quoted from FSS/Shukla–Stoll; REV-B's list), Theorem B′ with
   Lemma A′, and for P″ Theorem OP: LAWS.md Lemmas O2–O3, r30 OP_ANALOGUE.md Propositions 2, 3, 5 and r32 O4.md,
   read once, by this review only (§4a–4c).
5. Gauss's criterion for (2/p)₄ (classical; quoted).
6. The finite checks (34 tables' symmetries; ρ₂): rerun <workspace>/revp cells (five-line Python).
7. That "tier A" in the count is exactly `closed()` plus the full P5 clause of `IsMSS.edge_norm` (as the brief says),
   and that the census's own 425 exceptions (m ≤ 1000) are an instance of it (they are: Result 1b).

### 1.7 N ≤ 10¹¹, and a semi-empirical test of the §5 decomposition (05:21 UTC)
- fast_1e11.txt: 1.96·10¹⁰ pairs scanned, 7,242,429 tier-A classes (squares included), 0 member disagreements
  (`closed()` on both members of every census survivor), Gauss product identity 0 failures, 4 | s and N ≡ 1 (8) on all.
| N ≤ | T | in F | sign −1 in F | K_B | K_B ∪ K_B′ | K_OP | all three |
|---|---|---|---|---|---|---|---|
| 10⁹ | 77,217 | 0.9075 | 0.5023 | 0.4559 | 0.4780 | 0.0467 | 0.5247 |
| 10¹⁰ | 748,201 | 0.9023 | 0.5007 | 0.4518 | 0.4756 | 0.0478 | 0.5234 |
| 10¹¹ | 7,192,094 | 0.9012 | 0.5003 | 0.4509 | 0.4751 | 0.0476 | 0.5227 |
| limit | | 0.9066 | 0.5 | 0.4533 | 0.4765 | 0.0445 | 0.5210 |
- The data have not turned towards the limits by 10¹¹. To see whether this is the slow approach or a wrong constant
  I tested the decomposition of §5 directly at finite X, with no asymptotics: write a tier-A class as a 5-part 𝔟
  (norm P, 2^{|S|} choices) times an F-class of norm ≤ X/P, assume the congruence conditions are equidistributed
  under the shift by 𝔟 (Lemma 5) and the conditions on (d/p), λ have their exact frequencies 2^{−|S|}, ½; take for
  F(Y) the observed count. Predicted vs observed (cell "Semi-empirical prediction from the F-count"):
  - N ≤ 10¹¹ (12,323 5-parts): T 7,190,684 vs 7,192,094 (0.02%); K_B′ 176,052 vs 174,639 (0.8%); K_OP 338,219 vs
    341,985 (1.1%). At 10¹⁰: T 747,122 vs 748,201; K_B′ 17,901 vs 17,815; K_OP 34,499 vs 35,744.
- So the finite-X data are explained by the decomposition used in the proof. What remains for the limit is only
  F(X/P)/F(X) → 1/P, true because F(Y) ~ C Y/√log Y; the gap F(X/P)/F(X) − 1/P ≈ (1/P)·log P/(2 log X) is what keeps
  the observed shares away from κ (in F below 0.9066, K_OP above 0.0445). **The data support the constants as
  stated.** The approach is logarithmically slow; no finite count can show the limit itself.

### 4a. Theorem OP read in part (05:21–05:23 UTC) — addendum to §4
Read line by line in r30 OP_ANALOGUE.md and r31 LAWS.md §2, re-deriving each identity by hand:
- OP_ANALOGUE Lemma 1: D_c's equations (x − e2 = u² + 2Nam², x − e3 = u² − 2Nan²), Q_r: v² − w² = d f⁴ a, the chart
  X = fNt, Y = fa/t, L = −f²Na(t − 1)²/t, u² = N·G(t)/(2t²) with G = N²t⁴ − 2a²t² + a² and its two other forms, and
  (★) T_v = (−Nat, 2d)_v. **Holds.**
- Proposition 2 (T₂ = (−1)^{e/4}), both parity cases: A = Nt² ∓ a runs over 8ℤ₂; A = 2^{1+ν}A′ makes v₂(G) odd;
  t² ≡ 1 + A (mod 16) is independent of the choice of A′, so A′ mod 16 can be chosen to make 2G a square;
  t² ≡ 1 or 9 (mod 16) as 8 | e or e ≡ 4 (mod 8); t ≠ 1. **Holds.**
- Proposition 3 (T_p = (2/p)₄ at p | d): the point (2t² ≡ 1, v_p(1 − 2t²) = 1 adjustable), and the Hilbert symbol
  (p^k u, p w)_p = (u/p)(w/p) for k odd, p ≡ 1 (4); (a/p) = (2m²/p) = 1; (t/p) = (2/p)₄. **Holds.**
- Proposition 5 (s0′ ∉ Sel² if some p ≡ 5 (8) has (2d/p) = −1): the covering equations, Z a unit, the valuation
  argument with the anisotropic form, U₁² ≡ −2(m²f′)² and (−2/p) = −1. **Holds.**
- LAWS Lemma O2 (T_v = 1 at ∞, p ∤ 2Na, p | a, p | N with even exponent): **holds.** Lemma O1 at p | N with even
  exponent (the character-sum count A = (p − 3 − 2χ(2))/2, B = (p − 1)/2): **holds.** Lemma O3, 2-adic cases and
  the case p | d: **hold.**
- Not read line by line: Lemma O1 at p | m, p | n (p ∤ 2N); Lemma O3 at p | m, p | n, p | a and at p ≡ 1 (8),
  p | N with even exponent and (2d/p) = −1. Numerically these are covered by REV-B's local-solubility code on the
  850 classes of §1.6 (c, s0′ ∈ Sel² exactly as predicted).
- Remark that shortens the proof: **Lemma O1 is not needed for the closure.** If c ∉ Sel²(E′), D_c has no rational
  point and the ratio is closed anyway; if c ∈ Sel², local points exist and the pairing argument runs. Only the
  "if" half of Lemma O3 (s0′ ∈ Sel²) and the local terms are essential. The same remark applies to Theorem B′
  (Theorem 1's "if" direction is not needed there either).
- Revised reading for P″: Theorem OP holds in every part I read; the parts left are routine local solubility
  checks of the kind REV-B passed for Part A, and they are covered numerically. I keep P″'s unconditional tier at D
  only because no review has read Lemma O3's remaining cases; one more page of reading would put it level with P′.

### 4b. Theorem OP: the remaining cases, and one gap (05:23–05:24 UTC)
I then read the cases left in 4a.
- Lemma O1 at p | n (p ∤ 2N): holds, with one point the text skips. w must be a unit. When the needed class is
  "square" ((2N/p) = 1, so (2/p) = 1 and p ≥ 7), the count of x ≢ 0 with x² + c² a non-zero square is
  (p − 3 − Z)/2 ≥ 1 (Z = 1 + χ(−1) ≤ 2). When it is "non-square", every such x is ≢ 0. So a unit w exists. p | m:
  the same. (Lemma O1 is not needed for the closure anyway: 4a.)
- Lemma O3 at p | n, at p | a, and at p ≡ 1 (8), p | N with even exponent and (2d/p) = −1: hold. In the last case I
  re-derived V*² − 2dW*² = 2aN′²p^k and V*² − 2dU*² = 2aN′m² from U*² = ρ₀² + W*².
- **Gap in Lemma O3, case p | m, p ∤ 2N, (−2/p) = −1, (2d/p) = 1.** The text takes "U a unit with U² + n⁴f² a
  non-zero square (W² − U² = c² has p − 3 ≥ 2 solutions with U ≢ 0)". The p − 3 solutions include those with W ≡ 0
  (two of them when (−1/p) = 1). At p = 5 these are all of them: with c² ∈ {1, 4} mod 5, U² + c² is never a non-zero
  square for U ≢ 0 (checked by hand: U² ∈ {1, 4}, U² + c² ∈ {0, 2, 3}). So the written proof fails when 5 | m (m
  the even-or-odd member coordinate) and (2d/5) = 1. **The lemma is still true there:** take v_p(U) < 0 (e.g.
  U = 1/p). Then V² = 2dU²(1 + O(p)) and W² = U²(1 + O(p)) are squares because (2d/p) = 1, exactly as the text does
  in the case p | n. Replacement text for LAWS.md §2.4, case p | m: "If (2d/p) = 1, take v(U) < 0 (then V² ≈ 2dU²
  and W² ≈ U²)." For p ≥ 7 the text's own choice also works.
- With this fix, every case of Lemmas O2 and O3, Propositions 2, 3, 5 and Lemma O4 has now been read by this
  review (O1 too, though the closure does not need it). Theorem OP rests on the same quoted inputs as Theorem B
  (Cassels' formula from FSS with the Shukla–Stoll assignment; REV-B's tangent lemma for general c).
- **Revised verdict for P″:** holds, given Theorem OP (see §4c: no fix needed); tier C on the same terms as P and P′
  (this review is the first separate read of Theorem OP; a second reader would be prudent because it is new).

### 4c. Correction: the "gap" of §4b is not a gap (05:25 UTC)
- My own check (cell "Check the p=5 gap case of Lemma O3"): (a) mod 5 no unit U makes U² + c² a non-zero square,
  as claimed; but (b) among the 850 classes of §1.6, none has 5 dividing an OP coordinate with (2d/5) = 1. Reason:
  if p | m and p ∤ N, then N ≡ n² (mod p) and (2d/p) = (2N/p) = (2/p). So the case "(−2/p) = −1 and (2d/p) = 1"
  forces (2/p) = 1 and (−1/p) = −1, i.e. p ≡ 7 (mod 8). Then −1 is a non-residue, no solution has W ≡ 0, and the
  text's count p − 3 ≥ 4 is right. p = 5 never occurs in that case.
- **Retracted:** the gap in §4b. Lemma O3 holds as written. An optional clarifying sentence for LAWS.md §2.4, case
  p | m: "Here (2d/p) = (2/p), so the case (2d/p) = 1 has p ≡ 7 (mod 8) and −1 is a non-residue: W ≢ 0."
- Theorem OP: holds in every case read (all of O2, O3, O4, Props 2, 3, 5; O1 too, not needed). P″: C on the same
  terms as P and P′.

## 7. Further points (05:26 UTC)

### 7.1 Loughran–Matthiesen's hypotheses, as stated in the arXiv text (re-read 05:26 UTC)
- Def. 2.5: ρ multiplicative is ε-weak frobenian if its restriction to primes is frobenian, |ρ(n)| ≪_ε n^ε, and
  |ρ(p^k)| ≤ H^k for some H. Def. 2.6: frobenian multiplicative = ε-weak frobenian for every ε ∈ (0, 1).
  Prop. 2.7: F(s) = ζ(s)^{m(ρ)}G(s), G holomorphic on Re s > 1 − C/log(|Im s| + 3) with |G| ≪ (1 + |Im s|)^{1/2}.
  Lemma 2.8: Σ_{n≤x} ρ(n) = c_ρ x (log x)^{m(ρ)−1} + O(x (log x)^{m(ρ)−2}); c_ρ > 0 if ρ is real, non-negative and
  m(ρ) ≠ 0. Its proof cites "[42, Thm. II.5.3]" (Selberg–Delange).
- For a_n(ψ) = Σ_{N𝔞=n} g(𝔞)ψ(𝔞): frobenian at primes (a class function on Gal(K_𝔪/ℚ)); |a_n| ≤ τ(n) ≪ n^ε;
  |a_{p^k}| ≤ 2 (primitive ideals of norm p^k: at most 𝔭^k, 𝔭̄^k), so H = 2. All hypotheses hold.

### 7.2 One unstated step: δ_odd > 0
Theorem P divides by 𝒯(X); Lemma 5 gives 𝒯(X) ~ δ_odd · S_{g_A}(X; 1), so δ_odd > 0 is needed and is not stated.
It holds: δ_odd is a finite product of local densities, and at each q ∈ Q the class π ≡ 1 (mod q) passes (the odd
member has m/n ≡ 1, the OP member has q | s, and none of the tables contains 1; §1.2). Replacement text for §4.5,
first bullet: "δ_odd > 0, because π ≡ 1 (mod q) passes the test at every q ∈ Q (no table contains 1, and the test
is skipped when q | s)."

### 7.3 Steps that are standard but not written out in THEOREM_P (the brief's question)
1. Lemma 4's analytic input (now a citation with checked hypotheses: §7.1).
2. "The degree-one primes over p ≡ 1 (8) meet every class of H₈" (Hecke/Chebotarev for ray classes of ℚ(i)); used to
   say ψ ∉ {1, χ₈} has mean 0. Standard.
3. Ray class group of ℚ(i) mod 𝔪 = (ℤ[i]/𝔪)^×/μ₄ (class number 1). Standard.
4. The extension of λ from H₈ to Cl_(16) (characters of subgroups of finite abelian groups extend). Standard.
5. §6 (height ordering): Hecke's Größencharacter L-functions, a zero-free region for each fixed k, Weyl's criterion
   in angle, and the sector sandwich. Standard in outline; not written, and not covered by L–M Lemma 2.8.
Nothing else in §§1–5 is left to the reader; the rest is written and I re-derived it.

## 8. Summary (05:26 UTC)

- **What is counted:** tier-A partner classes, ordered by N = r² + s² = (m² + n²)/2. Tier A = `closed()` on either
  member (they agree: the 34 tables are partner-invariant) plus the full P5 clause of `IsMSS.edge_norm`, N not a
  square. Partner classes, odd ratios and OP ratios are the same set under Lemma 1.
- **Constants:** κ_B = ½Π(p²−1)/(p²+1) = 0.4533081, κ_B′ = ½Πp²/(p²+1) = 0.4764722,
  κ_OP = ½[Πp²/(p²+1) − Πp²(p²−1)/(p²+1)²] = 0.0444947, total 0.5209669 (p ≡ 5 mod 8, p < 10⁷). All right.
- **Data:** my own count reproduces r29's d32000b.txt exactly; at N ≤ 10¹¹ (7,192,094 non-square classes) the shares
  are 0.4509, 0.4751, 0.0476, 0.5227. A semi-empirical model built only from the §5 decomposition and the observed
  F-count predicts the totals to 0.02% and the B′ and OP counts to about 1%. The gap to κ is the expected
  1/log X term. The three sign laws, computed with REV-B's independent pairing code on 32 + 107 + 850 tier-A classes
  (N up to 10¹⁰), closed exactly the sets THEOREM_P counts.
- **Verdicts:** P0 holds and is the repository's existing bound (R-085-DENS), not stronger. P, P′, P″ hold (ordered
  by N), with small gaps closed by replacement text: cite Loughran–Matthiesen Lemma 2.8 for Lemma 4; delete a
  spurious factor 2 in Lemma 5's proof; state δ_odd > 0. The "What is left over" paragraph fails (0.0463 → 0.0250).
  §6 (height ordering) is an outline. Theorem OP (for P″) was read here in full and holds (a suspected gap at p = 5
  was checked and retracted).
- **Tiers:** C for P, P′, P″ once THEOREM_P cites L–M Lemma 2.8 (inheriting Theorem B's C, with Cassels' formula
  quoted). As written today: D (second kind). No new row for P0. Height ordering: no tier (outline).
- **Must check (person):** §6.3 and §7.1.
- Scratch and outputs: <workspace>/revp/ (count.c, laws_check.py, laws_check2.py, fast_1e8/1e9/1e10/1e11.txt,
  both_1e8.txt, laws_check*.tsv). Nothing pushed, sent or written to the repository.

