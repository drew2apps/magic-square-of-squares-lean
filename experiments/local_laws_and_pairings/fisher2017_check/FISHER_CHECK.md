Written by an AI model, not read by a person.

# Check of the repository's citations of Fisher 2017 against the paper

Agent `fisher`, 27 November 2026. Paper: T. Fisher, "Higher descents on an elliptic curve with a rational 2-torsion
point", arXiv:1509.03234; Math. Comp. 86 (2017) 2493-2518 (DOI 10.1090/mcom/3163; bibliographic data read from the
AMS page).

## What was read, and how (read this first)

- **Version read: arXiv v1 (dated 10 September 2015), the only version on arXiv.** The Math. Comp. version (the AMS
  page says revised 16 March 2016) was NOT read; its numbering may differ. Every number below is v1's.
- **Still not a direct reading.** A direct download (curl of the PDF, the TeX source, ar5iv) was refused by the
  sandbox proxy (403). The paper was read through WebFetch, which answers through a small model. What changed
  compared with the earlier summaries: (1) the ar5iv HTML (881,019 characters) was walked through completely in
  overlapping parts of 100,000 characters (offsets 0, 60k, 100k, 150k, 200k, 250k, 300k, 340k, 400k, 500k, 505k,
  575k, 598k, 600k, 690k, 700k, 800k) with narrow questions; (2) the main statements were asked again of a second
  source, the arXiv PDF (two calls). "2 sources" below means ar5iv and PDF gave the same answer; "2 readings"
  means two differently worded questions of the same source; "1 reading" is weaker.
- No proof in the paper was checked. No formula was checked numerically. No script was written.

Status words: "agrees" = the repository's statement matches the paper as read (strength given in the last column);
"differs" = a difference in wording, attribution or hypothesis, described; "not confirmed" = could not be settled.

## The paper's statements, as read (v1 numbering)

- Sect. 1 (Introduction): field K a number field. Uses the terms second, third, fourth, fifth, sixth descent; the
  second corresponds to 2-descent on E, the fourth to 4-descent, "extend to a fifth descent", and with full rational
  2-torsion a sixth, corresponding to 8-descent. Global work: conics over K and over quadratic extensions of K;
  Sect. 9 replaces the latter by quadric surfaces over K. Magma function TwoPowerIsogenyDescentRankBound (2.21).
- Sect. 2: phi: E -> E' an isogeny of prime degree p over a number field K. S_1 = S^(phi)(E/K),
  S'_1 = S^(phihat)(E'/K). S_m in S_1 is the image of S^(p^n)(E'/K) if m = 2n and of S^(p^n phi)(E/K) if m = 2n+1;
  S'_m the same with E, E' exchanged. Filtrations (2), (3): E'(K)/phi E(K) in ... in S_3 in S_2 in S_1, and primed.
  An unnumbered identity: rank E(K) = dim E'(K)/phi E(K) + dim E(K)/phihat E'(K) - dim E(K)[phi] - dim E'(K)[phihat].
  - **Theorem 2.1** (m >= 1 an integer; no other hypothesis; Sha need not be finite). (i) m odd: alternating
    pairings Theta_m on S_m x S_m and Theta'_m on S'_m x S'_m, values in F_p, kernels S_{m+1}, S'_{m+1}. (ii) m even:
    a pairing Theta_m on S_m x S'_m, left kernel S_{m+1}, right kernel S'_{m+1} (not called alternating).
    After it: each pairing computed leaves the rank bound or lowers it by an even number; "in this paper p = 2".
  - **Lemma 2.2**: the bound from p^n-descent is
    rank E(K) <= dim S_{2n-1} + dim S'_{2n} - dim E(K)[phi] - dim E'(K)[phihat]. No swapped version is stated.
  - Remark 2.3: the orders of Sha[p^n] from the S_m.
- Sect. 3: **Theorem 3.1** (psi an isogeny C -> D of elliptic curves): (i) <psi x, y> = <x, psihat y>; (ii) x is in
  psi(Sha(C)) iff <x, y> = 0 for all y in ker(psihat). The proof of Theorem 2.1 is here. Then, in running text
  (unnumbered display; no theorem number): for x in S^(psi)(E'/K) with covering curve C (a torsor under E',
  Pic^0(C) = E'), T a generator of E'(K)[phihat], b a K-rational divisor on C in the class of T, f in K(C) with
  div f = p b, and y in S^(phihat)(E'/K): <x, y> = sum_v (f(P_v), y)_v, P_v in C(K_v) off the zeros and poles of f,
  ( , )_v the local pairing (5) on H^1(K_v, E[phi]) x H^1(K_v, E'[phihat]), for p = 2 the Hilbert symbol on
  K_v^*/squares. S(C, f) = {xi : D_xi(K_v) non-empty for all v}, D_xi birational to {f = xi z^p}; equivalently
  xi = f(P_v) mod Im(delta_{phi,v}) for all v; empty if <x, y> != 0 for some y in S^(phihat)(E'/K), otherwise a coset
  of S^(phi)(E/K). The formula applies only when one argument is killed by phi or phihat.
- Sect. 4: Sel(m) = S^(p^n)(E/K) or S^(p^n)(E'/K) (m = 2n), S^(p^n phi)(E/K) or S^(p^n phihat)(E'/K) (m = 2n+1),
  which one being left to the context; the paper says that some S_m, Theta_m there should be S'_m, Theta'_m.
  Theta_m(alpha_1, beta_1) = <alpha_m, beta_1> for any lift alpha_m in Sel(m) of alpha_1. Case m = 3 in three steps;
  Algorithm 4.1; **Lemma 4.2** (the twist xi in S_l with Theta_l(xi, eta) + <alpha_{k+l-1}, eta> = 0); Lemma 4.3.
- Sect. 5 (4-coverings): E: y^2 = x(x^2 + ax + b), (7); delta: E(K)/phihat E'(K) -> K^*/squares, (x, y) -> x;
  C_1: (8) with xi_1; L = K(sqrt(b/xi_1)); (9)-(13); diagram (14); pushout functions f_1..f_4. Sect. 6: Bremner-Cassels.
- Sect. 7 (pushout forms): C in P^3 a quadric intersection with Pic^0(C) = E, T rational of order 2; the four
  singular quadrics are cones over conics Gamma_1..Gamma_4, numbered so that T corresponds to the partition
  (Gamma_1, Gamma_2 ; Gamma_3, Gamma_4); rho: Gal -> S_4 has image in <(1324), (12)>. **(19)**, an extra assumption:
  Im(rho) in <(12), (34)>. Split case: Gamma_1, Gamma_2 over K; non-split: conjugate over a quadratic L. l_1, l_2:
  the tangent planes at points P_1, P_2 of the cones over Gamma_1, Gamma_2 (K-rational, or Gal(L/K)-conjugate);
  the conics have points when C is everywhere locally soluble (Hasse principle). "Pushout form": f quadratic with
  div(f/x_1^2) = 2b, b in the class of T. **Lemma 7.1**: f = l_1 l_2 is a pushout form (divisor
  2(a_1 + a_2 - H), and a_1 - a_2 ~ a_3 - a_4 represents T). (20): non-split case. (21)-(23) and **Theorem 7.2**: D,
  a non-singular quadric intersection, pi: D -> C of degree 2, hyperplane section ~ pi^* a_1 ~ pi^* a_2;
  non-singularity inside the proof (det(Ax + By) proportional to f g, distinct roots). **Theorem 7.3**: pi is a
  phihat-covering (Pic^0(D) = E'); details given in the non-split case; (24) in its proof. f_dag, D_dag from points
  of Gamma_3, Gamma_4; f/f_dag = c h^2, scaled to c = 1. **Theorem 7.4**: H - H_dag represents T' in Pic^0(D) = E'.
  After it: the square of a linear form on D_dag gives a pushout form on D; C_3 of Sect. 5 satisfies (19); so
  Theta_4 on S_4 x S'_4 and S_m, S'_m for m <= 5 can be computed; (25).
- Sect. 8: assumes E(K)[2] full; C an everywhere locally soluble 4-covering; three pushout forms; **Lemma 8.1** and
  (26): Theta_5(alpha_1, beta_1) = <alpha_4, xi + beta_2>; rank E(K) <= dim S_5 + dim S'_6 - 2, the 8-descent bound.
- Sect. 9: Theorem 9.1, Remark 9.2, (27); then: C_4 does not satisfy (19) (its singular fibres are in general over
  a field of degree 4), the limit of the method. Sect. 10: Examples 10.1-10.3.

## Table: each cited statement

Sources column: A = ar5iv, P = arXiv PDF.

| # | Where in the repository | Repository's wording (short) | Paper (v1) | Hypotheses the paper needs; are they met | Verdict | Sources |
|---|---|---|---|---|---|---|
| 1 | `scripts/census/g1_full/rank_fisher_note.md`:14-18; `rank_fisher.py`:12-16; `rank_fisher_theta4.py` NOTATION; `experiments/census_extended/fisher_pairings_rank_one_rows/NOTES.md`:28 | S_1 = S^(phi)(E/Q) (classes d' dividing b'), S'_1 = S^(phihat)(E'/Q) (classes d dividing b); S_m, S'_m images of Sel(m); Sel(2n) = S^(2^n)(E'), Sel(2n+1) = S^(2^n phi)(E), swapped for the primed groups | Sect. 2 (S_m, S'_m); "Sel(m)" is Sect. 4's notation, where E or E' is left to context. Sect. 5's delta (x mod squares on E) is the S'_1 side | phi of prime degree over a number field. Met (p = 2, K = Q) | **agrees** | A (2 readings) + P |
| 2 | note:22-25; `rank_fisher.py`:17-19; `t11_theta.py`:21-23,32; `review_z13.md`:182; `note2/PAIRING_FORMULA_3_2026-11-27.md`:129 (Theta_1) | m odd: Theta_m alternating on S_m x S_m, kernel S_{m+1} (and primed); m even: Theta_m on S_m x S'_m, left kernel S_{m+1}, right kernel S'_{m+1} | Theorem 2.1 (i), (ii) | none beyond row 1; no finiteness of Sha. Holds for full 2-torsion curves too (E_08, E_LU in research-pairing use m = 1) | **agrees** | A (2 readings) + P |
| 3 | note:25; `rank_fisher.py`:19 "[Thm 2.1] ... The images of the rational points lie in every S_m, S'_m and in every kernel"; `rank_fisher_theta4.py`:16 | attributed to Thm 2.1 | Not in the statement of Theorem 2.1. It follows from filtrations (2), (3) (E'(K)/phi E(K) is inside every S_m, hence inside S_{m+1} = the kernel) | - | **differs (attribution only)**; the fact is in the paper | A + P |
| 4 | note:26-27; `rank_fisher.py`:20-21; `t11_theta.py`:32 | 2^n-descent bound: rank <= dim S_{2n-1} + dim S'_{2n} - 2; "and the same with the primes swapped" | Lemma 2.2, with - dim E(K)[phi] - dim E'(K)[phihat] | p = 2: both kernels have one rational point of order 2, so the two terms are 1 + 1 = 2. Met | **agrees** for the stated form. Swapped form: **not in the paper**; it follows by applying the lemma to phihat: E' -> E and rank E' = rank E (one-line argument, depends on Lemma 2.2) | A (2 readings) + P |
| 5 | note:69 and `rank_fisher.py` (5): "Lemma 2.2 with n = 2 gives exactly 2 + 3 - 2 = 3"; t11 NOTES:74, 80 | 4-descent bound exactly 3 | Lemma 2.2, n = 2: dim S_3 + dim S'_4 - 2 (or swapped) | needs S_3 and S'_4 (or S'_3, S_4) exactly; the scripts compute these | **agrees** | as row 4 |
| 6 | note:91-92; `rank_fisher_theta4.py`:17-18 and :844; `rank_fisher_theta4_gen.py` ("rank <= (dim S_4 - 1) + (dim S'_4 - 1) - 2") | "Lemma 2.2 with n = 3 gives 1 + 2 - 2 = 1" from dim S_5 = 1, dim S'_5 = 2 | Lemma 2.2 with n = 3 is dim S_5 + dim S'_6 - 2 (S'_6, not S'_5; so also Sect. 8's bound). The bound dim S_5 + dim S'_5 - 2 follows from the unnumbered rank identity of Sect. 2 with (2), (3); Examples 10.1-10.3 state their bounds that way | - | **differs (citation only)**: the inequality used is right (S'_6 inside S'_5, or directly from the rank identity), but it is not Lemma 2.2 with n = 3 as written | A + P; examples: A, 1 reading |
| 7 | note:28-31; `t11` NOTES:52-55; `t11_lib.py`:320; `rank_fisher_theta4.py`:55-56 | x in Sel(m), curve C; y in the first Selmer group of the other side (m even) or the same side (m odd); <x, y> = sum_v (f(P_v), y)_v; div f = 2b, b rational in the class of the rational 2-torsion point; P_v in C(Q_v) | Sect. 3, running text (no statement number): C a torsor under E', y in S^(phihat)(E'/K), b in the class of the generator of E'(K)[phihat] | P_v off zeros and poles of f; one argument killed by phi or phihat; Hilbert symbol for p = 2. Translation: unprimed Sel(m) is a torsor under E' for m even (y in S'_1, other side) and under E for m odd (paper with E, E' exchanged; y in S_1, same side). Met; `rank_fisher_theta4.py` (C4 under E', y1 in S^(phihat)(E'/Q), pushout for T') is literally the paper's case | **agrees**. The paper states only the E' case; the odd case is the paper's formula with the roles exchanged (my derivation, not a sentence of the paper) | A (2 readings) + P |
| 8 | `rank_fisher.py`:22 "[Sect. 3] ... y in the first Selmer group of the other side" (for all m) | as written | as row 7 | - | **differs**: right for m even only (the note, line 29, already has the corrected wording; the docstring does not). That script uses the formula for m = 2 only, where it is right | as row 7 |
| 9 | note:32; `rank_fisher.py` (6); `rank_fisher_theta4_k4.py`:6; `rank_fisher_theta4_gen.py`:29 ("Thm 3.1(i) (independence of the lift, needing y in S'_4)") | Theta_m(alpha_1, beta_1) = <alpha_m, beta_1> for any lift (Section 4); <psi x, z> = <x, psihat z> | Sect. 4 (display; any lift); Theorem 3.1(i); independence of the lift is the well-definedness step in the proof of Theorem 2.1, which uses Theorem 3.1(i) | beta_1 must be in S_m (m odd) or S'_m (m even): the scripts establish y1 in S'_4 first | **agrees** | A (2 readings) + P |
| 10 | note:33-35; `rank_fisher.py`:25-28, (4) and "Cross-check"; `t11_lib.py`:401 | S(C, f) = {xi : xi = f(P_v) mod Im(delta_v) for all v}; empty or a coset of a first Selmer group; non-empty iff <x, eta> = 0 for all eta of the dual first Selmer group | Sect. 3: definition by local solubility of D_xi, equivalent to the congruence mod Im(delta_{phi,v}); empty if some y in S^(phihat)(E'/K) pairs non-trivially, otherwise a coset of S^(phi)(E/K) | as row 7. For C = D_lam (level 2, a torsor under E when it lifts a class of S'_1): coset of S'_1 ("C's own side"), obstruction against S_1 (other side): consistent with the paper after exchanging E, E' | **agrees** | A (2 readings) + P |
| 11 | note:36-39; `rank_fisher.py` (4); `rank_fisher5.py`:(6)-(7), :236; `t11_theta.py`:25, :230 | "If l_1, l_2 are the tangent planes at points of two singular quadrics Gamma_1, Gamma_2 and the pair is Galois-stable, then l_1 l_2 is a pushout"; on D_lam both cones rational, f = l_X l_Y; on C3' f = l_1 conj(l_1) | Lemma 7.1, under assumption (19), with the numbering in which T corresponds to the partition (Gamma_1, Gamma_2 ; Gamma_3, Gamma_4); l_1, l_2 both over K (split) or conjugate over L (non-split) | (a) the pair must be a block of the partition attached to T, not any Galois-stable pair; (b) (19); (c) points of the conics (exist if C is everywhere locally soluble). On the five curves: Jac has exactly one rational point of order 2 on both E and E' (a^2 - 4b = -square and b not a square, note:10-11; `rank_fisher_theta4.py`:53), so the only Galois-stable partition is T's; `rank_fisher5.py` (4) checks disc U, disc V, disc U disc V non-squares exactly and argues this. Met | **agrees in use; the note's wording differs** (it omits "the pair attached to T"; with full rational 2-torsion on the Jacobian a Galois-stable pair can give a pushout for another point of order 2) | A (2 readings) + P |
| 12 | note:101-103; `rank_fisher.py` NOT COMPUTED; `rank_fisher5.py` (4) | C3 satisfies (19), Im(rho) in <(12),(34)> | (19) is as stated; after Theorem 7.4 the paper says C_3 of Sect. 5 satisfies the Galois hypothesis | (19) is an assumption in general; the repository checks it per curve | **agrees** | A (2 readings) + P |
| 13 | note:104-105 "(non-split case, (20))" | l_1 at a point of a conic over a quadratic field | (20) belongs to the non-split case (L = K(beta)) | - | **agrees** | A + P |
| 14 | note:106-108; `rank_fisher.py` NOT COMPUTED; `rank_fisher5.py`:56 ("(20)-(23) and Thm 7.2; Thm 7.3 with (24); Thm 7.4 with (25)"); `rank_fisher_theta4.py`:26-29 | Thm 7.2: C4 a quadric intersection; Thm 7.3: a phihat-covering, so C4 a torsor under E'; Thms 7.3-7.4: pushout on C4 from the companion C4_dag; H - H_dag represents T' | Theorems 7.2, 7.3, 7.4 as listed above; (24) in the proof of 7.3; (25) after 7.4 at the end of Sect. 7 | Theorem 7.3: details in the non-split case (the repository's C3' are non-split, checked). The repository does not use the paper's explicit model or pushout for C4: it builds C4 as {QA = QB = 0, Xi W^2 = f0} and checks the divisor of its own g0 | **agrees** (statements and numbers). The word "companion" is the paper's (Sect. 9) | A (2 readings) + P; location of (25): first A reading ambiguous, then A + P agree |
| 15 | `rank_fisher5.py`:27 "(Fisher Sect. 7, the non-singularity criterion after Thm 7.2)" | det(xA + yB) = const U V with distinct roots | the criterion is inside the proof of Theorem 7.2 | - | **differs (location only)** | A + P |
| 16 | `rank_fisher5.py`:(8), :297 "f/f_dag = c h^2 ... the companion D_dag is xi c w^2 = f_dag" | as written | Sect. 7 before Theorem 7.4: f/f_dag = c h^2, c in K, then scaled so that c = 1; D and D_dag isomorphic with different hyperplane sections | - | **agrees** (keeping c instead of rescaling f_dag is the same thing) | A (2 readings) + P |
| 17 | `rank_fisher5.py`:209 and (4'); `t11_theta.py`:154 "(Fisher Sect. 5 ...)" | the cone pairs of the level-3 curve lie over Q(sqrt xi_1) and Q(sqrt(b/xi_1)) | Sect. 5 has L = K(sqrt(b/xi_1)); neither reading found a sentence about the fields of the singular quadrics or cones in Sect. 5 | - | **not confirmed** as a statement of Sect. 5 (A and P both: no such sentence). Nothing rests on it: the script asserts disc V = dd modulo squares exactly on each curve | A + P |
| 18 | note:109-110; `rank_fisher.py` end of docstring; `t11_theta.py`:92 | (19) fails one step later, at C4 (Section 9); with one rational 2-torsion point the method stops at S_5 | Sect. 9, before Sect. 10: C_4 does not satisfy (19), singular fibres in general over a degree-4 field, the limit of the method; end of Sect. 7: S_m, S'_m for m <= 5 | - | **agrees** | A (2 readings) + P |
| 19 | note:112; `rank_fisher.py` (5); `review_v4.md`:79; LEDGER:67 "Fisher's fifth descent" | Theta_4 is the fifth descent; the 8-descent is the sixth | Introduction: fifth descent; sixth descent (full 2-torsion) corresponds to 8-descent. The paper does not say in words "Theta_4 is the fifth descent"; it follows from its counting (k-th descent = level k; S_5 = kernel of Theta_4) | sixth descent needs full rational 2-torsion (Sect. 8); not used by the repository | **agrees** (by this identification) | A (2 readings) |
| 20 | REFERENCES.md:131 | "4-descent (and 8-descent with full 2-torsion) using only conics and quadratic extensions" | Introduction and Sect. 9: conics over K and over quadratic extensions of K (Sect. 9: instead quadric surfaces over K). Sect. 8 itself does not list what must be solved | - | **agrees** for the 4-descent and fifth descent; **not confirmed** for the 8-descent part of the sentence | A + P |
| 21 | LEDGER.md:145; `note2/NOTES.md`:45 | Math. Comp. 86 (2017) 2493-2518; "the pairings Theta_2, Theta_3, Theta_4 (sections 2, 3, 7) and the pairing on the isogeny Selmer group (Theorem 2.1)" | bibliographic data as on the AMS page; sections right | statement numbers are v1's; the printed version was not compared | **agrees** (bibliography); numbering in print **not confirmed** | AMS page, arXiv abs page |
| 22 | G1_FULL_SYSTEM.md:344; SECOND_DESCENT.md:77; SECOND_DESCENT_CHAIN.md:48; `magma_check.py`:3 | Magma's TwoPowerIsogenyDescentRankBound is Fisher's descent by 2-isogenies | Introduction and Sect. 10: the paper's higher descents, for curves over Q with a rational 2-torsion point, are in Magma 2.21 under that name | - | **agrees** | A (2 readings) |
| 23 | t11 NOTES:77 "0 on S_2, as Theorem 2.1 requires"; `rank_fisher.py` (6) | the obstruction to lifting a level-3 curve to level 4 is its pairing with the whole first Selmer group; it is Theta_3 on S_3 | Sect. 3 (S(C, f) empty iff some y of the first Selmer group pairs non-trivially) with Sect. 4 (Theta_m(alpha_1, beta_1) = <alpha_m, beta_1> for beta_1 in S_m); Lemma 4.2 for the twist that removes it | the identification with Theta_3 holds only for classes in S_3; outside S_3 the value depends on the lift (the repository says so and twists, as in Lemma 4.2 / Algorithm 4.1) | **agrees** | A (2 readings) + P |

UNIFORM_RANK.md and SELMER_SQUARE.md do not cite Fisher 2017 or use Theta_m or pushouts (grep: no match).
SECOND_DESCENT_CHAIN.md and SECOND_DESCENT.md cite only the Magma function (row 22). The Lean files do not cite it.

## Items (a) to (i) of the task

- (a) Filtration and Sel(m): row 1, agrees.
- (b) Theorem 2.1: alternating for m odd on S_m x S_m and S'_m x S'_m, kernels S_{m+1}, S'_{m+1}; m even on
  S_m x S'_m with left and right kernels S_{m+1}, S'_{m+1}. Row 2, agrees. No hypothesis on p; valid for p = 2.
- (c) Lemma 2.2: rows 4-6. The form used for the final bound 1 is not the lemma with n = 3 (row 6).
- (d) Sect. 3: y is in the first Selmer group whose curve is the Jacobian of C: other side for m even, same side
  for m odd (row 7); the paper writes only the E' case.
- (e) Theta_m(alpha_1, beta_1) = <alpha_m, beta_1>: Sect. 4, any lift; row 9, agrees.
- (f) S(C, f): row 10, agrees.
- (g) Lemma 7.1: row 11. The note's "Galois-stable pair" is weaker than the paper's "the pair attached to T".
- (h) Full rational 2-torsion and 8-descent: Sect. 8 only; it assumes E(K)[2] full and an everywhere locally soluble
  4-covering C, gets three pushout forms (one per point of order 2), computes Theta_5 by Lemma 8.1 and (26), and
  gives rank <= dim S_5 + dim S'_6 - 2. The repository does not use Sect. 8. Local solubility: the paper asks for
  everywhere locally soluble C where conics must have points (Sect. 7, 8) and, in Example 10.1, says the primes
  outside a finite bad set contribute nothing (good reduction and the equations independent mod p). Models: the
  program changes coordinates at each stage (minimisation and reduction, reference [CFS]); nothing in the theory
  depends on the model. (Examples and these remarks: A, 1 reading.)
- (i) Hypotheses the repository's note does not state: (1) for Lemma 7.1, the pair of cones must be the one attached
  to T, and l_1, l_2 must be K-rational or conjugate (row 11); (2) the Sect. 3 formula is unnumbered running text and
  applies only when one argument is killed by phi or phihat (the repository always pairs with a first Selmer group,
  so this is met); (3) P_v must avoid zeros and poles of f (the scripts test for non-zero values); (4) the paper
  scales f so that its pullback to the double cover is a square; this does not matter for the pairing
  (proved here in one line: replacing f by c f, c in K^*, changes the sum by sum_v (c, y)_v = 0, Hilbert
  reciprocity; depends on y being a global class) but it shifts S(C, f) by c, so a Selmer set is always relative to
  the chosen f (the scripts use one f throughout); (5) Theorem 7.3 is detailed in the non-split case only;
  (6) Sect. 8 needs full rational 2-torsion.

## Differences that could affect a result (ranked; none was found to change a result)

1. **Lemma 7.1's hypothesis as worded in the note (row 11).** "Galois-stable pair" is not enough when the Jacobian
   has full rational 2-torsion: the product of tangent planes is then a pushout for the point of order 2 attached to
   that pair, which need not be the kernel of the isogeny. On the five curves, and on any curve with
   a^2 - 4b = -square and b not a square, E and E' each have exactly one rational point of order 2, so it cannot
   happen; the level-3 code asserts the non-split conditions exactly. Risk only if the code is reused on a curve
   with b or a^2 - 4b a square. For the nine curves of `experiments/census_extended/fisher_pairings_rank_one_rows/` the NOTES state
   a^2 - 4b = -square; whether "b is not a square" is asserted for them at level 2 was not checked by me (at level 3
   `rank_fisher5.analyse` asserts the three discriminants are non-squares).
2. **The version.** Only arXiv v1 was read; the printed version was revised after v1. If the printed paper renumbers
   or corrects a statement, the repository's numbers (and this check) are v1's.
3. **The Sect. 3 formula has no statement number and its proof was not traced.** Every Theta value in the
   repository rests on it. It is stated in the paper as read (2 sources); which earlier result the paper derives it
   from was not established here (not confirmed).
4. **Row 6**: the final bound "1 + 2 - 2" is cited to Lemma 2.2 (n = 3), which involves S'_6. The inequality is
   still right (rank identity of Sect. 2 with the filtrations). Wording only.
5. **Row 8**: `rank_fisher.py`'s docstring says "other side" for all m. Wording only (the note is corrected).
6. **Rows 3, 15, 17**: attributions (to Theorem 2.1; "after Thm 7.2"; "Sect. 5" for the cone fields). The facts
   are either in the paper elsewhere or checked exactly by the scripts. Row 17's sentence should not be cited to
   Sect. 5 unless someone finds it there.
7. **Row 20**: REFERENCES.md's "using only conics and quadratic extensions" is confirmed for the method up to the
   fifth descent, not for the 8-descent clause.

## Not done

- The paper's text was never seen verbatim (WebFetch answers through a small model); the Math. Comp. version was
  not read; no proof of the paper was checked; no numerical check of any formula was made.
- Examples 10.2 and 10.3, Sect. 6 and Sect. 9's Theorem 9.1 were read once only (ar5iv) and are not used by the
  repository's computations.
- The review files in `reviews/` repeat the same citations; they were not gone through line by line.
- Whether b is a non-square for each of the nine t11 curves was not checked.
