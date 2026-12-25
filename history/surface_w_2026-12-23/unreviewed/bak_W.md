> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): **not reviewed.** The report `bak_W.md` of the research of 22–23 December 2026 (K. Bąk's marked ranks on W; its conclusion is the remark "Bąk's marked ranks (surface W)" of the row "Negative results (surface W)" (23 December 2026, before this folder)), copied from the research reports folder (sha256 6bcdbd2aa46f9daa…) with only the machine paths of the workspace written `<workspace>/`; its programs are not in the repository. No separate review has read it, so no row of `LEDGER.md` rests on it, except where a row names it as an input, and it is not evidence for any tier. Tier D at most; not read by a person.

Written with Claude (an AI model). Research agent BAK_W, 23 December 2026 (UTC). Running log; verdict at top when known.

VERDICT (01:45 UTC, final): DOES NOT HELP. Bak's curves are not fixed on any fibre of W, so his rank-2 floor closes
0 of the 737 fibres with r <= 60 (0 of 18,281 with r <= 300); the repository's Corollary F closes 78 and the X8
"either twist" form 431 (repository numbers, not recomputed). On W, Bak's (m, S, D) = (E, D1, D2) with
E = (N(tau)N(sigma))^2, D1 = 2 s1 s2 (t1^2 - t2^2) = Im(tau^4) Re(sigma^4) = s1 s2 (sigma^4 + conj(sigma)^4),
D2 = 2 t1 t2 (s1^2 - s2^2) = Im(sigma^4) Re(tau^4) (sympy, identity.py). On F_tau, D1/w^2 and D2/w^2 have simple zeros
(above t1 = +-t2, resp. t1 t2 = 0, where none of the five forms vanishes; checked on all 18,281 fibres r <= 300), so their
square classes are fixed neither by tau nor by any descent class. Theorem 1(d)'s E_core(dm) is a third curve (at the
degenerate point sigma = 1: core(d m) = core(m(s1^2-s2^2)) vs Bak's core(2m); different on 18,281 of 18,281 fibres).
Marks not generically dependent (lindep, 150 digits, 40 real samples on W and F_{2+i}: no relation with max|c| < 2e29;
control finds a planted relation). Bak's constraints are a condition on the pair (tau, sigma) only; they do not touch
the corner law, rank-2 finiteness or C0*. Prop 11.1 reproduced (PARI ellrank with Cassels-Tate: every squarefree
n < 1254 has upper bound <= 2; 1254 has rank 3; least n with rank >= 2 is 34). Heard's paper is not public.

## Log
- 01:28 started; read SURFACE_W.md, LEDGER surface-W rows, swlib.py. aixiv.online blocked for curl; paper read via WebFetch (HTML).
- Setup from Bąk §1.1–1.3 (HTML, v1): entries m+iS+jD, nine pairwise distinct integer squares; E_N: y^2=x^3-N^2x;
  P_i=(m+iS, ...) on E_D, Q_j=(m+jD, ...) on E_S; Λ_D=<P_-1,P_0,P_1>, Λ_S likewise. Thm A: not both rank<=2.
  Thm B: both rank>=2 (attributed to Heard, "Magic squares of squares and elliptic divisibility sequences: the rank-one case", working paper Nov 2026).
  Cor 1.2: rank E_{sf D}, E_{sf S} >= 2, max >= 3; "sf >= 1254" rests on Prop 11.1 (computer-assisted, "granting it").
- ~01:35 identity.py (sympy, symbolic in r,s,p,q; tau=r+is, sigma=p+iq, repository build() with u=u'=1): the square/4 has
  entries E + i*D1 + j*D2, E=(N(tau)N(sigma))^2 (Bak's m), D1 = 2 s1 s2 (t1^2-t2^2) = Im(tau^4) Re(sigma^4),
  D2 = 2 t1 t2 (s1^2-s2^2) = Im(sigma^4) Re(tau^4); corners E+-D1 = N(Z1),N(Z2), E+-D2 = N(Z3),N(Z4). All True.
  Units u,u' = i swap D1 <-> D2 up to sign.
- PRELIMINARY VERDICT: does NOT help. Neither D1 nor D2 is fixed on F_tau: D1/w^2, D2/w^2 have SIMPLE zeros on F_tau
  (over t1=+-t2 and t1 t2=0, where none of the five forms vanishes, so F_tau -> P^1 is unramified there), so their square
  classes are not fixed by tau nor by any descent class. Thm 1(d)'s E_core(dm) is a third curve (Jac of D_d over Q(i)).
- near-miss search (C1,C2 squares; genus-5 quotient): 0 non-degenerate hits r<=60, p,q<=400 (only t1=0 degenerate).
- Heard's paper: not public (Bak's ref [13], working paper dated 5 Nov 2026); not on the aiXiv problem page.
  Analog: Asiryan arXiv:2610.10643 (perfect cuboids, subgroup rank >= 2 via EDS primitive divisors).
- Bak Lean: Thm A's analytic half = named hypothesis ShortRowHeightInput (Secs 4-6, 8); Thms B, C, Sec 11 not formalised;
  Prop 11.1 (n<1254 => rank<=2) = PARI ellrank + L'(E,1)!=0 for 13 n (GZ-K). Secs 2-8 assume primitive, D,S>0; non-primitive reduce by k^2.
- ~01:43 fibre_check.py: 737 fibres r<=60, 18,281 r<=300: 0 ramified over t1 t2 (t1^2-t2^2)=0; degenerate-point classes differ on all.
- ~01:43 generic_dep.py: marks generically independent (numerical); control OK.
- ~01:44 prop111.py: Prop 11.1 reproduced; Bak's 13 exceptions have [r,R,s]=[1,1,2] (R+s=3 is his pre-CT bound), analytic rank 1.
- Prior art: BST 2000 (J. Number Theory 80, 187-208) Thm 1.1 per secondary summaries: squarefree n, integral points in a
  rank-1 subgroup of E_n(Q) are never in nontrivial AP (Bremner, Exp. Math. 8 (1999) 409, remark). Not read in the
  original. Robertson's marks are integral on E_D, D = n k^2 (24 | D for primitive squares), so BST does not apply as is;
  Heard/Bak Thm B is that extension. Robertson P3 is already Lean (MagicSquareOfSquares/Elliptic.lean, openStatement_iff_three_doubles).

## Closure table (fibres F_tau, 0 < s < r, gcd 1, r - s odd)
| Criterion | r <= 60 (737) | rests on |
|---|---|---|
| Bak Thm B ("rank <= 1 => no point") on a fibre-fixed curve | 0 (no fibre-fixed Bak curve exists) | identity.py (sympy); divisor argument (AI-written); fibre_check.py |
| Bak's 1254 condition on a fibre | 0 (same reason) | same |
| Corollary F (repository) | 78 | repository, not recomputed |
| X8 "either twist" (repository) | 431 | repository, not recomputed |

## Proposed LEDGER wording (tier D), for the row "Negative results (surface W)"
**Bąk's marked ranks (surface W) (not a route).** On W, Bąk's normal form (aiXiv:2612.02222) is m = (N(τ)N(σ))², steps
D1 = 2s1s2(t1² − t2²) = Im τ⁴·Re σ⁴ and D2 = 2t1t2(s1² − s2²) = Im σ⁴·Re τ⁴ (corners E ± D1 = N(Z1), N(Z2), E ± D2 = N(Z3), N(Z4));
Bąk's curves are y² = x³ − D1²x (marks at x = E, E ± D2) and y² = x³ − D2²x. Neither is fixed on a fibre: on every F_τ,
D1/w² and D2/w² have simple zeros (above t1 = ±t2, resp. t1t2 = 0, where none of the five forms vanishes), so their
square classes are not fixed by τ or by a descent class; Theorem 1(d)'s E_core(dm) is a third curve. Bąk's Theorem B
(rank ≥ 2, credited to Heard) and Theorem A are therefore conditions on the pair (τ, σ), not on a fibre: no fibre
closes (0 of 737 with r ≤ 60). | D (sympy identity; an AI-written divisor argument; computed) | next/bak/ (identity.py,
fibre_check.py, generic_dep.py) | the identity as checked; the argument as written | none
Tier E row: K. Bąk, aiXiv:2612.02222 v1 (5 Dec 2026), AI-produced, AI-refereed only; Thm A partly in Lean under the named
hypothesis ShortRowHeightInput; Thm B credited to Heard (working paper of 5 Nov 2026, not public); Prop 11.1 computed.
Read through WebFetch summaries of the HTML v1 (chars 0–200,000 and 820,000–920,000), not the PDF. Used by no closure.
