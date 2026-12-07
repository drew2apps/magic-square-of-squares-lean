> Integrator's note (I16a, run 16): X9's file, copied from the conductor's folder with review z46's corrections applied (the (809,409) rank input, the five-class step 3, the `partner_forms` citation, the count of own descents in §§6–7). Paths `<workspace>/x9/` are this folder; scripts' `sys.path` lines now point here. Written by an AI model, not read by a person.

Written with Claude (an AI model) for this project (agent X9).

# Rank-0 routes certifiable by a plain 2-descent, for the six ratios whose chain needs more

Run 16, 29 November 2026 (UTC), agent X9. Nothing here changes the census. No novelty claim: the case split (§1) is an
elementary use of step 3 of `SECOND_DESCENT_CHAIN.md`, and the quotient of §2 is the textbook quotient of a genus-2
curve by an extra involution (Cassels–Flynn, ch. 14, from memory); whether either appears in the prior art of
`review_z35.md` was **not** searched. Tags as in `SECOND_DESCENT_CHAIN.md`. Every program named is in
`<workspace>/x9/`, written by X9, run here, read by nobody else.

## 0. Bottom line

For **every one of the three pairs** there is a route whose only rank input is "rank 0 by a plain 2-descent"
(no Cassels–Tate pairing, no `L(E,1)`, no `Θ₄`, no CVV), with step 8 closing (only degenerate `t`). Rank 0 is given by
PARI `ellrank` (`R + s = 0`) **[single program]** and by own exact code — `full2_linear.py` (F₂ linear algebra over
exact local images) or `isog.py` (2-isogeny descent with exact `ℚ_p` tests) — **[exact script, own, one each; equal to
PARI's `R + s` on 40 resp. 75 of 80 random curves, never below PARI's lower bound]** — and for (809,409) by PARI and z46 (`descent_sqrt2.py`, review z46: an own full 2-descent over `ℚ × ℚ(√2)`, `dim Sel² = 1`). How Lean-ready the routes are differs a lot:

| pair | route (ratio used) | curve of rank 0 (certified model) | 2-descent | classes to enumerate | Lean |
|---|---|---|---|---|---|
| (440,279)/(719,161) | **(719,161)**, case split, `Q = q₊·L3·L5` (case `t=0`) / `q₊·L2·L5` (`t=∞`), `d = 322` | `y² = x(x² − 179676x + 408405464644)` (minimal `[0,0,0,397644309652,24030548691937872]`), ℤ/2 | **2-isogeny descent, bound 0**: `Sel^φ = {1, 102101366161}`, `Sel^φ̂ = {1, −1}` (own; PARI `R+s = 0` on both curves of the class) | 32 + 32 | **ready in shape** (a 2-isogeny checker over `ℤ`, like `E1Descent` over `ℤ[√2]`); exclusions by `∞` and mod `11, 16, 32, 25, 157, 241², 719²` |
| | (440,279) directly: sextic `L1·L4·q₊·q₋`, quotient `E₊` (§2), `d = 2`, no case split | `y² = x(x − 32487626939825918)(x + 7046022037713282)`, ℤ/2×ℤ/2 (and a second curve, §3) | full 2-descent, `dim Sel² = 2` (own; PARI) | 2²² ≈ 4.2·10⁶ | `RankZeroGen` shape, but far too many classes for `Cert.check` as written |
| (627,364)/(991,263) | **(991,263)**, case split, `Q = L1·L2·L3·L5` (`t=0`) / `L1·L3·L4·L6` (`t=∞`), `d = 263` | `y² = x(x − 42978642333)(x + 43697445792)`, ℤ/2×ℤ/2 | full 2-descent, `dim Sel² = 2`, 4 classes (own, two programs; PARI) | 2¹⁷ = 131,072 | `RankZeroGen` shape; with `excludedAt` and prime powers `≤ 10⁴`, 109 classes survive instead of 4: needs stronger local exclusions (valuations at 5, 11, 19, 29, 263, 991) |
| (609,200)/(809,409) | **(809,409)**, case split, `Q = L1·L3·L4·L5` (`t=0`) / `L1·L2·L3·L6` (`t=∞`), `d = 809` | `[0,−1,0,−4350899660484700737,3487581724270396365227526273]`, ℤ/2, cubic algebra `ℚ × ℚ(√2)` | full 2-descent over `ℚ × ℚ(√2)`, bound 0 (**PARI and z46 (`descent_sqrt2.py`)**); every 2-isogeny edge of the class gives 2 (own), the full-2-torsion member has `dim Sel² = 4` (own) | — | neither `RankZeroGen` nor 2-isogeny; would need a full 2-descent over `ℚ(√2)` (lean_rank has `ℤ√2` from `E1Descent`) |

No route of this kind was found on the **square-type** members (609,200) and (627,364) (24 quartics: least 2-Selmer
bound 1; 4 sextics, 2 quotients each: least 1), nor on the twelve quotients of `G1_FULL_SYSTEM.md` Result 3 at any of
the six ratios (least bound 1; a point of infinite order found on every curve except four at (809,409)).

**Recommendation for K1:** start with (440,279)/(719,161): 64 classes, a 2-isogeny descent, every exclusion explicit
(§4). (627,364)/(991,263) needs an `excludedAt` that reads valuations, or a certificate by local images and linear
algebra instead of class enumeration. (609,200)/(809,409) stays with its Cassels–Tate or Demjanenko–Manin routes
unless a 2-descent over `ℚ(√2)` is built.

## 1. The case split (twice-square members)

Steps 1–3 of the chain unchanged: a solution `t0 = u/v` has, form by form, the tuple of one of the two degenerate
solutions; for `S = 2k²` these are `t = 0` (`(u, v) = (0, 1)`) and `t = ∞` (`(1, 0)`). Step 4: `v⁴·Q(s0)` is a
product of the forms `α0, ᾱ0, α8, ᾱ8, γ4, γ̄4, γL, γ̄L, γU, γ̄U` times constants of `ℚ(i)` (`v·L1 = α0`, `v·L2 = ᾱ0`,
`v·L3 = ᾱ8`, `v·L4 = α8`, `v·L5 = i·γ̄4`, `v·L6 = −i·γ4`, `v²·q₊ = −γL·γ̄U`, `v²·q₋ = −γ̄L·γU`), so its class in
`K*/K*²` is a fixed function of the tuple, equal to the class of the binary quartic `Q^h(−iu, v)` at the degenerate
pair with the same tuple: `Q^h(0, 1) = Q(0)`, `Q^h(−i, 0) = lc(Q)`, both nonzero rationals. So in case `t = 0`
`d0 = Q(0)` mod squares, in case `t = ∞` `d∞ = lc(Q)`; `second_descent.py` used a quartic only when `d0 = d∞`.
Everything after step 4 is unchanged (rank 0 of `E` or `E⁽⁻¹⁾`; the equation of step 8 for every torsion point of
`E(ℚ(i))`; the rational `t`; partners). For the square type the split adds nothing: `Q(−i)` and `Q(i)` are conjugate.

*Positive check.* In each case the degenerate solution of that case is a point of its curve (`d0·Q(0)`, `d∞·lc(Q)` are
squares), and step 8 returns `t = 0` on the curves of case `t = 0`: the equations see the real point.

*The two cases are one curve.* `s ↦ −1/s` (`t ↦ 1/t`) maps `L1 ↔ L3`, `L2 ↔ L4`, `L5 ↔ L6`, `q₊ ↔ q₋` up to powers of
`s`, hence the quartic of one case to that of the other (`L1L2L3L5 ↔ L1L3L4L6`, `L1L3L4L5 ↔ L1L2L3L6`,
`q₊L3L5 ↔ q₋L1L6 ∼ q₊L2L5` after `s ↦ −s`); PARI gives identical minimal models (§3). Lean may instead reduce to one
case by `G1.fullSquares_inv`, provided `t ↦ 1/t` exchanges the two degenerate tuples: it does (z46). The case split needs the **five-class** tuple of step 3 (`gauss_descent.py`, `indep_class.py`, `experiments/census/local_step_exhaustion/local_bf.py`, z21's), not the four classes of `tuple_descent.py`, whenever `Q` contains exactly one of `L5`, `L6` (the class of `γ4`) (review z46).

## 2. The quotient of a genus-2 curve (sextic `F`, involution `s ↦ 1/s`)

For a sextic product `F` of the forms with `s⁶F(1/s) = F(s)` — exactly four: `L1L2L3L4q₊`, `L1L2L3L4q₋`, `L1L4q₊q₋`,
`L2L3q₊q₋` (`L5` is anti-invariant; every sextic is anti-invariant under `s ↦ −1/s`) — write `F(s) = s³·G(U)`,
`U = s + 1/s`, `G = f₆(U³ − 3U) + f₅(U² − 2) + f₄U + f₃`. If `Y0² = d·F(s0)`, then `Y1 = Y0(s0 + 1)/s0²` satisfies
`Y1² = d·G(U0)(U0 + 2)`, and `Y0(s0 − 1)/s0²` gives `d·G(U0)(U0 − 2)` (polynomial identities; `sextic.py`, `check_G`).
`U0 = −it0 + i/t0 ∈ iℚ`, so `σ(U0) = −U0`, and the curve `Y² = d·G(U)(U ± 2)` over `ℚ` (rational point `U = ∓2`) is
in the situation of steps 5–9 with `s` replaced by `U`; a rational `U0 = iw` gives `t0 = −(w ± √(w² + 4))/2`. The
class of `F(s0)` is fixed by the tuple as in step 4. For `L1L4q₊q₋` at the square type `v⁶F(s0) = α0·α8·N(γL)·N(γU)`,
`N(γL)N(γU)` is a rational square at a solution, and `α0α8 = i(m² + n²)` at `t = 1`, so `d = 2` (`i = (1 + i)²/2`).

At (440,279): `E₊` of `Y² = 2·G(U)(U + 2)` (summand `E₊⁽⁻¹⁾`) and `E₋` (summand `E₋`) have 2-Selmer bound 0 on the
full-2-torsion member of their classes (PARI `[0,0,0]`; own `full2_linear.py`: `dim Sel² = 2`); step 8:
`E(ℚ(i))_tors ≅ ℤ/2×ℤ/2`, no identity, rational `t` only `±1` (degenerate, real points of the curve, returned by the
equations). The same two curves serve (719,161) (sextics `L1L2L3L4q±`, both cases, `d = 2`; there `t = 0` is returned).
At (609,200), (627,364), (809,409), (991,263): least bound 1.

## 3. The table (every usable summand with 2-Selmer bound 0)

`d` = class of the case. Summand: `E = Jac(Y² = d·Q)`, `E⁽⁻¹⁾ = Jac(Y² = −d·Q)`. "bound": PARI `R + s` on the curve
named. "own": `full2_linear.py` (`dim Sel² − 2`) on full-2-torsion curves, `isog.py` per rational 2-torsion point.
Step 8 (`verify_eq.py`, `sextic.py`): "closed" in every row (no identity, only degenerate `t`), `E(ℚ(i))_tors ≅
ℤ/2×ℤ/2`.

| ratio | case | `Q` / quotient | `d` | summand | curve with bound 0 (minimal model) | in its class | `F(ℚ)_tors` | bound | own | usable |
|---|---|---|---|---|---|---|---|---|---|---|
| (991,263) | `t=0` / `t=∞` | `L1L2L3L5` / `L1L3L4L6` | 263 | `E⁽⁻¹⁾` | `[0,0,0,−1878229119697580700963,450012107484003566240561001762]` ≅ `y² = x(x−42978642333)(x+43697445792)` | full-2-torsion member of 4 | ℤ/2×ℤ/2 | 0 | full 0; isog 2, 4, 2 | yes |
| (991,263) | `t=0` / `t=∞` | `L1L2L3L6` / `L1L3L4L5` | 263 | `E⁽⁻¹⁾` / `E` | `[0,−1,0,−678769279010686226120,6677431505453039512186897268532]` (`ℚ×ℚ(√521266)`) | leaf of 4 | ℤ/2 | 0 | isog 2 | chain yes, Lean no |
| (991,263) | `t=0` / `t=∞` | `q₊L3L5` / `q₊L2L5` | 526 | `E⁽⁻¹⁾` / `E` | `[0,1,0,−398304009214,25160205504789992]` | 1 of 2 | ℤ/2 | 0 | isog 2 | chain yes, Lean no |
| (719,161) | `t=0` / `t=∞` | `q₊L3L5` / `q₊L2L5` | 322 | `E⁽⁻¹⁾` / `E` | `[0,0,0,397644309652,24030548691937872]` ≅ `y² = x(x² − 179676x + 408405464644)`; its 2-isogenous `[0,0,0,−102773938348,3050813895486672]` also 0 | both of 2 | ℤ/2 | 0, 0 | **isog 0** | **yes, Lean-ready** |
| (719,161) | `t=0` / `t=∞` | `q₊L4L5` / `q₊L1L5` | 322 | `E⁽⁻¹⁾` | `[0,1,0,154271970671,−15414109453054849]` (`ℚ×ℚ(i)`) | 1 of 2 | ℤ/2 | 0 | isog 2 | chain yes |
| (719,161) | both | sextics `L1L2L3L4q±`, `E±` | 2 | `E⁽⁻¹⁾` | the two curves of the next two rows | | | 0 | full 0 | yes |
| (440,279) | `t=±1` | sextic `L1L4q₊q₋`, `E₊` (also `L2L3q₊q₋`, `E₋`) | 2 | `E⁽⁻¹⁾` | `[0,1,0,−444666955369421700965146553399041,−3161098055411017334871751981870807673897115498241]` ≅ `y² = x(x−32487626939825918)(x+7046022037713282)` | full-2-torsion member of 4 | ℤ/2×ℤ/2 | 0 | full 0 | **yes** |
| (440,279) | `t=±1` | sextic `L1L4q₊q₋`, `E₋` (also `L2L3q₊q₋`, `E₊`) | 2 | `E` | `[0,1,0,−93736163811680539175025412377601,338216696133035573137382309093747534597294822399]` ≅ `y² = x(x−1628965778670398)(x+15895344886676802)` | full-2-torsion member of 4 | ℤ/2×ℤ/2 | 0 | full 0 | yes |
| (809,409) | `t=0` / `t=∞` | `L1L3L4L5` / `L1L2L3L6` | 809 | `E⁽⁻¹⁾` / `E` | `[0,−1,0,−4350899660484700737,3487581724270396365227526273]` (`ℚ×ℚ(√2)`) | leaf of 4; the full-2-torsion member `y² = x(x−2141461832)(x+2659221832)` has `dim Sel² = 4` (own) | ℤ/2 | 0 | isog 2 on every edge | chain yes; Lean not with these tools |
| (609,200), (627,364) | `t=±1` | 18 quartic-twists, 16 sextic quotient-twists | | | | | | least 1 | | no |

Even quartics with a summand of bound 0 (unusable: identity in step 8): `L1L2L5L6`, `L3L4L5L6` at (719,161) and
(991,263), as `SECOND_DESCENT.md` §4 says.

## 4. For K1: the data

**(440,279)/(719,161), 2-isogeny descent.** `E: y² = x(x² + ax + b)`, `a = −179676`, `b = 408405464644 =
2²·157·241·2698453`; `E': Y² = X(X² + 359352X − 1601338393600)`, `a² − 4b = −2¹⁰·5²·11²·719²`. `Sel^φ(E) = {1,
102101366161}` (images of `O`, `(0,0)`; `102101366161 = b/4`), `Sel^φ̂(E') = {1, −1}` (images of `O`, `(0,0)` on `E'`),
so `2^rank = 2·2/4 = 1`. Every other squarefree `d` (signed products of the primes of `b`, resp. `b'`) is excluded by
the real place or because `N² = dX⁴ + aX²Z² + (b/d)Z⁴` has no solution mod `M` with `p ∤ gcd(X, Z)` (projective
enumeration; `isog_cert.py`, `isog_cert_719_161.jsonl` lists the modulus of each `d`): `φ`: 16 by `∞`, 8 by `M = 11`,
4 by `16`, 2 by `32`; `φ̂`: 8 by `157`, 16 by `25`, 4 by `241²` (`d = ±11, ±15818`), 2 by `719²` (`d = ±1438`). The `p²`
cases are one-step valuation arguments (for `d = ±1438`: `719 | d`, `719 | b'/d`, `719 ∤ a'`, `a'` a non-residue mod
719, so `719 | XZ`, and then the value has valuation 1). Chain curves: `E⁽⁻¹⁾` of `Y² = 322·q₊L3L5(s)` (case `t=0`) and
`E` of `Y² = 322·q₊L2L5(s)` (case `t=∞`); `models.jsonl` gives the step-5 models (`s = r + A/x`) and the `[u, r, s, t]`
(PARI convention) from each and from the certified model to the common minimal model; step 8: `verify_new.jsonl`.
`partner_forms` at (440,279), `t ≠ 1`, then closes (440,279) (review z46: the needed direction is `partner_forms`, not the chain's step-10 `partner_forms_half`, which runs the other way).

**(627,364)/(991,263), `RankZeroGen` shape.** `e₂ = 42978642333 = 3·11·19·263²·991`, `e₃ = −43697445792 =
−2⁵·3·7²·11·13²·19·263`, `e₂ − e₃ = 3·5⁴·11·19·29²·263`; `S₁ = [2,3,7,11,13,19,263,991]`, `S₂ = [3,5,11,19,29,263,991]`;
Selmer = `{(1,1), (621357, 260633), (−521266, −621357), (−329802, −164901)}` = images of the 2-torsion (own brute
force over all 131,072 classes with exact `ℚ_p` tests, `full2_exact.py`; own linear algebra, `full2_linear.py`; PARI).
First excluding place: `∞` 65,536, 2 49,152, 3 12,288, 5 2,048, 7 1,024, 11 768, 13 128, 19 96, 29 16, 263 12.
`lean_cert.py` (the semantics of `excludedAt`; self-test against a literal transcription: 0 disagreements in 1,794)
with prime powers up to `10⁴` leaves 109 classes (`lean_sem_991.json`); the 105 extra ones are excluded exactly only
at subsets of {5, 11, 19, 29, 263, 991} (`surv_991.json`), at precisions (`263²`, `991²`, `29³`, …) where
`excludedAt`'s cost `|L|³` is out of reach. Another translate of the model also leaves 109. Chain curve: `E⁽⁻¹⁾` of
`Y² = 263·L1L2L3L5(s)` (`models.jsonl`).

## 5. Controls

- Known rank-0 summands recovered by the same search: (195,28) `L1L3L5L6`, `d = 1`, `E` (bound 0, full 2-torsion; own
  isog 0); (223,167) `L1L3L5L6`, `d = 37241`, `E⁽⁻¹⁾` (both cases); (861,620) `q₊L2L3`, `d = 713842`, `E⁽⁻¹⁾`.
  `verify_eq.py` reproduces their `E(ℚ(i))_tors` of order 8, 4, 4 and the rational `t` of `second_exact.txt`, and order 4
  for (609,200) `q₊L1L4`. The sextic quotients of (195,28) return `t = ±1` and close, as they must on a closed ratio.
- The 22 ratios of `LAST_PAIR.md` §10 (closed there by the CVV route): the case split closes the 4 twice-square
  partners (1487,641), (1927,863), (2303,1913), (2383,1831), each with a curve of 2-isogeny bound 0 in both cases
  (`close_all.jsonl`); nothing on the 15 square-type ratios (least bound 1, as `SECOND_DESCENT.md` found) nor on
  (2377,287), (2473,1097), (2953,1777); only degenerate `t` everywhere, so no conflict with §10. Sextic quotients on
  the 22 (`sextic_wide22.jsonl`, `sextic_summary.py`): routes (bound 0, step 8 closed) at the square-type (2331,1300)
  (full-2-torsion curves, as at (440,279)) and (2752,825) (curves with one 2-torsion point); none elsewhere. So 10 of
  the 22 have a plain-2-descent route, directly or through the partner: (1064,423)~(1487,641), (1395,532)~(1927,863),
  (2108,195)~(2303,1913), (2107,276)~(2383,1831), (2331,1300), (2752,825).
- Own descents against PARI: `isog.py` on 80 random curves (never below PARI's lower bound, equal to `R + s` on 75);
  `full2_exact.py`, `full2_linear.py` on 40 random curves each (40 of 40 equal to `R + s`).

## 6. What is not checked

- Nobody has read any of this. Step 8 rests on one implementation here (`verify_eq.py`, PARI `nfroots`/`elltors` over
  `ℚ(i)`) beside the original `second_descent.py`/`second_exact.py` logic it re-implements; for the new curves only
  `verify_eq.py`/`sextic.py` ran.
- The rank inputs are 2-descents in two implementations each (for (809,409): PARI and z46's `descent_sqrt2.py`).
- The class step (step 3) is that of the chain (five implementations, all AI-written); the case split uses nothing
  more. The sextic route uses the class of a sextic, determined by the tuple in the same way (not run through
  `indep_fourclass.py`).
- No literature search for the case split or the sextic quotients.
- No planted negative control for the case split or the sextic quotients (the positive control is that the
  degenerate point of each case lies on its curve and is returned by step 8).
- 2-isogeny bounds of the (440,279) sextic classes (`isog_440.jsonl`): 2 to 6, but with undecided branches at the
  primes 14557, 18397, 2698453 (counted soluble), so only upper bounds; no 2-isogeny route claimed there.
- The extension of §7: z46's own descents close both cases of 11 of the 18 ((1241,313), (1561,73), (1561,527), (1583,631), (1817,1193), (1831,1351), (1871,103), (1897,713), (2177,1489), (2359,79), (2807,2599)); the other 7 rest on PARI (and step 8 on `verify_eq.py`).

## 7. Extension (not asked): the 45 ratios with `1000 < m ≤ 3000` left by `LAST_PAIR.md` §10

The same programs, unchanged (`routes_left45.jsonl`, `close_all_left45.jsonl`; rank bounds PARI `R + s` only, step 8
`verify_eq.py`): the case split closes **18** of the 45 directly, all of twice-square type, in both cases, with only
degenerate `t` (no bound-0 candidate anywhere failed step 8) — (1103,529), (1127,697), (1207,823), (1241,313), (1241,959), (1561,73), (1561,527), (1583,631),
(1687,23), (1817,1193), (1831,1351), (1871,103), (1897,713), (2177,1489), (2263,1409), (2359,79), (2711,1423),
(2807,2599) — and with their partners in the list **30 of 45**. Of the 18, z46's own descents close both cases of 11 ((1241,313), (1561,73), (1561,527), (1583,631), (1817,1193), (1831,1351), (1871,103), (1897,713), (2177,1489), (2359,79), (2807,2599)); the other 7 rest on PARI (review z46; the earlier sentence here counted X9's `lean_isog` flag, which is not an own descent). Left before the sextic quotients (15):
(1161,560), (1672,1575), (1721,601), (2077,1764), (2257,1176), (2303,96), (2337,784), (2399,2207), (2400,1679),
(2583,1144), (2624,657), (2775,2128), (2793,424), (2805,212), (2993,1824). Sextic quotients (`sextic_left45.jsonl`) close one more, the square-type (2793,424); so **19** directly and **31 of 45** with partners, and 14 are left: (1161,560), (1672,1575), (1721,601), (2077,1764), (2257,1176), (2303,96), (2337,784), (2399,2207), (2400,1679), (2583,1144), (2624,657), (2775,2128), (2805,212), (2993,1824).
These are results of an uncounted experiment resting on the class step of the chain at these ratios (the first descent
of `SECOND_DESCENT.md` §6 "Beyond the census", which left exactly the two degenerate tuples for all 604 ratios there).

## 8. Files

`routes.py`, `routes_main.jsonl`, `routes_wide22.jsonl`, `summarize.py`, `verify_eq.py`, `verify_new.jsonl`,
`close_all.py`, `close_all.jsonl`, `sextic.py`, `sextic_main.jsonl`, `sextic_wide22.jsonl`, `isog.py`, `test_isog.py`,
`isog_cands.jsonl`, `isog_cert.py`, `isog_cert_719_161.jsonl`, `full2_exact.py`, `full2_linear.py`,
`full2_linear_main.jsonl`, `lean_cert.py`, `lean_sem_991.json`, `survivors_places.py`, `surv_991.json`,
`result3_check.py`, `result3_check.jsonl`, `models.py`, `models.jsonl`, `sextic_summary.py`, `isog_440.jsonl`,
`left45.txt`, `routes_left45.jsonl`, `close_all_left45.jsonl`, `sextic_left45.jsonl`.
