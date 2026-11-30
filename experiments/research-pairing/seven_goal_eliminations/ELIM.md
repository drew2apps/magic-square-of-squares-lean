Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z47 (`reviews/review_z47.md`: 7G-E-1, 7G-E-2, 7G-M-1, 7G-F, 7G-W, 7G-B1–B3 hold; 7G-B5 conditional on a tier-E input; 7G-N are argued remarks; 86 → 54 reproduced one-to-one, 84 − 30 with z41's F2); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Old names: Theorem FC = Theorem HC, (C2) = (HC2) (renamed after review z37). Written by an AI model, not read by a person.

# Seven squares, centre root p^k q^l: the finite eliminations of rounds 12 and 13, run (round 13b)

Research session, 28 November 2026. Tier D: nothing here has been read by a person or by a reviewer. No priority
is claimed and nothing is called new (§7). Names in this folder carry the prefix "7G-E".
Depends on: Theorem FC (`../hourglass_fixed_cofactor/`, under review), the round-10 classification and residual
list (`../seven_two_primes/`, under review), statements 7C-A, 7C-B, 7C-P of `../seven_cyclotomic/` (round 12,
unreviewed), statements 7G-W (b) and 7G-S of `../seven_goal_cones/` (round 13, unreviewed), the sweep (C2) of
`../hourglass_fixed_prime_power/`, and the list `../seven_goal_residual/residual_k6_l6_round13.txt`.

The two-prime problem for seven squares is **not** proved here. This folder runs finite eliminations that rounds
12 and 13 had reduced to but not run, and updates the residual list.

## 0. Summary

1. **Result.** Of the 86 supports of the round-13 residual list (`k, l ≤ 6`; 20 side, 27 interior, 39 of shape 2b),
   **32 are closed here for all primes** (18 interior, 14 of shape 2b), given the statements listed in §5:
   24 by the pinch of 7C-P (strip type I; 17 of them also use the sweep (C2)), 6 by the strips of 7G-S (types II and
   III), 2 by direct enumeration of a bounded alternative (7G-E-4). **54 remain: 20 side supports (twist +3,
   untouched here), 9 interior and 25 of shape 2b; each of these 34 non-side supports has a genuine cone in at
   least one sign pattern** (`run_elim.txt`). These 32 are exactly the 32 supports that `cone_classify.txt` of round
   13 lists as having no genuine cone. Per `k + l = 6, …, 12`: open before 2, 6, 10, 20, 21, 16, 11; closed here
   0, 0, 4, 8, 9, 6, 5; open now 2, 6, 6, 12, 12, 10, 6.
2. **Sign patterns.** 196 open patterns on non-side supports before; 84 closed here; 112 remain, all with a
   genuine cone. No strip or bounded alternative of the list is left uncomputed.
3. **Method.** A modular certificate (7G-E-1) replaces almost all resultants: 400 zero-dimensional systems with
   127 480 constants in all; 126 512 constants are excluded by one prime `r ≡ 3 (mod 4)`, `r ≤ 131`, each; 968 go
   to an exact resultant (the certificate cannot exclude a constant for which an inadmissible point such as
   `(τ, ρ) = (0, 0)` solves the system); none has an admissible rational point, none is undecided. The equations are used with
   coprime exponents (7G-E-2), which lowers the degrees; no cap on the cofactors is needed (the joint bound of
   the two cofactors is the only bound used).
4. **Controls** (`elim_control.txt`): planted weighted solutions are found by both stages for the three strip
   types; on six small systems none of the 1200 constants excluded by stage 1 has a finite rational point in stage 2. **Reproduction** (`repro_round12.txt`): all
   28 sign patterns that round 12 closed by pinch (11 supports) get the same verdict and the same set of methods.
5. **A remark on round 12** (§3, 7G-E-3): its normal form puts the third sign of a 2a support to `+1`, so for
   2a supports it solved the system of one sign pattern twice. The systems with the true signs are solved here
   (reproduction part (b)): all closed. No closure of round 12 changes.

## 1. The systems

Notation as in `SEVEN_CYCLO.md` §4 and `CONES.md` §§0, 2–3: `π = λ(1 + τi)`, `σ = μ(1 + ρi)`; lines `(m_a, n_a)` with
signs `e_a`; `j`, `h` the depths; `R(τ, ρ) = 0` the relation; `(F₁, F₂)` a pair of first-step factors of degrees
`(d₁, d₂)` with sums of absolute coefficients at most `L₁, L₂` (7C-A), `|F₁(π)| = r₁q^{2h}`, `|F₂(σ)| = r₂p^{2j}`;
`S_p = c_p p^{4k−2j}`, `S_q = c_q q^{4l−2h}` the oriented sums of 7G-W (b) (the line whose exponent at that prime is
negative enters with the opposite sign), `0 < |S_p|, |S_q| < 3p^{2k}q^{2l}`.

**Statement 7G-E-2 (coprime exponents; proved, it is 7C-P and 7G-S with smaller exponents).** On a
configuration:

| type | degree identity | equation in `(π, σ)` | `(A, B)` | bound on `κ₀ = x^A y^B` |
|---|---|---|---|---|
| I | `d₁d₂ = 16jh` | `F₁(π)^A F₂(σ)^B = s·r₁^A r₂^B · q^{2hA} p^{2jB}` | `(4j, d₁)/gcd` | `≤ L₁^A L₂^B` |
| II | `d₁l = 4h(k−j)` | `F₁(π)^A S_p^B = s·r₁^A |c_p|^B · q^{2hA} p^{B(4k−2j)}` | `(l, h)/gcd` | `< L₁^A 3^B` |
| III | `d₂k = 4j(l−h)` | `F₂(σ)^A S_q^B = s·r₂^A |c_q|^B · p^{2jA} q^{B(4l−2h)}` | `(k, j)/gcd` | `< L₂^A 3^B` |

with `s = ±1`. Both sides are bihomogeneous in `(π, σ)` of the same bidegree, so with `p = λ²(1+τ²)`, `q = μ²(1+ρ²)` the
scalars cancel and each line is one equation `U(τ, ρ) = κ·V(τ, ρ)`, `κ = s·κ₀` a non-zero integer, `V` a product of
powers of `1 + τ²` and `1 + ρ²`.
*Proof.* Multiply the `A`-th power of the first cofactor equation by the `B`-th power of the second. Type I: the
`p`-exponents are `d₁A/2` and `2jB`, the `q`-exponents `2hA` and `d₂B/2`; they agree because `d₁A = 4jB` and
`d₂B = 4hA` (from `d₁d₂ = 16jh`). Bound: `r₁q^{2h} ≤ L₁p^{d₁/2}` to the power `A` times `r₂p^{2j} ≤ L₂q^{d₂/2}` to the power `B`.
Type II: `r₁q^{2h} ≤ L₁p^{d₁/2}` and `|c_p|p^{2(k−j)} < 3q^{2l}`; with `A/B = l/h` the powers of `p` and `q` cancel because
`d₁l = 4h(k−j)`. Type III is the mirror. ∎
Compared with round 12 (exponents `(4j, d₁)`): the same solutions, degrees divided by `gcd(4j, d₁)`, both signs
`s` to be run. Only `x^A y^B` enters, so the list of constants is the set of integers of that form below the bound;
no separate bounds on `r₁, r₂, c_p, c_q` (round 12's cap 40) are needed. The restrictions of 7G-W (d) on `c_p, c_q`
(odd, primes `≡ ±1 mod 12`) are **not used**: every integer below the bound is run (in all 400
systems the lists of constants are supersets of the exact lists (L rounded up to 1/1000; 24 systems have one extra
pair ±L^A·3^B); review z47).

**Statement 7G-E-1 (modular certificate; proved).** Let `R^h, U^h, V^h ∈ ℤ[a, b; c, d]` be the bihomogeneous forms of
`R, U, V` (`τ = b/a`, `ρ = d/c`), `κ` an integer, `r ≡ 3 (mod 4)` a prime, and

    Φ_r = { U^h(P)/V^h(P) : P ∈ ℙ¹(𝔽_r) × ℙ¹(𝔽_r), R^h(P) = 0 } ⊂ 𝔽_r.

If `κ mod r ∉ Φ_r`, then the system `R = 0`, `U = κV` has no rational solution `(τ, ρ) ∈ ℙ¹(ℚ) × ℙ¹(ℚ)` at all.
In particular a configuration with this constant does not exist:
its vectors `(Re π, Im π)`, `(Re σ, Im σ)` are primitive and satisfy `R^h = 0` and `U^h = κV^h` exactly in `ℤ` (7G-E-2). No
coefficient is inverted, so a prime `r` dividing a leading coefficient or a content needs no exclusion (a content of
`R^h` divisible by `r` only enlarges `Φ_r`); points at infinity are among the `(r + 1)²` points.
*Proof.* A rational solution has coprime integer coordinates `(a : b)`, `(c : d)`; they are zeros of `R^h` and of
`U^h − κV^h`, and they reduce to a point `P` of `ℙ¹(𝔽_r)²` with `R^h(P) = 0`, `U^h(P) = κV^h(P)`. `V^h` is a product of powers
of `a² + b²` and `c² + d²`, which do not vanish at a point of `ℙ¹(𝔽_r)` since `−1` is not a square modulo `r`. So
`κ ≡ U^h(P)/V^h(P)`. The quotient does not depend on the representatives because `U^h, V^h` have the same bidegree. ∎
`Φ_r` is computed once per system and prime (all `(r+1)²` points, Gaussian arithmetic modulo `r`), for all
constants at once. The certificate excludes inadmissible points too, so it cannot exclude a constant for which
`(0, 0)` or another point with `τ, ρ ∈ {0, ±1, ∞}` solves the system; those constants (in this run: `±1, ±3, ±5, ±9, ±25, 121, 363, ±625, ±1875`) go to the resultant, which finds no admissible point.

**Statement 7G-E-4 (bounded alternatives; proved, then a finite exact check).** If for a pair of factors none of
the three degree identities holds and the lower bound for `θ = log p / log q` exceeds the upper bound
(`CONES.md` §3), the inequalities of the alternative with `p, q ≥ 5` bound `p` and `q`; `run_elim.py` finds powers of two
`P, Q` with "`p ≥ P`" and "`q ≥ Q`" infeasible (exact Farkas certificates of `cyc7.infeasible`), lists all pairs of
distinct primes `≡ 1 (mod 4)` below them satisfying all inequalities (exact integer test), and evaluates the
relation for `(π, σ)` and `(π, σ̄)` (the other two choices are complex conjugates). No zero ⇒ no configuration in
this alternative. For the two supports closed this way: `p < 512`, `q < 4096` (resp. mirrored), 102 pairs, no zero.
This does not use (C2).

## 2. The run (`run_elim.py` → `run_elim.txt`, `elim_checkpoint.txt`)

For every non-side support of the list and every open sign pattern, with the true signs (§3), every pair of
explicit irreducible factors `(F₁, F₂)` (as in `pinch.py`) is treated in this order: closed by the inequalities
("proof": infeasible, or no pair of primes), closed with (C2), type I, type II, type III (the first that closes),
bounded (7G-E-4), genuine cone (open). A pattern is closed if every pair is; a support if every pattern is.
Primes dividing the index of a binomial are handled as in round 12 (sent to (C2)).

| | systems | constants | excluded by 7G-E-1 | resultants | admissible points |
|---|---|---|---|---|---|
| type I | 336 | 26 728 | 26 072 | 656 | 0 |
| type II | 32 | 50 376 | 50 220 | 156 | 0 |
| type III | 32 | 50 376 | 50 220 | 156 | 0 |

(Type II depends only on `F₁`, type III only on `F₂`; a system is counted once.) Stage 1 uses the primes
`43, 47, 59, …` (`≡ 3 mod 4`, the first 40); the largest prime needed for an exclusion is 131.

Supports closed (method per sign pattern in `closed_round13b.txt`):

- **strips of 7G-S (6):** `(2,6),(2,−5),(1,−6)` [III]; `(6,2),(6,−1),(5,−2)` [II]; `(4,6),(4,−5),(2,−6)` [III];
  `(6,4),(6,−2),(5,−4)` [II]; `(6,6),(6,−5),(3,−6)` [III]; `(6,6),(6,−3),(5,−6)` [II].
- **bounded, enumerated (2):** `(5,5),(5,−4),(3,−5)`; `(5,5),(5,−3),(4,−5)`.
- **pinch, no (C2) (7):** `(3,−6),(3,6),(2,−5)`; `(4,−6),(4,6),(3,−4)`; `(5,5),(5,−3),(3,−5)`; `(6,−3),(6,3),(5,−2)`;
  `(6,−4),(6,4),(4,−3)`; `(6,−6),(6,6),(4,−5)`; `(6,−6),(6,6),(5,−4)`.
- **pinch + (C2) (17):** `(3,−5),(3,5),(2,−4)`; `(3,6),(3,−4),(2,−6)`; `(4,−5),(4,5),(2,−4)`; `(4,−5),(4,5),(3,−3)`;
  `(5,−3),(5,3),(4,−2)`; `(5,−4),(5,4),(3,−3)`; `(5,−4),(5,4),(4,−2)`; `(5,−5),(5,5),(3,−4)`; `(5,−5),(5,5),(4,−3)`;
  `(5,6),(5,−4),(3,−6)`; `(5,−6),(5,6),(3,−5)`; `(5,−6),(5,6),(4,−4)`; `(6,3),(6,−2),(4,−3)`; `(6,5),(6,−3),(4,−5)`;
  `(6,−5),(6,5),(4,−4)`; `(6,−5),(6,5),(5,−3)`; `(6,6),(6,−4),(4,−6)`.

Consequence for `k + l = 8` (given §5): six supports remain. Two are side supports with twist +3
(`(2,−6),(2,6),(2,−5)` and `(6,−2),(6,2),(5,−2)`); four have a genuine cone (`(3,5),(3,−4),(2,−5)`, `(5,3),(5,−2),(4,−3)`,
`(4,4),(4,−3),(3,−4)`, `(4,−4),(4,4),(3,−3)`). So for the centre roots `p²q⁶` and `p⁶q²` one support each is left (the side
support). The exact list for all `k, l ≤ 6` is `residual_k6_l6_round13b.txt`.

## 3. 7G-E-3: the substitution `τ → (1+τ)/(1−τ)`, and the 2a normal form of round 12

**Statement 7G-E-3 (proved; identity checked by machine on 24 relations).** With `τ′ = (1+τ)/(1−τ)`:
`(1−τ)^{4k} R_e(τ′, ρ) = (−4)^k R_{e′}(τ, ρ)`, `e′_a = e_a(−1)^{k−|m_a|}`. The same in `ρ` with `(−1)^{l−|n_a|}`.
*Proof.* `(1+i)(1+τi) = (1−τ)(1+τ′i)`, so `(1+τ′i)⁴ = −4(1+τi)⁴/(1−τ)⁴` and `1+τ′² = 2(1+τ²)/(1−τ)²`; the term of line `a` is
multiplied by `4^k(−1)^{|m_a|}/(1−τ)^{4k}`. ∎
So for a 2a support the curves of the sign patterns `(1, e₂, +1)` and `(1, e₂, −1)` are isomorphic over `ℚ` when
`j` or `h` is odd, by a map that permutes `{0, ±1, ∞}` and (not written out here) carries a first-step factor to
another factor of the same degree. `seven_cyclotomic/update_residual.py` (`normal_form`) sends both list patterns
`(1, e_b, ±1)` of a 2a support to the third sign `+1`, although the true third sign after `σ ↔ σ̄` is `e_a e_c`; the
inequalities do not depend on it, the relation does. All 2a supports that round 12 closed by pinch have `j` or `h`
odd, which is consistent with its verdicts being right, but that argument is not what is relied on here:
`repro_round12.py` part (b) solves all 28 systems with the true signs directly (20 of them on 2a supports; for
10 of these the true third sign is `−1`, so round 12 had solved the other pattern's system): all closed.
In this folder `elim7.normal_form` keeps the true third sign.

## 4. Validation

- `elim_control.py` → `elim_control.txt`. (A) plants on small supports, both stages; (B) plants on supports of
  the residual list up to `k = l = 6`, stage 1 only, and the divisibility of 7G-W (b) in weighted form on these
  plants; (C) the two stages against each other on all constants of six small systems; (D) the identity of
  7G-E-3; (E) the unit multipliers and contents in the normalisation of the first-step factors (contents are
  1 or 2, as the first step needs); in all 194 plants: (A) 50 through both stages, (B) 144 through stage 1. Numbers in `NOTES.md`.
- `repro_round12.py` → `repro_round12.txt`: the 28 pinch patterns of round 12, (a) in round 12's normal form:
  identical verdict and methods; (b) with the true signs: closed.
- What a plant does and does not test: the weighted relation is a different curve from the real one, so the
  plants test the equations of 7G-E-2 (in particular the formulas of 7G-S, which round 13 had not machine-checked)
  and the code of both stages; they do not test the inputs from earlier rounds (§5).

## 5. What each closure depends on

Every closure here: the round-10 reduction to shapes 2a and 2b and the residual list itself (under review);
Theorem FC, Lemmas 1–3 and Step B (under review); 7C-A (a), (b) (round 12, proved there, unreviewed): the value of
exactly one explicit factor is divisible by `q^{2h}` resp. `p^{2j}` when the prime does not divide the index, with
the size bound `L·N^{d/2}`; 7C-B (second-step bounds) for the alternatives closed by inequalities; PARI
(`polresultant`, `nfroots`, `gcd`) for the resultants; numpy integer arithmetic modulo `r` for stage 1.

- **pinch (type I):** additionally 7C-P in the form 7G-E-2. Nothing from round 13.
- **(C2)** where listed: the sweep "no configuration with `min(p^k, q^l) ≤ 10⁹`" (computed in
  `../hourglass_fixed_prime_power/`), used exactly as in round 12 (alternatives infeasible beyond it, and primes
  dividing an index).
- **strips II, III:** additionally 7G-W (b) of round 13, and only this part of it: `p^{4k−2j} | S_p`, `q^{4l−2h} | S_q`
  (proved there on paper from FC Step B; tested there on 63 168 weighted plants and here on the plants of control
  (B)), `S_p, S_q ≠ 0` (FC Lemma 2) and `|S_p|, |S_q| < 3p^{2k}q^{2l}` (trivial). **Not used:** the coprimality of
  `c_p, c_q` to `pq`, 7G-W (c), and 7G-W (d) (parity, `9 ∤`, primes `≡ ±1 mod 12`). So the untested parts of 7G-W do
  not enter any closure.
- **enum:** only the inequalities of the alternative (7C-A, 7C-B) and an exact evaluation of the relation.

## 6. Not done

- Nothing for genuine cones (112 sign patterns on 34 supports) and nothing for the 20 side supports.
- Review z47 (run 16) implemented both stages independently (`z47lib.py`): stage 1 on all 400
  systems, the same 968 survivors with the same primes; stage 2 on all 968 constants (the other variable for about 759, the same for about 209): no
  admissible point, none undecided; every survivor without a finite rational point that z47 examined has an
  inadmissible rational point at `τ = ∞` or `ρ = ∞`.
- The explicit factors come from sympy's factorisation over `ℚ(i)` (as in round 12); the property "unit × (1+i)^e ×
  integer form" is checked by construction, the completeness of the factorisation is sympy's.
- 7G-E-3's statement about the first-step factors under the substitution is not written out and not used.
- Exponents above 6: not treated. Reviewed by an AI agent (z47, run 16); no Lean.

## 7. Prior art

No search was made in this round and nothing here is claimed to be new: reduction of a bihomogeneous system
modulo a prime and resultants are standard tools, and 7G-E-2 is a restatement of 7C-P and 7G-S. The prior art
for the problem is as recorded in `SEVEN_CYCLO.md` §8 and `CONES.md` §8 (Voronsbekher, Zenodo
doi:10.5281/zenodo.21910218; uwe-schwarz/magic-squares-of-squares; not re-read here).
