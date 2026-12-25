> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report `rankstones.md` of the research of 22–23 December 2026 on the surface W, copied from the research reports folder (sha256 e76d91ab9aea9abb…) with only the machine paths of the workspace written `<workspace>/`. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W, continued") differ, `LEDGER.md` is right. The separate AI review rev_parity ([reviews/review_rev_parity.md](../../../reviews/review_rev_parity.md)): R6 holds; R4, R5 hold with one cited input; the consequence holds (M1); no FATAL. Its replacement texts follow word for word, each marked with its finding; each replaces the passage of this report that the review names there, and the report below them is otherwise as delivered.
>
> [rev_parity M1, applied by INT094:]
> **Consequence (given the link).** By Monsky's 2-parity theorem over Q, w(E/Q) = (-1)^{s_2(E)} with
> s_2 = dim Sel_2(E/Q) - dim E(Q)[2]; so for every tau an odd number of M4a^{+-}, M6^{+-} have odd 2^infinity-Selmer
> corank. Call a fibre parity-blocked on this quadruple if every member E satisfies w(E) = (-1)^{mu_E}, where mu_E
> is its exact Q-multiplicity in the class cover (then the 2^infinity-Selmer corank cannot equal mu_E - 1). Since
> mu(M4a^+) + mu(M4a^-) + mu(M6^+) + mu(M6^-) = mu_{Q(i)}(M4a) + mu_{Q(i)}(M6), a blocked fibre would have
> product (-1)^{mu_{Q(i)}(M4a) + mu_{Q(i)}(M6)}; R6 forbids this whenever that sum is even. Proved here: mu_{Q(i)}(M4a)
> >= 4 and mu_{Q(i)}(M6) >= 4 from four exact genus-1 pieces each (Q-lower bounds (2, 2) and (>= 2, >= 2)); computed
> (BACKWARDS, 3 fibres for the Q(i)-spectrum, 143 for the Q-split): the exact values 4 and 6 and the split (4, 2).
> The same holds for the second degenerate class kappa0' (its pieces are Q(i)(r, s)-isomorphic to those of kappa0).
> This is a statement about parity only; it gives no upper bound on any rank.
>
> [rev_parity M2, applied with one correction (">= 72" is ">= 66": the review's own F-TOOL and a second run), applied by INT094:]
> "PARI 2.17.4 ellrootno(E, 2) is unreliable for v2(c6) >= 66 (see rev_parity F-TOOL); all PARI checks
>   quoted here are at v2(rs) <= 37 for M4a, M6 (unaffected: v2(c6) = 9, 12) and r <= 120 for M4c, M4e, M4b."
>
> [rev_parity M3, applied by INT094:]
> "Each class has exactly four genus-1 pieces,
>   each Q(i)(r, s)-isomorphic to the closed form (exact; rev_parity `rp_census.py`, `rp_link2.py`); for M4a (also M4c,
>   M4e) they form two conjugate pairs, so each Q-form occurs at least twice over Q; for M6 the genus-1 pieces give
>   at least two copies of each Q-form. The remaining two copies of M6 (in higher-genus pieces), the absence of further
>   copies, and the split (4, 2) are computed (BACKWARDS), not proved."
>
> [rev_parity S1, applied by INT094:]
> (p = 2, M4a) v2(c4) = 6, v2(c6) = 9, v2(Delta) = 16 + 2k with k = v2(rs) >= 1, and c6' = -eps 3^6 (ab)^5 R16
> = -eps (mod 4), since ab = 1 (mod 8) and R16 = 1 (mod 16). If k >= 2, v2(j) = 2 - 2k < 0 and the reduction is
> additive potentially multiplicative, so w2(M4a^eps) = (-1, -c6)_2 = eps (Kellock-Dokchitser, Thm 2.3(vi)). If
> k = 1, the twist of M4a^eps by 2 eps has (c4, c6) = (2^8 c4'', 2^12 c6'') with c4'' = 3^4 (ab)^2 P16 odd and
> c6'' = -3^6 (ab)^5 R16 = 3 (mod 4); by Kraus's criterion at 2 (Kraus 1989) these come from a 2-integral model of
> discriminant valuation 2k - 2 = 0, so the twist has good reduction and w2(M4a^eps) = chi_{2eps}(-1) = (2 eps, -1)_2
> = eps (twist of good reduction by a ramified quadratic character). Hence w2(M4a^+) w2(M4a^-) = -1 for every k;
> this agrees with the Halberstadt-Rizzo row (C_Delta >= 4, 3, 2), which is not needed.
>
> [rev_parity S2, applied by INT094:]
> "with
>   G_-' := phi(G_-), phi(x, y) = (-x, iy): M4a^{-ab} -> M4a^{ab}, one has P = G_-' - G_+, hence P + P^conj = -2G_+ and
>   P - P^conj = 2G_-' (for the other orientation of P all three signs flip)."
>
> [rev_parity S5, applied by INT094:]
> "c4' = -81 Uc = 13 (mod 16) for M4c and -81 (ab)^2 Ue = 13 (mod 16) for M4e, and
>   4c_{6,4} = 0 (mod 16) since v2(c_{6,4}) = C6 - 4 >= 2; so the KD row gives w2 = -1 for all four curves M4c^+-, M4e^+-."
>
> [rev_parity S7, applied by INT094:]
> "R4, R5, R6 hold for kappa0' as well (pieces Q(i)(r, s)-isomorphic)."
>
> S4 ("w(Ef) w(M4c+) ..." should read "w(E_e0) w(M4c+) ...") and S6 ("3 | Ve" should read "v3(Ve) = 2"; v3(Uc) = v3(Ue) = 1; Kraus at 3 is just v3(c6) ≠ 2) are corrections without a longer text; read the passages so. The rest of S1 for M4b: w2(M4b^{(A0, B0)}) = −1, w2(M4b^{(A0, −B0)}) = +1 for every k. M2 is applied with one correction: its "v2(c6) >= 72" is "v2(c6) >= 66" by its own finding F-TOOL and a second run (`experiments/exceptional_locus/surface_w/parity/pari_caveat/`). This report's §S2/S5 sentences on "a Theorem 108-M4a" are superseded by `m4a_box/b3box.md` and its review. One character is added below: a backslash in "E[2]\(K)" (log, 06:08), so that it is not read as a Markdown link; it renders the same.

# rankstones: stepping stones toward a uniform rank upper bound on the degenerate class of W

Written with Claude (an AI model). Research agent RANKSTONES, 23 December 2026 (UTC). Tier D throughout: AI-written
arguments and PARI/sympy computations; nothing here has been read by a person. Work folder
`<workspace>/next/rankstones/`; everything else only read; nothing sent or pushed.
Status words: "proved" = a complete argument written here whose computational steps are exact (sympy/PARI) and whose
outside inputs are named; "computed" = program output; "killed" = a kill test failed the route.

## SUMMARY (final, 06:45 UTC)

**Solid stones (proved here, tier D):**
1. **S1, the parity law R6 for every tau.** For every primitive tau = r + si, w(M4a^+)w(M4a^-)w(M6^+)w(M6^-) = -1, with
   all of the sign at p = 2 (odd primes and infinity give +1). Proof: exact resultants (only 2, 3 occur), elementary
   local root numbers at p = 3 (mod 4) and p = 3, Tate's theory at 2 for M6 (always potentially multiplicative), and one
   row of the Halberstadt-Rizzo table at 2 for M4a when v2(rs) = 1 (Tate's theory alone for v2(rs) >= 2). The row was
   checked against PARI on 1,771 random curves. Consequence: by the 2-parity theorem, no fibre of the degenerate class
   is parity-blocked on the class cover, for any tau. Input from others: wildA's closed-form models (verified here to be
   the Q(i)-Jacobians of the class-cover pieces, exactly) and BACKWARDS' multiplicities.
2. **S2 for M4a (zero-slack lower bound), every tau:** rank M4a^{+-ab}(Q) >= 1 from the degenerate points, by explicit
   closed forms and Nagell-Lutz (the denominator always contains N^4 and Res(numerator, N) = 2^40 3^4).
3. **Half-trace points:** P + P^conj = 2 G_+ and P - P^conj = 2 G_- for the explicit integral points
   G_+ = (24 (r^4+s^4)(ab)^2, 108 (r^2-s^2) N^4 (ab)^2) on M4a^{ab}, G_- = (12 (r^4+6r^2s^2+s^4)(ab)^2, 216 rs N^4 (ab)^2)
   on M4a^{-ab} (exact). They are the images of the second degenerate class (X = -1 on the piece, identically in tau),
   and the degenerate point itself is P = G_-' - G_+ (exact). Computed: G_+- generates M4a^{+-}(Q)/torsion on all 177
   twists with proved rank 1 (r <= 40). They are the M4a analogue of Theorem 108's half triangle point, i.e. the
   saturation hypothesis a "Theorem 108-M4a" would use.

4. **S1b, the other two parity laws (R4), (R5), every tau** (same method; the extra input is that every odd prime
   factor of P8+- is 1 mod 4, since P8- = (Re F)^2 + (Im F)^2 with Res(Re F, Im F) = 2^10). With R6 this explains all
   three non-trivial F2-relations among the 16 factor-twist signs.

**Killed:**
- **S3 as posed** (minimal 2-Selmer on an odd twist, forced by parity): on 278 of 331 fibres (r <= 40) no odd twist of
  the R6 quadruple has minimal 2-Selmer (e.g. 3+2i); excess 2-Selmer 2, 4, 6 and Sha[2] up to (Z/2)^6 occur. Pure
  2-descent cannot be the uniform route; any route must see Sha.
- **"R6 quadruple + minimalist" as a uniform route:** 13+12i and 28+11i have the quadruple's only odd member (M6+,
  mu = 4) at proved rank 5 = mu + 1. Both are closed by other factors (E_e0 rank 1; E_n and M4c rank 1).
- S4 (i) Heegner, (ii) CM/Rubin, (iii) Mazur-Rubin/Kramer, (v) averaged DM / Chabauty on the class cover / elliptic
  Chabauty: killed as uniform routes (logic, with data; table in S4). (iv) whole-cover Selmer: no uniform gain (logic);
  the glued 2-torsion of the R6 quadruple is noted, untested.

**Survived (evidence only):** the box form of a "Theorem 108-M4a" over Q(i) (hypothesis: both M4a twists of rank 1
and M4a(Q(i)) = Z G_+ + Z G_-' + E[2]; B3 restricted to M4a). Exact algebra over Q(i)(t) (`b3box_qt.py`, all
|m|, |n| <= 4: 648 cases, all T, both preimages): N(X) = 1 holds identically only for the degenerate points
(X = 1: O, +-P; X = -1: +-G_+, +-G_-'); every other case has rational roots t only in {0, 1, -1}, i.e. no rational
tau at all. Per fibre (`b3box.py`, 14 fibres, |m|, |n| <= 5): the same 7 points, and only X = 1 passes the eight
square conditions; on two fibres with Q(i)-rank 3 (6+i, 8+i: ranks 1 and 2, below the Q(i)-multiplicity 4 of the M4a
class) the three-generator box (|coefficients| <= 2, `b3box3.py`) gives the same result. This is the same pattern as B1's exact box. Scope: the Q(i)-version needs both M4a twists odd
(24% of fibres r <= 60); fibres with one odd twist (50%) need the Q-version with two pieces of the M4a class (not done).

**The single remaining statement for the degenerate classes (S5).** With B1 (Theorem 108-f) and a uniform closure
theorem for the non-CM factors (B3, e.g. a "Theorem 108-M4a/M6") granted, what is left is the uniform rank statement
 (U) for every primitive tau outside the searched box, one of E_n, E_e0, or the odd member(s) of {M4a^+-, M6^+-} has
     rank exactly its forced value (1, 1, mu - 1), with the matching saturation hypothesis.
Two structural facts are now proved or computed: R6 makes (U)'s third clause parity-possible for every tau (proved),
and the CM clauses are parity-impossible on about 20% of tau (computed: both CM root numbers +1 on 64/331 at r <= 40,
20.9% at r <= 60), so **no uniform proof can use only Theorem 108-sym and B1: a non-CM closure theorem (B3 for M4a/M6,
or B6) is necessary.** (U) itself is a rank upper bound for every member of a one-parameter family with unbounded
conductor; no present method proves such a statement, and the experiments give no hint of a structural reason for it
beyond heuristics (excess rank on 0 of 212 proved odd twists at 60 <= r <= 160, versus 25 of 378 at r <= 40).

No novelty is claimed (one web search for this report; wildA/wildB's searches; nothing found that states R6, the
half-trace points or the zero-slack law; the techniques are standard).

## S1. The parity law (R6) for every tau: statement and proof

**Theorem R6 (tier D; written here).** Let r, s be coprime integers with r - s odd and r s (r^2 - s^2) != 0. Put
a = r^2 + 2rs - s^2, b = r^2 - 2rs - s^2, N = r^2 + s^2 and let M4a^{+-}, M6^{+-} be the curves over Q
  M4a^{eps}: y^2 = x^3 + A4 (eps ab)^2 x + A6 (eps ab)^3,  M6^{eps}: y^2 = x^3 + B4 (2 eps ab)^2 x + B6 (2 eps ab)^3,
with A4 = -108 P16, A6 = 432 (ab)^2 R16, B4 = -108 Q16, B6 = 432 N^2 ab T16, where P16, R16, Q16, T16 are the binary
forms of degree 16 listed in `s1_check.py` (wildA's `models46.pkl`). Then
  w(M4a^+) w(M4a^-) w(M6^+) w(M6^-) = -1.
More precisely, the product of the four local root numbers is +1 at infinity and at every odd prime, and -1 at 2, where
w2(M4a^+) w2(M4a^-) = -1 and w2(M6^+) w2(M6^-) = +1.

**Link to the class cover (computed, exact).** Over Q(i)(r, s), M4a^{ab} is isomorphic to the Jacobian of the
normalised piece y^2 = prod_{k in 1,2,3,4} L_k(X)/L_k(1) and M6^{2ab} to that of y^2 = prod_{k in 1,2,3,3b} L_k(X)/L_k(1)
(equal j; the twist ratio A'B/(AB') is (r+is)^{-4}, resp. -2i/N^2 = ((1-i)/N)^2, a square; `s1_sym.py`). So
M4a^{+-}, M6^{+-} are the two Q-forms of these Q(i)-curves; that they are the factors of the class cover with
Q-multiplicities (2, 2) and (4, 2) is BACKWARDS' and wildA's computation (not re-done here).

**Invariants (exact, `s1_sym.py`).** For M4a^{eps}: c4 = 2^6 3^4 (ab)^2 P16, c6 = -eps 2^9 3^6 (ab)^5 R16,
Delta = -2^16 3^12 r^2 s^2 (r-s)^2 (r+s)^2 N^4 (ab)^6 P8-^2 P8+^2. For M6^{eps}: c4 = 2^8 3^4 (ab)^2 Q16,
c6 = -eps 2^12 3^6 N^2 (ab)^4 T16, Delta = -2^26 3^12 r^4 s^4 (r-s)^4 (r+s)^4 (ab)^6 P8-^2 P8+^2.

**Facts used (exact computations, `s1_check.py`).** (F1) The homogeneous resultants of every pair among
r, s, r-s, r+s, N, a, b, P8-, P8+, P16, Q16 have no prime factor > 3; hence for coprime (r, s) and a prime p >= 5,
p divides at most one of these forms. (F2) If r - s is odd, then N, a, b, P8+-, P16, R16, Q16, T16 are odd and
Q16 = T16 = 1 (mod 8). (F3) If gcd(r, s) = 1 then 3 divides r s (r^2 - s^2), and a, b, N, P16, Q16, R16, T16 are
prime to 3.

**Local root numbers used (standard).** For E/Q_p: split multiplicative w = -1, non-split +1, good +1. If v(j) < 0,
E is the quadratic twist of the Tate curve by gamma = -c4/c6 (Silverman, Advanced Topics V.5.3); then w = -1 if gamma
is a square, +1 if Q_p(sqrt gamma) is unramified quadratic, and w = (-1, gamma)_p if ramified (Rohrlich). If E has good
reduction and chi is a ramified quadratic character at odd p, w(E^chi) = chi(-1) = (-1/p). The twist E^{-d} is the
twist of E^{d} by chi_{-4}.

**Proof.** (infinity) w_inf = -1 for each curve; product +1.
(p = 1 mod 4) -1 is a square in Q_p, so M^{eps} and M^{-eps} are isomorphic over Q_p; each pair contributes w_p^2 = +1.
(p = 3 mod 4, p >= 7) By (F1) and the discriminants: if p divides r s (r-s)(r+s) P8- P8+, then p does not divide
(ab) P16 Q16, so all four curves have p-unit c4 and p | Delta: multiplicative. For a multiplicative E and unit d, E^{d}
is split iff gamma(E) d is a square mod p; since -1 is not a square, exactly one of E^{d}, E^{-d} is split, so each
pair contributes -1 and the two pairs contribute +1. p never divides N (p = 3 mod 4, gcd(r, s) = 1). If p divides ab,
p divides no other form, so each curve is the twist by eps ab (resp. 2 eps ab) of a curve with good reduction at p;
each twist contributes (-1/p) or +1 according to the parity of v_p(ab), and each pair contributes +1. At all other
p the four curves have good reduction.
(p = 3) By (F3), v3(c4) = 4, v3(c6) = 6 and v3(Delta) = 12 + (2 or 4) v3(r s (r^2 - s^2)) > 12 for all four curves, so
v3(j) < 0 and gamma = -c4/c6 has even valuation: Q_3(sqrt gamma) is unramified and every curve is multiplicative at 3.
As for p = 3 mod 4 above, each pair contributes -1; the product is +1.
(p = 2, M6) v2(c4) = 8, v2(c6) = 12, v2(Delta) = 26 + 4 v2(rs) (F2), so v2(j) = -2 - 4 v2(rs) < 0. gamma(M6^{eps}) =
-c4/c6 = eps Q16 / (2^4 3^2 N^2 (ab)^2 T16), which is eps Q16 T16 = eps (mod squares), by (F2). gamma = 1: split,
w = -1; gamma = -1: ramified, w = (-1, -1)_2 = -1. Product +1.
(p = 2, M4a) v2(c4) = 6, v2(c6) = 9, v2(Delta) = 16 + 2k with k = v2(rs) >= 1 (exactly one of r, s is even; the other
forms are odd by (F2)). The reduced triple of Kellock-Dokchitser's Appendix A (from Rizzo 2003, Table III, extending
Halberstadt 1998 to non-minimal models) is (C_Delta, C6, C4) = (4 + 2k, 3, 2), in the row "C_Delta >= 4, C6 = 3,
C4 = 2", where w2 = +1 iff c6' = c6/2^{v2(c6)} = 3 (mod 4). Since c6'(M4a^{-}) = -c6'(M4a^{+}), exactly one of the two
twists has c6' = 3 (mod 4): the product is -1. (For k >= 2 the same follows without the table: v2(j) = 2 - 2k < 0 and
gamma(M4a^{eps}) = eps 2 ab P16 R16 has odd valuation, so both twists are ramified Tate twists with
(-1, gamma)(-1, -gamma) = (-1, -1) = -1; for k = 1, v2(j) = 0, the reduction is potentially good and the table is used.)
Multiplying: the global product is (+1)(+1)(-1) = -1. QED.

**Checks.** The table row was compared with PARI's `ellrootno(E, 2)` on 1,771 random integral curves in that row
(0 mismatches); the family's 2-adic signs on 1,500 random tau with r, s < 2^37 (421 with v2(rs) = 1): 0 violations; the
global identity is wildA's 4,582 fibres r <= 150 and 1,500 random r <= 3000, plus `s1_global.py` here (random large r).

**What the proof rests on.** The exact symbolic identities above (sympy), Tate/Rohrlich local root numbers, and one row
of the Halberstadt-Rizzo table at 2 (as transcribed by Kellock-Dokchitser; checked against PARI, which implements
Halberstadt's table). Not re-proved here: that these four curves are the factors of the class cover with the stated
Q-multiplicities (BACKWARDS, wildA; trace matching at about 70 primes).

**Consequence (unconditional given the link).** By Monsky's 2-parity theorem over Q (and Dokchitser-Dokchitser's
p-parity theorem), for every tau one of M4a^{+-}, M6^{+-} has odd 2^infinity-Selmer rank. With the even
multiplicities (2, 2, 4, 2): no fibre of the degenerate class is parity-blocked on this cover. This is a statement
about parity only; it gives no upper bound on any rank.

### S1b. The other two parity laws (R4), (R5) for every tau (tier D; written here)

**Q-forms (exact, `r45_sym.py`, `r45_qforms.py`).** The normalised pieces M4c = 1.1b.3.4b, M4e = 1.2b.3.4b,
M4b = 1.1b.3.3b have Q(i)-Jacobians y^2 = x^3 + A'x + B' with A' = u^4 A0, B' = u^6 B0, u = Na, N, Na respectively and
A0, B0 in Z[r, s]; so each is the base change of the Q-curve (A0, B0), whose two Q-forms are (A0, +-B0). Invariants:
- M4c: c4 = -2^10 3^4 Uc, c6 = -2^17 3^6 rs(r^2-s^2) N^2 Wc, Delta = -2^24 3^12 (ab)^4 P8-^2 P8+^2;
- M4e: c4 = -2^10 3^4 (ab)^2 Ue, c6 = 2^19 3^6 (rs(r^2-s^2))^2 (ab)^3 Ve, Delta = -2^24 3^12 N^4 (ab)^8 P8-^2 P8+^2;
- M4b: c4 = 2^10 3^4 Yb, c6 = 2^15 3^6 N^4 Z8- Z8+, Delta = 2^28 3^12 (rs(r^2-s^2))^2 (ab)^2 P8-^2 P8+^2
(Uc, Wc, Ue, Ve, Yb of degree 16 and Z8+- of degree 8, listed in `r45_proofcheck.py`).

**Statements.** For coprime r, s with r - s odd:
(R4) w(M4c/Q(i)) w(M4e/Q(i)) = sign(ab) = w(E_e0), i.e. w(Ef) w(M4c+) w(M4c-) w(M4e+) w(M4e-) = +1;
(R5) w(M4a/Q(i)) w(M4c/Q(i)) w(M4b/Q(i)) = +1.

**Extra facts (exact, `r45_proofcheck.py`, `r45_more.py`).** (F4) Res(core, form) has no prime > 3 for every core in
{Uc, Ue, Ve, Yb} and form in {r, s, r+-s, N, a, b, P8+-}. (F5) P8- = (Re F)^2 + (Im F)^2 with
F = r^4 - (2+2i) r^3 s - (2+4i) r^2 s^2 + (2+2i) r s^3 + s^4 and Res(Re F, Im F) = 2^10, so every odd prime factor of
P8-(r, s) (and of P8+ = P8-(r, -s)) is 1 (mod 4). (F6) For r - s odd all cores, Wc and Z8+- are odd; Yb and Z8+- are
prime to 3, while Uc, Wc, Ue, Ve are always divisible by 3.

**Proof.** For each curve E/Q with Q-forms E^{+-}: w(E/Q(i)) = w(E^+)w(E^-) = prod_v w_v(E^+) w_v(E^-). At infinity +1.
At odd p, E^- is the twist of E^+ by the unramified character chi_{-4}, so w_p(E^+) w_p(E^-) = chi_{-4}(p)^{a_p}, where a_p
is the conductor exponent of E^+ (Tate's unramified-twist formula); only p = 3 (mod 4) with a_p = 1 (multiplicative)
gives -1. By (F4), at p >= 5: M4c is multiplicative exactly at p | ab P8+-; M4b exactly at p | rs(r^2-s^2) ab P8+-;
M4e is multiplicative at p | N P8+-, and at p | ab it has v_p(c4) = 2v, v_p(c6) = 3v, v_p(Delta) = 8v with v = v_p(ab), so
it is multiplicative if v is even and additive (a ramified Tate twist) if v is odd; M4a (from S1) is multiplicative at
p | rs(r^2-s^2) N P8+- and has a_p in {0, 2} at p | ab. By (F5) and gcd(r, s) = 1, no p = 3 (mod 4) divides N P8+-.
At p = 3: M4c and M4e have good reduction (v3(Delta) = 12 exactly; scaling by 3 gives c6/3^6 of 3-adic valuation
v3(rs(r^2-s^2)) + v3(Wc) >= 3, resp. 2 v3(rs(r^2-s^2)) + v3(Ve) >= 3, never 2, so by Kraus's criterion the scaled model is
integral with unit discriminant; v3(Wc) = 2 exactly and 3 | Ve, checked on all residues mod 81, `r45_3adic.py`), so
a_3 = 0; M4a and M4b are multiplicative at 3 (as in S1, using F6 for Yb, Z8+-). At p = 2: M4c and M4e have reduced triples (0, 5 + k, 2) and (0, 7 + 2k, 2)
(k = v2(rs) >= 1); in the table rows with C_Delta = 0, C4 = 2, C6 >= 6 the sign depends only on c4' and on
c4' + 4 c_{6,4} (mod 16), with 4 c_{6,4} = 0 (mod 16) there, so E^+ and E^- have the same sign and the pair gives +1
(checked against PARI on 1,500 random curves in these rows: w2(E) = w2(E^-1) always). M4b has reduced triple
(4 + 2k, 3, 2), the row used for M4a in S1, so its pair gives -1; M4a's pair gives -1 (S1).
(R4): at p = 3 (mod 4), p >= 7: p | P8+- impossible; p | ab gives (-1)^{1 + a_p(M4e)} = (-1)^{v_p(ab)}; p = 3 gives +1;
2 gives (+1)(+1). So w(M4c/K) w(M4e/K) = prod_{p = 3 (4)} (-1)^{v_p(ab)} = chi_{-4}(|ab|) = sign(ab), since ab = 1 (mod 8)
(BACKWARDS); and w(E_e0) = sign(ab) (BACKWARDS, proved).
(R5): at p = 3 (mod 4), p >= 7: p | rs(r^2-s^2) gives a_p = 1 + 0 + 1 (M4a, M4c, M4b); p | ab gives (0 or 2) + 1 + 1: even
both times. p = 3: 1 + (even) + 1. p = 2: (-1)(+1)(-1). Product +1. QED.

**Checks.** The closed forms reproduce (R4), (R5) and the constant 2-adic pair signs (M4a -1, M4c +1, M4e +1, M4b -1,
M6 +1) on 150 random fibres r <= 120 (`r45_check.py`); wildB's census had them on 737 + fibres.
**Consequence.** (R4), (R5), (R6) are the three non-trivial F2-relations wildB found among the 16 signs; all three are
now proved, so the parity structure of the high-multiplicity factors is completely explained by local data. (R4) says
the B1 route (E_e0 odd) is parity-available exactly when M4c and M4e have opposite Q(i)-root numbers.

## S2. The zero-slack lower bound for M4a (both twists), every tau

**Proposition S2-M4a (tier D; written here).** For coprime r > s > 0 with r - s odd, rank M4a^{ab}(Q) >= 1 and
rank M4a^{-ab}(Q) >= 1 (= mu - 1 on each twist), and the points come from the degenerate points of the class cover.

**Proof.** The piece C: y^2 = g(X) = prod_{k=1..4} L_k(X)/L_k(1) over K = Q(i) has the two points (1, +1), (1, -1)
(the images of the degenerate points, which lie over X = 1). Put X = 1 + 1/T: Y^2 = h(T) = T^4 g(1 + 1/T) is monic, the
two points become the points at infinity, and Y = T^2 + c1 T/2 + Z turns C into W^2 = -8Z^3 + ... with oo- at O and
oo+ at Z0 = c2/2 - c1^2/8. Moving this cubic to the closed form M4a^{ab} (scaling mu = 6 (r+is)^2 ab, checked:
A = mu^4 p, B = mu^6 q exactly) gives the K-point P = [oo+ - oo-] with
  x(P) = -3 (r^12 - 12i r^11 s - 66 r^10 s^2 - 36i r^9 s^3 + 495 r^8 s^4 - 24i r^7 s^5 - 924 r^6 s^6 + ... ),
  y(P) = 27 (r - is)^2 (r + is)^4 S6 T6 (S6, T6 sextic forms over Z[i]), on the curve exactly.
Im x(P) = 36 r s (r - s)(r + s) N^4 != 0, so P^conj != +-P and the chord formula applies. The trace P + P^conj lies in
M4a^{ab}(Q), and P - P^conj in the (-1)-eigenspace, i.e. (x, y) -> (-x, iy) maps it to M4a^{-ab}(Q). Exactly (sympy):
  x(P + P^conj) = n_+(r, s) / (4 (r - s)^2 (r + s)^2 N^4),   x(image of P - P^conj) = n_-(r, s) / (16 r^2 s^2 N^4),
with binary forms n_+-, of degree 24 and Res(n_+-, N) = 2^40 3^4. N = r^2 + s^2 >= 5 is odd and prime to 3, so it has
a prime factor p = 1 (mod 4), p >= 5; p does not divide n_+-(r, s), so v_p(x) = -4 v_p(N) < 0. Both models are
y^2 = x^3 + A x +- B with A, B in Z, so by Nagell-Lutz neither point is torsion. QED.

**Scope.** This is the lower bound only (the zero-slack law for M4a, both twists, uniformly). It gives no upper bound.
M6 (mu = 4 and 2) needs the points of the six pieces of M6 over Q(i) (not done here; BACKWARDS' 1,859 computed
factor-twists cover it). E_e0 is BACKWARDS' elementary proof; E_n is the repository's half triangle point.
## S3. Selmer parity to Selmer rank: killed as a uniform route

Statement tested: "on every fibre, some twist of the R6 quadruple with w = -1 has 2-Selmer rank (mod torsion) exactly
mu - 1". Data: wildA's `sel_r40.jsonl` (331 fibres, all primitive tau with r <= 40; PARI `ell2cover`, `ellrank`).
- Fibres with such a twist: 53 of 331. Excess 2-Selmer s2 - (mu - 1) over all odd twists: 0 on 65, 2 on 364, 4 on 198,
  6 on 30. Where the rank is proved, s2 - rank = dim Sha[2] is 0, 2, 4 or 6 on every curve of the quadruple.
- Example: 3+2i: M4a+ and M4a- have s2 = 3 with rank 1 (Sha[2] = (Z/2)^2); M6+ has s2 = 5 with rank 3.
- So no family condition (Monsky-type matrices in the prime factors of r, s, r+-s, N, a, b, P8+-) can force minimal
  2-Selmer on every fibre: the Selmer excess is generic. Cassels-Tate (PARI's ellrank) certifies an odd twist at rank
  mu - 1 on 229 of 331 fibres (r <= 40) and 144 of 205 random fibres with 60 <= r <= 160; effort 2 resolved none of the
  36 undecided fibres re-run (`k1_redo.py`).
- Structural remark (not a route): all four curves have discriminant -(square), so each E[2] is the induced module
  Ind_{Q(i)}^{Q} F2 and their 2-Selmer groups are subgroups of the same Q(i)*/Q(i)*^2 cut out by different local
  conditions. The systematic Sha[2] may be "visible" through this gluing (Jac(D) ~ M4a x M6 over Q(i), wildA); a
  Richelot (2,2)-descent on Jac(D) could sharpen per-fibre bounds. Not tested (no genus-2 Selmer tool here).

## S4. Extreme routes to the upper bound: experiment table

| # | Route | Kill test | Result |
|---|---|---|---|
| 0 | R6 quadruple alone, minimalist (the odd member is at rank mu - 1 on every fibre) | wildA r <= 40; `k1_quad.py` 205 random fibres 60 <= r <= 160 | **killed** as uniform: 13+12i, 28+11i (M6+ rank 5, mu = 4, the only odd member); 0 such fibres among the 205; 144 certified, 61 undecided |
| i | Degenerate image = Heegner point, then Gross-Zagier + Kolyvagin give rank exactly 1 | logic; index test (`s4_index.py`) | **killed** (logic): the conductors vary with tau, so there is no single modular parametrization to make "degenerate = Heegner" a uniform identity; the Heegner point is non-torsion iff L'(E, 1) != 0, which is the uniform analytic statement itself. Computed instead: index of the degenerate trace in M4a(Q)/tors is exactly 2 on 177/177 rank-1 twists (so G_+- generate) |
| ii | CM (Coates-Wiles, Rubin, Tian-Yuan-Zhang, Smith) for E_n, E_e0 | parity data (`s5_join.py`); BACKWARDS' ranks | **killed** as uniform: both CM root numbers +1 on 64/331 fibres (r <= 40), where rank 1 is impossible by parity; CM results give rank 1 only under analytic rank 1 or restricted factorizations, or for density-one sets of all twists, not for the values of a degree-8 form; 67 CM twists with proved rank 3 at r <= 26 (BACKWARDS) |
| iii | Mazur-Rubin twisting, Kramer's formula between E^{d} and E^{-d} | logic | **killed**: these control the parity of the Selmer difference (that is S1), not its size; the twist is fixed by tau |
| iv | 2-Selmer of the whole class-cover Jacobian at once | logic | **no gain**: Sel_2 of a product is the sum of the Sel_2 of the factors (no isogenies between distinct factors); only the M4a-M6 gluing could matter (S3 remark; untested) |
| v | DM or Chabauty "on average": combined lattice over the four twists; Chabauty on the genus-769 cover; elliptic Chabauty on one piece over Q(i) | logic, S2 | **killed**: DM's relation exists only inside one isotypic component (rank E < mu_E); averaging produces none. Chabauty on F~ needs rank J(Q) < 769, again a uniform rank bound, and bounds the count by more than 8. Elliptic Chabauty over Q(i) needs rank_{Q(i)} < 2, but rank_{Q(i)} M4a >= 2 for every tau (S2) |
| vi-a | Box form of a "Theorem 108-M4a" over Q(i) (B3 for M4a, generators G_+-) | exact over Q(i)(t), `b3box_qt.py`; per fibre `b3box.py` (14 fibres, |m|, |n| <= 5) | **survived**: identically only the degenerate points satisfy N(X) = 1 (X = 1: O, +-P; X = -1: +-G_+, +-G_-'); other cases have rational roots only t in {0, +-1}; per fibre only X = 1 passes the eight square conditions |
| vi-a' | Same box on Q(i)-rank-3 fibres (twist ranks 1 and 2; generators G_+, G_-' and an independent ellrank point, not saturated) | `b3box3.py`, 6+i and 8+i, coefficients <= 2 | **survived**: only the 7 degenerate N(X) = 1 points; only X = 1 passes the square conditions |
| vi-b | Excess rank decays with height (heuristic support for (U)) | `k1_quad.py` vs wildA | odd twists with proved rank at mu + 1: 25/378 (r <= 40), 0/212 (60 <= r <= 160). Consistent with minimalist heuristics; proves nothing |
| vi-c | Rank-raising subfamilies (a curve in tau-space where every odd twist gains rank, which would make (U) false infinitely often) | not run | untested (no cheap test; a search over conics in (r, s) would be the next step) |

## S5. The whole picture

```
G: no 3x3 magic square of nine distinct squares
|
+-- reduction to the surfaces W_c (repository, tier A/D)                                    PROVED (repo)
|   G <=> for every admissible c, W_c has no non-degenerate Q-point; small tau, sigma excluded by search
|   (L2', Census A: max(r, p) <= 1600; ratio height 10^7)                                    COMPUTED (repo)
|
+-- c > 1: twisted surfaces W_k (corner law; all squares not on W = W_1 live here)
|      per fibre: slack (forced rank 0), T0/T1/T2 closures work on 62,513/62,513 fibres      COMPUTED (repo)
|      uniform: B4 = rank 0 / empty fake Selmer for every (k, tau)                           OPEN (uniform rank)
|
+-- c = 1: W, per fibre F_tau, per class
    +-- non-degenerate classes (slack): Thm 1(d), Thm T, E1234, DM per fibre                 COMPUTED (repo)
    |      uniform: B4' (rank 0 in a 1-parameter family)                                    OPEN (uniform rank)
    +-- degenerate classes kappa0, kappa0' (zero slack)                                      THE CRUX
          routes (need ONE per tau):
          (a) E_n rank 1 + saturation  => Theorem 108-sym                                   PROVED (repo, tier D)
          (b) E_e0 rank 1 + saturation => B1 Theorem 108-f                                  IN PROGRESS (b1_108f)
          (c) odd member of {M4a+-, M6+-} at rank mu - 1 => DM per fibre;                   per fibre: COMPUTED
              uniform closure = B3 ("Theorem 108-M4a/M6")                                   OPEN; box form survives (S4 vi-a)
              generators for B3's hypothesis: G_+- (half-trace points)                      PROVED (here)
          (d) multiplicity-1 twist at rank 0 => B6 lemmas (36 twists; E_34 done)            PARTIAL (repo)
          stones:
          S1 parity: (c) is parity-possible for every tau (R6)                              PROVED (here)
             (a), (b) parity-impossible on ~20% of tau => (c) or (d) is NECESSARY there     COMPUTED (here)
          S2 zero slack: rank >= mu - 1 (E_n, E_e0: repo/BACKWARDS; M4a both twists: here;  PROVED for M4a, E_e0
             M6: computed only)                                                             COMPUTED (M6)
          S3 minimal 2-Selmer forced                                                        KILLED
          S4 Heegner / CM / Mazur-Rubin / averaged DM / Chabauty                            KILLED (as uniform routes)
          (U) for every tau outside the searched box, one of (a), (b), (c), (d) has its
              rank hypothesis                                                               OPEN, out of reach
```

Parity cascade (computed, 737 fibres r <= 60, BACKWARDS' root numbers): an odd E_n on 361 (49%); else an odd E_e0 on
222 (30%); else both M4a twists odd on 40 (5.4%; the Q(i)-version of "Theorem 108-M4a" whose box form survives here);
else one M4a twist odd on 86 (11.7%; needs a Q-version with two pieces of the M4a class); else only M6 odd on 28
(3.8%; R6 guarantees this case has an odd M6 twist, so B3 must cover M6 too). Parity is necessary, not sufficient:
each route also needs its rank to equal the forced value.

What remains for the degenerate classes, exactly: (U), plus the closure theorems B1 and B3 (for M4a and M6; or B6
for enough of the 36 twists to cover the fibres where (a), (b) are parity-impossible and (c) fails, like 13+4i).
(U) is the same kind of statement as B4 and B4' for the other walls (uniform rank bounds in families); a proof of G
along this path needs all three, and none is within reach of present methods. B1 and B3 are tractable-looking
(B1 under way; B3's box form survives; B3's archimedean part has no CM power series to lean on).

## Proposed LEDGER wording (tier D)

- **R6 parity law (tier D, AI-written proof, not reviewed).** For coprime r, s with r - s odd and rs(r^2 - s^2) != 0,
  the four explicit curves M4a^{+-ab}, M6^{+-2ab} (closed forms in `next/rankstones/s1_check.py`) satisfy
  w(M4a^+)w(M4a^-)w(M6^+)w(M6^-) = -1; the local product is -1 at 2 and +1 elsewhere. Uses exact resultants, Tate's
  and Rohrlich's local root numbers, and one row of the Halberstadt-Rizzo table at 2 (checked against PARI on 1,771
  curves). That these curves are the factors of the degenerate class cover with Q-multiplicities (2, 2, 4, 2) is
  computed (trace matching), not proved. Consequence: no fibre is parity-blocked on the class cover. No rank bound.
- **M4a zero-slack and half-trace points (tier D).** For every primitive tau, the degenerate points give
  G_+ in M4a^{ab}(Q) and G_- in M4a^{-ab}(Q) (explicit integral points), both of infinite order (Nagell-Lutz on
  2G_+-); computed: G_+- generate on all 177 rank-1 twists with r <= 40.
- **R4, R5 parity laws (tier D, AI-written proof, not reviewed).** w(M4c/Q(i)) w(M4e/Q(i)) = w(E_e0) and
  w(M4a/Q(i)) w(M4c/Q(i)) w(M4b/Q(i)) = +1 for every primitive tau; same inputs as R6 plus Kraus's criterion at 3 and the
  Kellock-Dokchitser rows with C_Delta = 0, C4 = 2, C6 >= 6 (checked against PARI on 1,500 curves).
- **Kills (tier D, computed):** forced minimal 2-Selmer (S3) fails on 278/331 fibres r <= 40; the R6 quadruple alone
  fails on 13+12i and 28+11i (both closed by other factors).

## Files (`<workspace>/next/rankstones/`; `python3 -I`; PARI via cypari2, sympy)

| File | What |
|---|---|
| `s1_sym.py` → `s1_c4c6D.pkl` | closed forms vs Jacobians of the pieces over Q(i)(r, s); c4, c6, Delta of the four curves |
| `s1_check.py` | resultants among the 11 forms; 2-adic and 3-adic congruences (F1-F3) |
| `s1_table.py` | the Rizzo row vs PARI (random curves); the family's 2-adic signs on random tau |
| `s1_global.py`, `s1_global.log` | R6 on random fibres r in [3000, 30000) |
| `s2_m4a.py`, `s2_m4a_b.py`, `s2_m4a_c.py` (+ `.pkl`) | degenerate point P on M4a over Q(i), P +- P^conj, Nagell-Lutz resultants |
| `s2_half.py`, `s2_half_m.py`, `s2_halfpts.py`, `s2_halfpts_y.py` | 2-divisibility of P +- P^conj; closed forms of G_+- |
| `s4_index.py` | index of the degenerate trace on rank-1 twists |
| `k1_quad.py` → `k1_quad.jsonl`, `k1_summ.py`, `k1_redo.py` → `k1_redo.jsonl` | the R6 quadruple's ranks at 60 <= r <= 160 |
| `s5_join.py` | parity of the CM routes against quadruple certification (r <= 40) |
| `b3box.py` → `b3box_K5.log`; `b3box_qt.py` → `b3box_qt_K2/K3/K4.log`, `boxsumm.py`; `b3box3.py` | box falsifiers for "Theorem 108-M4a" (per fibre; exact over Q(i)(t); rank-3 fibres) |
| `r45_sym.py`, `r45_qforms.py` (+ `.pkl`), `r45_check.py`, `r45_proofcheck.py`, `r45_more.py`, `r45_3adic.py` | Q-forms of M4c, M4e, M4b and the proof inputs of (R4), (R5) |
| `bw/` | copies of BACKWARDS' `bigcheck.py` and helpers (run for 28+11i → `big_28_11.log`) |

## Log
- 05:17 start; hard stop 09:00. Read backwards.md, wildA.md, wildB.md, b1_108f.md, c0sym_fix.md.
- 05:20-05:34 S1: `s1_sym.py` (closed forms = Jacobians of the pieces over Q(i)(r,s); c4, c6, Delta factored),
  `s1_check.py` (resultants, 2-adic and 3-adic congruences), `s1_table.py` (Rizzo row vs PARI: 1,771 curves, 0
  mismatches; family 2-adic signs on 1,500 random tau with r, s < 2^37: 0 violations). `s1_global.py` running
  (random r in [10^4, 2*10^5]).
- 05:30 S3: wildA's `sel_r40.jsonl` (331 fibres): odd twists with minimal 2-Selmer only on 53 fibres.

- 05:40 Kill test (wildA's data): two fibres r <= 40 are "quadruple-blocked" (the only odd twist of the R6 quadruple has
  proved rank mu + 1): 13+12i and 28+11i (M6+ rank 5, mu = 4). Both still have routes on the class cover: 13+12i via
  E_e0 rank 1 (BACKWARDS' batch), 28+11i via E_n rank 1 and M4c rank 1 on both twists (`bw/bigcheck.py`, run here).
  So R6 + "minimalist on the quadruple" is NOT a uniform route; the quadruple must be combined with other factors.
- 05:47 S2 (M4a) symbolic computation of the degenerate image running (`s2_m4a.py`, `s2_m4a_b.py`).
- 05:54 `s1_global.py`: 82 random fibres with r in [3000, 30000) (8 timed out at 20 s): R6 holds on all 82 (1 or 3 odd
  twists: 43 / 39). Launched `k1_quad.py` (the R6 quadruple's ranks on random fibres 60 <= r <= 160).
- 05:53 **S2 for M4a proved (tier D):** rank M4a^{+ab}(Q) >= 1 and rank M4a^{-ab}(Q) >= 1 for every primitive tau, from
  the degenerate points (section S2 below; `s2_m4a.py`, `s2_m4a_b.py`, `s2_m4a_c.py`).

- 05:58 **Half-trace points (proved, tier D):** x(P + P^conj) - e_i is a square for every root e_i of the cubic of
  M4a^{ab} (e0 = -12 (ab)^3 in Q(r, s); e1, e2 conjugate in Q(i)(r, s)), and likewise for the image of P - P^conj on
  M4a^{-ab} (`s2_half.py`, `s2_half_m.py`, exact). By the injectivity of the 2-descent map, P + P^conj = 2 G_+ and the
  image of P - P^conj is 2 G_- with G_+- in M4a^{+-ab}(Q), for every tau. Computed (`s4_index.py`): on all 177 twists of
  M4a with proved rank 1 (151 fibres, r <= 40) the index of P + P^conj (resp. P - P^conj) in M4a(Q)/torsion is exactly 2,
  i.e. G_+- generates. These are the M4a analogues of Theorem 108's half triangle point G (the saturation hypothesis a
  "Theorem 108-M4a" would need).
- 05:58 K1 (`k1_quad.py`, 133 random fibres 60 <= r <= 160 so far): R6 quadruple certified (an odd twist with ellrank
  upper bound mu - 1) on 93, undecided 40, blocked 0; every odd twist with proved rank is at rank mu - 1 (137/137);
  r <= 40 (wildA): 229 / 100 / 2, excess rank 2 on 25 of 378.
- 05:58 Parity of the CM routes (`s5_join.py`, r <= 40): w(E_n) = w(E_e0) = +1 on 64 of 331 fibres; there neither
  Theorem 108-sym nor B1 can ever apply (2^infinity-Selmer corank even and >= 1, hence >= 2). Of these 64, the R6
  quadruple is certified on 51; the other 13 (7+2i, 12+1i, 13+4i, ...) need M4b/M4c/M4d/M4e or higher effort.
- 06:03 `b3box.py` (14 fibres, |m|, |n| <= 5): only degenerate points satisfy N(X) = 1 (S4 vi-a).
- 06:06 Closed forms of G_+- (`s2_halfpts.py`, `s2_halfpts_y.py`): integral points, listed in the summary.
- 06:05 Report restructured (summary, S1-S5, LEDGER wording, files).
- 06:08 Exact box over Q(i)(t) (`b3box_qt.py`, s = 1, r = t), |m|, |n| <= 1, all T in E[2]\(K), both T-roots (72
  cases): N(X) = 1 identically exactly for the degenerate points (X = 1: O, +-P with P = G_- ' - G_+; X = -1: +-G_+,
  +-G_-', the second degenerate class); every other case has rational roots t only in {0, 1, -1} (excluded: rs(r^2-s^2)
  = 0). Same pattern as B1's exact box. K = 2 running. (A first version selected the wrong four forms; fixed.)
- 06:08 Parity coverage (`roots_r60.jsonl`, 737 fibres r <= 60): an odd CM curve or an odd M4a twist on 709; only M6
  odd on 28 (3.8%). So "Theorem 108-sym + B1 + Theorem 108-M4a" would be parity-available on 96% of fibres; the rest
  need M6 (or B6).
- 06:15 Exact box K = 2, 3, 4 (`b3box_qt_K2.log`, `_K3.log`, `_K4.log`; 200, 392, 648 cases; K = 4 in 100 s): N(X) = 1
  identically only for the 7 degenerate cases; all other cases have rational roots t only in {0, +-1}. K = 5 stopped
  (one row took > 3 min). Parity cascade over the uniform routes recorded in S5.
- 06:25 **R4 and R5 proved for every tau (tier D)** (`r45_sym.py`, `r45_qforms.py`, `r45_check.py`, `r45_proofcheck.py`,
  `r45_more.py`, `r45_3adic.py`); section S1b. Inputs beyond S1: Kraus's integrality criterion at 3, the
  Kellock-Dokchitser rows (C_Delta = 0, C4 = 2, C6 >= 6), checked against PARI on 1,500 curves.
- 06:31 Server restart; report intact. Re-ran only the cut rank-3 box (`b3box3.py`, short): 6+i, 8+i survive (S4 vi-a').
  Other agents (wild C: a route on every fibre; wild D: the other walls) were not duplicated. Final.
