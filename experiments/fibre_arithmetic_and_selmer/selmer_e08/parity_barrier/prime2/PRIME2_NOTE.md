# The prime-2 factors of the four root-number formulas

Written by an AI model (Claude) on 4 Dec 2026. Not read by a person. Tier D: the proofs below are by hand and
unreviewed; every computation used one program (PARI/GP 2.15.4). Companion to parity_barrier/PARITY_NOTE.md,
whose formulas read the prime-2 factors off data.

Notation: gcd(m,n) = 1, m - n odd, a = m^2 - n^2, b = m^2 + n^2, so a, b are odd and one of m, n is even.
For a quadratic twist by d we write X^(d). chi_d is the quadratic character of Q_2(sqrt d) / Q_2.

## Summary

| curve | w_2 | status |
|---|---|---|
| E08 | +1 if v2(mn) = 1, else -1 | proved by hand, all ratios |
| ELU | -1 | proved by hand, all ratios |
| E' | +1 | proved by hand when 4 \| mn (every repo-admissible ratio); v2(mn) = 1 from data |
| E'' | -1 if v2(mn) odd, else -(2/o), o = odd part of mn | not proved; equals w_2 of the congruent-number curve y^2 = x^3 - (mn)^2 x |

So for the repo's admissible ratios (4 | mn), three of the four prime-2 factors are proved and one is not.

## Step 1: explicit models (exact, symid.gp)

In Q(m,n), with equal j-invariant and c6 ratio a square (so isomorphic over Q(m,n), and over Q at every ratio):

- E08 ≅ L : y^2 = x(x - a^2)(x - b^2)
- ELU ≅ L^(-1)
- E' ≅ D^(2ab), with D : y^2 = x(x + m^2)(x - n^2)
- E'' ≅ K^(2b·mn), with K : y^2 = x(x^2 - 4mn x + b^2)

ident.gp also compares reduced minimal models for the first three on 1,314 ratios (no failure).

## Step 2: two standard facts used

(F1) Frey curves (Serre; Diamond–Kramer). Let y^2 = x(x - alpha)(x + beta) with alpha ≡ -1 mod 4 and 16 | beta [REV25-C: alpha, beta in Z_2].
The change x = 4X, y = 8Y + 4X gives Y^2 + XY = X^3 + ((beta - alpha - 1)/4) X^2 - (alpha beta / 16) X.
If beta ≡ 16 mod 32 the reduction at 2 is good. If 32 | beta it is multiplicative, and the node's tangent cone is
T^2 + T - (beta - alpha - 1)/4 over F_2, so it is split iff (beta - alpha - 1)/4 is even.

(F2) Twists. Let F/Q_2 have good or multiplicative reduction and chi a ramified quadratic character [reviewer's correction (REV25-C, hostile review of release 0.8.5): chi = chi_d with d not in Q_2^{×2} ∪ 5Q_2^{×2} (v_2(d) odd, or the odd part of d ≡ 3 mod 4); for the unramified chi_5 the statement fails (a non-split multiplicative F becomes split), so "ramified" is load-bearing]. Then
w(F ⊗ chi) = chi(-1). (Good: the Weil–Deligne representation is unramified with positive-real determinant
factor, so w = w(chi)^2 = chi(-1). Multiplicative, split or not: it is sp(2) ⊗ psi with psi = chi or chi·eta,
eta unramified, and psi ramified gives w(psi)^2 = psi(-1) = chi(-1).) chi_d(-1) is the Hilbert symbol (d, -1)_2.

## Step 3: E08 (all ratios)

Shift x -> x + a^2 in L: y^2 = x(x + a^2)(x - g^2) with g = 2mn, since b^2 - a^2 = 4m^2n^2. This is (F1) with
alpha = -a^2 ≡ -1 mod 8 and beta = -g^2, v2(beta) = 2 + 2 v2(mn).
- v2(mn) = 1: beta ≡ 16 mod 32, good reduction, w_2 = +1.
- v2(mn) ≥ 2: 64 | beta, multiplicative; (beta - alpha - 1)/4 = (a^2 - 1 - g^2)/4 is even because 8 | a^2 - 1 and
  64 | g^2. So split, w_2 = -1.

## Step 4: ELU (all ratios)

ELU ≅ L^(-1), and chi_{-1} is ramified at 2. By Step 3 and (F2), w_2 = (-1, -1)_2 = -1 in both cases.

## Step 5: E' when 4 | mn

- n even (so 4 | n, m odd): D = x(x - alpha)(x + beta) with alpha = -m^2 ≡ -1 mod 8, beta = -n^2, 16 | beta. By (F1) D is
  good or multiplicative at 2. E' = D^(2ab), chi_{2ab} ramified, so w_2 = (2ab, -1)_2 = (-1)^{(ab-1)/2} = +1
  because ab = m^4 - n^4 ≡ 1 mod 16.
- m even (so 4 | m, n odd): D^(-1) = x(x - m^2)(x + n^2) has alpha = -n^2, beta = -m^2, 16 | beta, so it is good or
  multiplicative. E' = (D^(-1))^(-2ab), so w_2 = (-2ab, -1)_2 = (-1)^{(-ab-1)/2} = +1 because -ab = n^4 - m^4 ≡ 1 mod 16.

When v2(mn) = 1 the same models are not semistable at 2 (j is 2-integral, so E' is potentially good there).
w_2(E') = +1 held on all 2,304 such ratios with m ≤ 150 (loc2.out), but is not proved here.

## Step 6: E'' (not proved)

E'' is additive and potentially good at 2 for every ratio. Facts found:
- Over Q_2, E'' depends only on r = m/n (the model is homogeneous of even weight), and w_2 depended only on
  (v2(r) mod 2, odd part of r mod 8) on 36,864 sampled 2-adic classes with v2(r) ≤ 24 (loc2.out).
- That function is exactly w_2 of the congruent-number curve E_{mn} : y^2 = x^3 - (mn)^2 x. (Classical: for
  squarefree d, w(E_d) = +1 iff d ≡ 1, 2, 3 mod 8; for odd p | d, w_p = (-1/p); w_inf = -1. Solving for w_2 gives the
  table, by hand.)
- Heuristic reason: as v2(mn) grows, K -> x(x^2 + b^2) 2-adically, and K^(2b·mn) -> y^2 = x^3 + 4b^4 (mn)^2 x, which is
  2-isogenous to y^2 = x^3 - 16 b^4 (mn)^2 x ≅ E_{mn} over Q_2.

What a proof needs: either an explicit local-constancy radius for root numbers at 2 (to turn the class check
into a proof), or the Dokchitser–Dokchitser / Halberstadt classification for potentially good reduction at 2
applied to K^(2b·mn). Neither is done here.

## Checks (loc2.out)

PARI's local root number at 2 agreed with the proved values on all 4,582 ratios with m ≤ 150 (E08, ELU), all 2,278
with 4 | mn (E'), and with the E'' formula on all 4,582.

## Files

symid.gp/symid.out (exact model identities), ident.gp/ident.out (minimal-model comparison), loc2.gp/loc2.out
(local checks and the E'' class table), models.gp and formula.gp (copied unchanged from parity_barrier/),
SHA256SUMS. Run each with `gp -q FILE.gp < /dev/null` from this folder.
