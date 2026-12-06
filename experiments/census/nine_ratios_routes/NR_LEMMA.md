Written by an AI model, not read by a person.

# NR-1: the case split on the twice-square member (lemma, proof, and what a hostile reading found)

29 November 2026 (UTC), agent `nine`, research round 14. Experiment, not counted; the census and its counts are not
changed. The lead was a four-line summary of a conductor agent's work whose files were not available; everything
below is this agent's own derivation from `SECOND_DESCENT_CHAIN.md`, and is labelled so. No priority is claimed
(prior-art searches: `NOTES.md`). Status words: "proved" = written out step by step below, with its dependencies.

## Setting

`m > n > 0` coprime with `S = m² + n² = 2k²` (so `m, n` odd). `K = ℚ(i)`, `σ` conjugation, `t = u/v` in lowest
terms, `s = −it`. Forms of the chain: `α0 = mv + inu`, `α8 = nv + imu`, `γ4 = u + iv`, `γL`, `γU`. Linear factors
`L1 … L6`, `q₊`, `q₋` as in `SECOND_DESCENT.md` §2. Homogeneous versions (multiply by `v`, resp. `v²`):

    L1 = α0,  L2 = ᾱ0,  L3 = ᾱ8,  L4 = α8,  L5 = v + iu = i·γ̄4,  L6 = v − iu = −i·γ4,  q₊ = −γL·γ̄U,  q₋ = −γ̄L·γU.

A *tuple* is the five classes `(δ0, δ8, δ4, δL, δU)` in `K*/K*²` of the five forms at a solution. `τ0`, `τ∞` are the
tuples of `(u, v) = (0, 1)` and `(1, 0)`. For a quartic `Q` of the family (a product of four `L`, or of one `q` and
two `L`), `Qh(u, v) = v⁴Q(−iu/v)`; `Qh(0, 1) = Q(0)` and `Qh(1, 0) = lc(Q)` (all 24 quartics have degree 4).

## Which steps of the chain use that `d` is one number

Read against `SECOND_DESCENT_CHAIN.md`:

- Steps 1, 2, 3 do not mention `d`. Step 3 ends with: the tuple of a solution is `τ0` or `τ∞`.
- **Step 4** is where one number is assumed: "at the two degenerate solutions this class is the same rational `d`".
  The first half of step 4 (the class of `Q(s0)` is the product of the classes of the tuple and their conjugates)
  does not need it.
- **Step 5** builds one curve `C: Y² = dQ(s)`; steps 6–9 work on that curve; none of them uses `d` again except
  through `C`. Step 10 (partners) and 11 do not use `d`.

So the only thing that changes when the two classes differ is that step 4 gives a disjunction and steps 5–9 have to
be run once for each alternative.

## Lemma NR-1

Let `(m, n)` be of twice-square type and suppose step 3 holds for it: every solution `t0 ∈ ℚ` of the five forms
has tuple `τ0` or `τ∞` (five Gaussian classes, the class of `γ4` included).

1. **(the classes)** For every quartic `Q` of the family and every solution `t0 = u/v`, `s0 = −it0`:
   if the tuple is `τ0` then `Q(0)·Q(s0) ∈ K*²`; if it is `τ∞` then `lc(Q)·Q(s0) ∈ K*²`.
   Moreover `δ4 ∈ {1, i}`, with `δ4 = i` exactly when `u` is even and `δ4 = 1` exactly when `v` is even; `τ0` has
   `δ4 = i` and `τ∞` has `δ4 = 1`. So the two cases are "`u` even" and "`v` even".
2. **(one case)** Let `c ∈ {0, ∞}`, let `Q` be a quartic of the family with a rational root `r`, and let `d` be a
   non-zero rational with `d·Q(c) ∈ ±ℚ*²` (`Q(∞)` meaning `lc(Q)`); both signs are allowed. Let
   `C: Y² = dQ(s)`, `E` its Jacobian with origin the point `s = r`, `x = A/(s − r)`. If `E(ℚ)` is finite, then
   every solution with tuple `τ_c` has `s0 ∈ {0, ∞}` or satisfies, for some `T ∈ E(ℚ)_tors`, `T ≠ O`,

       x(T − P) = g(x(P)),   g(x) = −Ax/(2rx + A),   P = the point of C(K) above s0, P ∉ {O, T, −T}.

   For `T` of order 2 this is `F_T(s0) = 0` for an explicit `F_T ∈ ℚ[s]`, and a rational `t0` is then a common
   rational root of the real and imaginary parts of `F_T(−it)`.
3. **(no identity)** `F_T` is not the zero polynomial unless the set of roots of `Q` is stable under `s → −s`. The
   three even quartics `L1L2L3L4`, `L1L2L5L6`, `L3L4L5L6` are the only members of the family with that property.
4. **(the mirror)** `(u, v) → (v, u)` maps solutions to solutions and `τ∞` to `τ0`. So if every solution with
   tuple `τ0` has `t0 = 0`, then every solution has `t0 ∈ {0, ∞}`. Equivalently: case `∞` for the quartic `Q` is
   case `0` for the mirror quartic `Q*(s) = s⁴Q(−1/s)` (factors exchanged `1 ↔ 3`, `2 ↔ 4`, `5 ↔ 6`, `+ ↔ −`), and
   the two Jacobians (with the matching signs of `d`) are isomorphic over `ℚ`.
5. **(the partner)** If the only solutions at `(m, n)` are `t = 0, ∞`, then the only solutions at the partner
   `((m+n)/2, (m−n)/2)` (of square type) are `t = ±1`.

### Proof

*(1)* Each homogeneous factor is a unit times a form or its conjugate (display above; `q₊`: `quartic_p14` and the
factorisation in `GaussDescent.lean`; the linear ones are definitions). So the class of `Qh(u, v)` is `Φ_Q` of the
tuple, where `Φ_Q` multiplies the classes, or their conjugates, of the factors of `Q`, and a fixed unit; conjugation
acts on `K*/K*²`, so `Φ_Q` is a function of the tuple alone. Evaluating the same identity at `(0, 1)` and `(1, 0)`
gives `Φ_Q(τ0) = [Q(0)]`, `Φ_Q(τ∞) = [lc Q]`. `v⁴` is a square. For `δ4`: `F4 = 4k²(u² + v²)` is a square, so
`N(γ4) = u² + v²` is a square, odd because `u, v` are coprime; a common Gaussian prime of `γ4` and `γ̄4` divides
`2u, 2v`, hence is `1 + i`, which does not divide `γ4` (odd norm); so `γ4 = ε·β²` with `ε` a unit, `ε ∈ {1, i}` modulo
squares (`−1 = i²`). `β² = a² − b² + 2abi`: for `ε = 1`, `v = 2ab` is even; for `ε = i`, `u = −2ab` is even; `u, v`
are not both even. `γ4(0, 1) = i`, `γ4(1, 0) = 1`. ∎ (Depends on: the identities; nothing computed.)

*(2)* By (1), `dQ(s0) = Y0²` with `Y0 ∈ K` (for the sign: `−1 = i²`), so `P = (s0, Y0) ∈ C(K)`. `C` is defined over
`ℚ` and `(r, 0)` is a rational Weierstrass point, so `C ≅ E` over `ℚ` with `(r, 0) → O`, the hyperelliptic
involution becomes `P → −P`, and `s` is a function of `x` (`quartic_root_weierstrass` in Lean gives the model).
`P + σP` is fixed by `σ`, so it is in `E(ℚ)`, which is finite: `σP = T − P` with `T ∈ E(ℚ)_tors`. `t0 ∈ ℚ` gives
`σ(s0) = −s0`, so `s(T − P) = −s(P)`. If `T = O`: `s(−P) = s(P)`, so `s0 = −s0`, i.e. `s0 ∈ {0, ∞}`. If `T ≠ O` and
`P ∈ {O, T, −T}` then `s(P) ∈ {r, −r, s(T)}` is rational or `∞`, and `t0 = is0 ∈ ℚ` forces `s0 ∈ {0, ∞}` (`r ≠ 0` for
all six linear factors). Otherwise the chord formula applies: `x(T − P) = ((y + y_T)/(x − x_T))² − a2 − x − x_T`, and
with `y_T = 0`: `(g(x) + a2 + x + x_T)(x − x_T)² = f(x)`; multiply by `2rx + A` (non-zero: `s(T − P) = −s0` is
finite) and substitute `x = A/(s − r)`. `F_T` has rational coefficients because `T` is rational; `s0 = −it0`. ∎
(Depends on: (1); the standard facts that `E` is the Jacobian and that `σ` commutes with the group law. Only
**rational** torsion is needed, and no anti-invariant part: the chain's step 6 "`E⁽⁻¹⁾(ℚ)`" is replaced by the choice
of the sign of `d`, because `Y² = dQ` and `Y² = −dQ` are both curves over `ℚ` carrying the point. On the curves used
here all rational torsion has order 2, so `y_T = 0` always.)

*(3)* If `F_T ≡ 0` then `s(T − P) = −s(P)` for all `P`, so `P → T − P` is an automorphism of `C` lying over
`s → −s`; then `s → −s` permutes the branch points, the roots of `Q`. The roots are `±m/n` (`L1, L2`), `∓n/m`
(`L3, L4`), `±1` (`L5, L6`) and those of `q±`, exchanged with those of `q∓`; a product is stable only if it is made
of full pairs. ∎ (The scripts also assert `F_T ≠ 0` for every `T` used.)

*(4)* `α0(v, u) = i·ᾱ8(u, v)`, `α8(v, u) = i·ᾱ0(u, v)`, `γ4(v, u) = i·γ̄4`, `γL(v, u) = −i·γ̄L`, `γU(v, u) = i·γ̄U`
(direct expansion). So the norms are permuted and the tuple of `(v, u)` is a fixed bijection `Ψ` of the tuple of
`(u, v)`; `Ψ(τ∞) = τ0` because `(1, 0) → (0, 1)`. In the variable `s` the swap is `s → −1/s`, which sends the
factors as stated. ∎ (`NR_routes.py` checks the isomorphism of the two Jacobians for each route by `c4, c6`.)

*(5)* `partner_forms` / `partner_forms_half` (Lean): for `t ≠ 1` the five forms of the partner at
`(t + 1)/(t − 1)` are those of the ratio at `t` times non-zero rational squares; the partner relation is an
involution. A solution `t ≠ 1` of the square-type member gives the solution `τ = (t + 1)/(t − 1)` of `(m, n)`;
`τ = 0` gives `t = −1`, `τ = ∞` gives `t = 1`. ∎

## What must be checked for each ratio (the finite list)

(a) step 3 of the chain for the twice-square member, **with five classes**; (b) for case 0 a quartic `Q` and a sign
with `E = Jac(Y² = ±Q(0)·Q)` of rank 0; (c) the torsion of `E(ℚ)`; (d) `F_T` for each `T ≠ O`: no rational `t`;
(e) either the same for case `∞` with its own quartic, or part 4. Then part 5 for the partner.

## The hostile reading: what was looked for, and what was found

| question | outcome |
|---|---|
| A case in which neither quartic has a rational root? | No: every quartic of the family has a rational linear factor; and in case 0 the degenerate point `(0, Q(0))`, in case `∞` the point at infinity, is itself a rational point of `C`. |
| `E` against `E⁽⁻¹⁾`? | No gap: `d` and `−d` are the same class in `K`; the sign is chosen so that `E(ℚ)` itself is finite, and then only `P + σP` is used. The scripts try both signs and record the one used. |
| A missing unit class? | No gap in the lemma: `K*² ∩ ℚ* = ±ℚ*²` (2 is not a square in `K`), and `Φ_Q` is evaluated on the full classes, units included. **But see F1.** |
| The pairing of a ratio with its partner? | Both directions are in Lean, for `t ≠ 1`; `t = ±1` are degenerate at the square-type member. No gap. |
| Identity for a torsion point? | Excluded by part 3 for the quartics used (none is even); asserted by the script. |
| Special points of step 8? | All have `s0` rational or `∞`; written out in the proof of (2) (the chain has them in code only). |

**F1 (a real restriction, not a gap).** All three routes use a quartic with exactly one of `L5, L6`. Its class
involves the Gaussian class of `γ4` itself, not `N(γ4)`. The four-class implementations of step 3
(`tuple_descent.py`, the four-class half of `experiments/census/local_step_exhaustion`, Lean's `structTable`) do not carry it. So step 3 is
supported here only by the five-class programs (`gauss_descent.py`, `indep_class.py`, the five-class runs of
`experiments/census/local_step_exhaustion/local_bf.py` and of review z21), and the Lean class table cannot be used for these routes as it
stands. Part 1 shows that `δ4` is elementary (parity of `u`), so the case split itself needs no computation.

**F2 (the summary's wording is too weak in one place).** "Each case may use its own `d`" on one quartic is not
enough for a plain 2-descent. With the quartic of case 0 kept for case `∞`, PARI's bounds are: (991,263),
`L1L2L3L5`, `d = ∓991`: upper bound 0 only with `s = 2` (Cassels pairing); (809,409), `L1L3L4L5`, `d = 409`: upper
bound 0 only with `s = 2`; (719,161), `q₊L3L5`, `d = ±1438`: bounds 1 and 1, no summand of rank 0 at all (session
exploration, PARI `ellrank` effort 1, least bound over the 2-isogeny class). Each case must use its own **quartic**
(the mirror), or part 4. With that, one curve per ratio suffices, and it is the one the summary names.

**F3.** `T = O` returns `t = 0` **and** `t = ∞` (both degenerate); the summary says "only `t = 0`". No other
rational `t` is returned on any of the 4 routes run, in either case (8 runs of the last step).

**F4.** The lemma needs only `E(ℚ)_tors`; the chain's step 8 runs over `E(K)_tors` (a superset, harmless).

## What is not proved here

Step 3 itself (the local step) is taken from the repository: it was **not re-run** in this folder. The rank
statements are computations (`NINE_RATIOS.md`). The standard facts used in (2) are not formalised.
