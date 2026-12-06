Written by an AI model, not read by a person.

> Integrator's note (run 17, I17a): since run 16 the census counts (195,28) and (223,167) as closed (Lean, end to end: `LeanRank.NoMSS195Final.no_mss_195_28`, `no_mss_223_167`; the owner's decision of 29 November 2026, `docs/DECISIONS.md`): 425 listed, 418 closed, 7 open. `LEDGER.md`'s row "9 open" is now the row "7 open". Of the four ratios of this file, (195,28) and (223,167) are now counted closed and (440,279), (719,161) stay open. The text below is as delivered.
>
> Integrator's note (run 17, i17f): since run 17 the census also counts (991,263), (627,364), (719,161) and (440,279) as closed (Lean, end to end: `LeanRank.NoMSS991Census`, `LeanRank.NoMSS719Census`, the census's form `|b + d| : |h + f|`, both orders; X9's case split with the five-class local step; the owner's decision of 30 November 2026, `docs/DECISIONS.md` §2): 425 listed, 422 closed, 3 open. `LEDGER.md`'s row "7 open" is now the row "3 open". Three of the nine stay open: (609,200), (809,409), (861,620).
>
> Integrator's note (run 17, i17i): since the third decision of run 17, the same day (`docs/DECISIONS.md` §3), the census also counts (861,620), (609,200) and (809,409) as closed (Lean, end to end: `LeanRank.NoMSS861Final`, `LeanRank.NoMSS809Closed`, the census's form, both orders; the rank 0 of their curves by build agent K8's full 2-descents over `ℚ × ℚ(i)` and `ℚ × ℚ(√2)`): 425 listed, 425 closed, 0 open; none of the nine is open, and `LEDGER.md` has no row of open ratios.

# The local step as a finite specification for a Lean builder

28 November 2026 (UTC), agent `spec` (research round 10). A specification and a work plan. **Nothing here is
certified, nothing was built in Lean, no descent was run, and the census and its counts are unchanged.** The four
ratios stay open (`LEDGER.md`, tier B, row "9 open"). Sources: the nine sheets of `../nine_ratios_sheets/`,
`SECOND_DESCENT_CHAIN.md` step 3, `GAUSS_DESCENT.md` §§1–2, `LAST_PAIR.md` §§12, 14, `experiments/census/local_step_exhaustion/`,
`reviews/checks/z21/`, `scripts/census/second_descent/indep_class.py`, and the Lean files named below, all at `2bbb935`.
Numbers come from `local_step_sizes.txt` in this folder (a read-off; §4 says where each comes from).

Status words: "proved here" means an argument written out in this file step by step, by an AI model, read by nobody;
"in Lean" means a theorem of the repository's library as I read its statement (no build in this session);
"to be confirmed" marks a Mathlib name or fact quoted from memory (no copy of Mathlib was available here).

## 1. Which four ratios, and what "the local step" is

The sheets name the local step as the weakest link for **(195,28)** and **(440,279)** (their own step 3, computation
K1) and, inherited through the Lean partner map, for **(223,167)** (from (195,28)) and **(719,161)** (from
(440,279)). In every sheet it means step 3 of `SECOND_DESCENT_CHAIN.md`: "the local step of the five Gaussian
classes". On that point the sheets are not ambiguous. They are ambiguous, or differ from the task brief, in five
ways; each reading is specified below.

| | reading | where it comes from | used by the census argument? |
|---|---|---|---|
| R1 | **Five Gaussian classes, full statement**: of the `|D_0|·|D_8|·|D_4|·|D_L|·|D_U|` tuples only the two degenerate ones are realised at every prime `p ≤ 200` and every bad prime | chain step 3; sheets K1 | yes, as written; but only the *exclusion* half is used (§2.3) |
| R2 | **The reduced target**: for coprime `u, v` with the five norms squares, `α0·ᾱ8·N(γ4)` is a rational square times a square of `ℤ[i]` | `CERTIFICATE_LIST.md` item 7; sheets (195,28), (440,279) §4 | this is all that steps 4–10 of the chain use at these two ratios |
| R3 | **Four rational classes** `(d0, d8, dL, dU)` instead of five Gaussian ones | chain step 3, "the four rational classes suffice for the quartics"; `LAST_PAIR.md` §12; `tuple_descent.py`; Lean `exists_classes4` | sufficient for R2 (the class of `Q_b(s0)` is `2S·d0·d8`); needs larger primes in the committed runs (61 against 37 at (195,28)) |
| R4 | **Direct or inherited** for (223,167), (719,161): the sheets take the local step of the partner; the chain also has a direct local step at (223,167) (class 37241), and the data of a direct one at (719,161) (class 115759), which closes nothing there | `SHEET_223_167.md` §§2, 5; `indep_class.txt` | inherited: yes (sheets); direct at (223,167): yes (chain); direct at (719,161): no |
| R5 | **Local solubility of one quartic** `d·Y² = Q(s)`, the form the task brief describes (`y² = f(x)`, Hensel threshold on `f′` and `2y`, Hilbert symbol) | the brief | **no**: the census never tests a single quartic locally in this step; the step is on the five-fold (or four-fold) covering, which is finer. The quartic lemma is given in §3.5 because it is asked for, and it is the right tool for the 2-isogeny coverings of the rank step (sheet (195,28), K3), which the sheets class as certifiable now |

Two further points that the sheets leave open and a builder must fix: **integer points or `p`-adic points** (§2.2:
the statement about coprime integers needs no `ℤ_p`), and **which primes** ("every `p ≤ 200` and the bad primes" in
the scripts, 47 or 48 primes; only six or seven of them change the count, §4).

## 2. The statement to be certified

### 2.1 Objects (from `GAUSS_DESCENT.md` §1; `K = ℚ(i)`, `π = 1 + i`)

For coprime `m > n > 0`, `S = m² + n²`, and coprime integers `u, v`:

    α0 = mv + i·nu,  α8 = nv + i·mu,  γ4 = u + iv,  γL = (m+in)u − i(m−in)v,  γU = (m+in)u + i(m−in)v,

with conditions `N(α0), N(α8), 2S·N(γ4), 2N(γL), 2N(γU)` squares of integers ("the five norms are squares").
Each value is `δ_j·β_j²` with `δ_j` squarefree in `ℤ[i]`, and `δ_j ∈ D_j`:
`D_0 = D_8 = {iᵃ·d : d | odd part of mn, squarefree}`, `D_4 = {iᵃ·πᵇ}` (`b ≡ 1 + v₂(S) mod 2`; no other prime when
`S` is a square or twice a square), `D_L = D_U = {iᵃ·π·d : d | odd part of m² − n², squarefree}`, `a ∈ {0, 1}`.
In Lean: `alpha0_mem_D0`, `alpha8_mem_D8`, `gammaL_mem_DL`, `gammaU_mem_DU`, `gamma4_D` (`GaussValuation.lean`),
with three one-line steps still by hand (the unit class; `δ4`; the compositions; chain step 2).

Four-class variant (R3): `P0 = (mv, nu)`, `P8 = (nv, mu)`, `PL = ((m+n)(u−v), (m−n)(u+v))`,
`PU = ((m−n)(u−v), (m+n)(u+v))`, and positive squarefree integers `d0, d8, dL, dU` with `d_j·P_j` a Gaussian square
(`GSqP`), supported on the primes of `2mn`, resp. `2(m+n)(m−n)`, that are 2 or `≡ ±1 mod 8`. In Lean, complete:
`exists_classes4` (`CoverDescent.lean`).

### 2.2 The local condition at a prime, in three equivalent forms

For a tuple `τ = (δ_0, δ_8, δ_4, δ_L, δ_U)` and a rational prime `p`:

- **(covering)** Let `C_τ` be the curve over `ℚ` cut out in the variables `(u, v; x_j, y_j)_{j}` by the ten
  quadrics "real and imaginary part of `ℓ_j(u, v) = δ_j·(x_j + i·y_j)²`", `j ∈ {0, 8, 4, L, U}` (an intersection of
  quadrics; the 2-covering of the conic bundle of the five forms belonging to `τ`; `GAUSS_DESCENT.md` calls the
  whole a two-cover descent in the sense of Bruin–Stoll). `τ` is *locally excluded at `p`* if `C_τ` has no
  `ℚ_p`-point with `(u, v)` primitive in `ℤ_p²` and every `ℓ_j(u, v) ≠ 0`.
- **(local image)** Equivalently: `(cl_w(δ_j))_{j, w | p}` is not in the image of
  `{(u, v) ∈ ℤ_p² primitive, ℓ_j(u, v) ≠ 0} → ∏_j ∏_{w | p} K_w*/K_w*²`, `(u, v) ↦ (cl_w ℓ_j(u, v))`.
  (`w` runs over the places of `K` above `p`: one for `p = 2` and `p ≡ 3 mod 4`, two for `p ≡ 1 mod 4`.)
- **(integers; the form a kernel can check)** There are **no** integers `u, v`, not both divisible by `p`, and
  Gaussian integers `β_j`, with `ℓ_j(u, v) ≡ δ_j·β_j² (mod p^N)` for all `j`. This is a statement about residues
  modulo `p^N` only; it implies the other two for every `N` (§3.1) (for `δ_j` squarefree at `p`, as every element of the `D_j` is: then `β_j` is integral), and it is all the argument needs.

The norm conditions are not imposed separately: they are built into the sets `D_j`.

### 2.3 The statement, per reading

- **R1 (as the chain states it).** For the ratio `m : n`: every `τ ∈ D_0 × D_8 × D_4 × D_L × D_U` other than the two
  tuples of the degenerate solutions is locally excluded at some prime of a named finite set. *Only this half is
  used.* The other half ("the two degenerate tuples survive every prime") is true for a trivial reason (they come
  from the integer points `(1, ±1)` or `(0, 1), (1, 0)`), and "exactly the local image" (exactness of each prime's
  allowed set, which `local_bf.py` argues) is not needed at all.
- **R2 (what steps 4–10 use at (195,28), (440,279)).** For coprime integers `u, v` at which the five norms are
  squares: the class of `α0·ᾱ8·N(γ4)` in `K*/K*²` is trivial (the sheets' wording: it is "a rational square times
  a square of `ℤ[i]`"). Since `N(γ4) ∈ 2S·ℚ*²`, this is: the class of `δ_0·δ̄_8` equals the class of `2S`. With R3's
  classes: `2S·d0·d8` is a rational square (at both surviving tuples of (195,28) it is `4·197²`, of (440,279)
  `4·521²`; arithmetic on the survivors printed in `local_bf_four.txt`).
- **R3 (four classes).** For coprime `u, v` with the four norms `N(P0), N(P8), N(PL), N(PU)` squares and
  `(d0, d8, dL, dU)` as in `exists_classes4`: `(d0, d8, dL, dU)` is one of the tuples left by a named list of lines
  `(p, k)`. The Lean checker for one line exists (`recs4`, `line4`, `exists_foldl_line4`); the terminal theorem for a
  ratio with a degenerate solution ("the tuple lies in the boxes that are left") does not, and is one page.

### 2.4 The four ratios (from `indep_class.txt`, `local_bf_five.txt`, `local_bf_four.txt`)

| ratio | `S` | `|D_j|` (five) | tuples | surviving tuples (five classes) | class used | primes where the count changes (five) | (four) |
|---|---|---|---|---|---|---|---|
| (195,28) | `197²` | 32, 32, 2, 8, 8 | 131,072 | `(1, i, 1+i, −167+167i, 223+223i)`, `(1, i, −1+i, 223+223i, −167+167i)` | `L1L3L5L6`: 1 | 2, 3, 5, 7, 17, 37 | 2, 3, 5, 7, 17, 37, 61 |
| (223,167) | `2·197²` | 8, 8, 2, 32, 32 | 131,072 | `(223, 167, i, 1+i, 1+i)`, `(167i, 223i, 1, 1+i, 1+i)` | `L1L3L5L6`: 37241 (direct route only) | 2, 3, 5, 7, 17, 37 | 2, 3, 5, 7, 17, 37, 61 |
| (440,279) | `521²` | 32, 32, 2, 16, 16 | 524,288 | `(i, 1, 1+i, −161+161i, 719+719i)`, `(i, 1, −1+i, 719+719i, −161+161i)` | `L1L3L5L6`: 1 | 2, 3, 5, 7, 13, 17, 41 | 2, 3, 5, 7, 13, 17, 31, 37, 41 |
| (719,161) | `2·521²` | 16, 16, 2, 32, 32 | 524,288 | `(719, 161, i, −1+i, −1+i)`, `(161i, 719i, 1, −1+i, −1+i)` | none closes; inherited from (440,279) | 2, 3, 5, 7, 13, 17, 41 | 2, 3, 5, 7, 13, 17, 31, 37, 41 |

In the four-class system of `local_bf.py` the sets have 32, 32, 8, 8 elements (65,536 tuples) at (195,28) and
32, 32, 16, 16 (262,144) at (440,279); the Lean lists `candA`, `candB` are smaller (4 and 8, resp. 4 and 16:
1,024 and 4,096 tuples), because `exists_classes4` keeps only the primes 2 and `≡ ±1 mod 8` (the step
`mod_eight_of_dv`, Theorem E of `CLASS.md`).

"At which prime is which tuple excluded" is **not available** in the committed files: they record the count after
each prime, not a prime per tuple. A generator has to produce that assignment.

## 3. The finite data, and the lemmas that make a finite check sufficient

Notation: `p` a rational prime, `N ≥ 1`, `M = p^N`; `e_w = v_w(2)` (0 at odd places, 2 at `π`); a pair `(u, v)` is
primitive modulo `M` if `p` does not divide both.

### 3.1 Lemma A (reduction; exclusion needs no Hensel). *Proved here; depends on nothing.*

*Hypotheses:* `u, v ∈ ℤ` coprime; `δ_j, β_j ∈ ℤ[i]` with `ℓ_j(u, v) = δ_j·β_j²` for `j ∈ J`; `M ≥ 1`.
*Conclusion:* the residues `(u mod M, v mod M)` are primitive modulo every prime `p | M`, and
`ℓ_j(u mod M, v mod M) ≡ δ_j·β_j² (mod M)`.
*Proof.* `ℓ_j` has coefficients in `ℤ[i]`, so congruent arguments give congruent values; coprime integers are not
both divisible by `p`. ∎
*Consequence.* If no primitive pair of residues modulo `p^N` admits residues `β_j` with all the congruences, no
solution has the tuple `(δ_j)`. This is true for **every** `N`; a larger `N` only excludes more. The same holds over
`ℤ_p` (reduce a `ℤ_p`-point modulo `p^N`), which gives the "covering" and "local image" forms of §2.2.
The Lean pattern exists: `gOk_of_GSqP`, `exists_rec4`, `not_gsq_of_kills` (`CoverDescent.lean`).

### 3.2 Lemma B (normal form for primitive pairs). *Proved here; depends on Lemma C for the list `R`, or on a finite check per modulus.*

*Hypotheses:* `M = p^N`; `R ⊂ ℤ` a set of units modulo `p` such that every unit modulo `M` is `r·μ²` modulo `M` with
`r ∈ R` (`R = {1, g}`, `g` a non-residue, for odd `p`; `R = {1, 3, 5, 7}` for `p = 2`, `N ≥ 3`).
*Conclusion:* every primitive pair modulo `M` is `r·μ²·(t, 1)` (`t` modulo `M`) or `r·μ²·(1, w)` (`w ≡ 0 mod p`), and
`ℓ_j(u, v) ≡ δ_j β_j²` holds for it if and only if `r·ℓ_j(t, 1) ≡ δ_j (β_j/μ)²`, resp. with `(1, w)`.
*Proof.* One of `u, v` is a unit modulo `p`; divide by it and write the unit as `rμ²`; `ℓ_j` is linear. ∎
So the check runs over `(p^N + p^{N−1})·|R|` pairs instead of `p^{2N} − p^{2N−2}`.
**The factor `|R|` cannot be dropped**: each class changes by `λ` under `(u, v) ↦ λ(u, v)` (the "scaling by units" of
`LAST_PAIR.md` §12; `local_bf_mutation.txt`: without it the allowed set is too small at 46 of 76 cases tried, which
is the unsound direction). It can be dropped for a *product of an even number of forms* (the eight-product class of
`kills`, where the scaling is a fourth power: `Q_scale`), which is why the existing `kills` enumerates `P¹` only and
`recs4` enumerates all `M²` pairs.
The hypothesis on `R` is, for a fixed `M`, a finite statement (`∀ λ < M, p ∤ λ → ∃ r ∈ R, ∃ μ < M, λ ≡ rμ² mod M`);
the repository proves finite statements of the same kind about units by `decide` (`inv25`, `inv64`: inverses
modulo 25 and 64). No theory is needed for it.

### 3.3 Lemma C (Hensel for squares; the bound `N > v + 2e`). *Proved here from Hensel's lemma; standard.*

Let `O` be `ℤ_p` (`p` odd or 2), or the ring of integers of `ℚ_p(i)` for `p ≡ 3 mod 4`, or `ℤ_2[i]`; `ϖ` a
uniformizer, `e = v_ϖ(2)` (0; or 1 for `ℤ_2`; or 2 for `ℤ_2[i]`).

*Hypotheses:* `a ∈ O`, `y0 ∈ O`, `M ≥ 1` with `y0² ≡ a (mod ϖ^M)` and `M > 2·v(2·y0) = 2v(y0) + 2e`.
*Conclusion:* there is `y ∈ O` with `y² = a` and `y ≡ y0 (mod ϖ^{M − v(2y0)})`.
*Proof.* Hensel's lemma for `g(Y) = Y² − a` at `y0`: `v(g(y0)) ≥ M > 2·v(g′(y0)) = 2·v(2y0)`. ∎

*Corollary C1 (the class is read off a residue).* If `a, a′ ∈ O`, `a ≠ 0`, and `a′ ≡ a (mod ϖ^M)` with
`M > v(a) + 2e`, then `a′/a` is a square in `O` (apply the lemma to `a′/a ≡ 1 mod ϖ^{2e+1}` at `y0 = 1`), so `a` and
`a′` have the same class. Instances, as the repository states them: a unit of `ℤ_p`, `p` odd, that is a square
modulo `p` is a square; an odd integer `≡ 1 mod 8` is a square in `ℤ_2`; a unit of `ℤ_2[i]` that is `≡ 1 mod π⁵` is
a square (`GAUSS_DESCENT.md` §2). So the class of `ℓ_j(u, v)` at `w` is determined by `(u, v)` modulo `p^N` as soon as
`v_w(ℓ_j(u, v)) < N` (odd `p`), resp. `v_π(ℓ_j(u, v)) + 5 ≤ 2N` (`p = 2`; `p^N = π^{2N}` up to a unit).

*Corollary C2 (the `sq` lemma of `local_bf.py`).* For `O` unramified, `p` odd: `x` is a square modulo `p^N` iff
`x ≡ 0`, or `x` is a unit that is a square modulo `p`, or `N ≥ 2`, `p² | x` and `x/p²` is a square modulo `p^{N−2}`.
(This lets a checker replace a table of squares modulo `p^N` by a table modulo `p`, or by Euler's criterion.)

**None of Lemma C is needed for soundness of an exclusion** (Lemma A). It is needed (i) for Lemma B's list `R`
if one does not check it by `decide`; (ii) to state results over `ℤ_p`; (iii) for C2, i.e. to keep tables small at
`37²` and `13³`; (iv) for exactness (§3.4).

### 3.4 Lemma D (when the finite check is also complete; not used by the argument). *Quoted from `local_bf.py`'s docstring and review z21; not re-derived here.*

For primitive `(u, v) ∈ ℤ_p²`: `v_w(ℓ(u, v)) ≤ v_w(R_ℓ) − v_w(content ℓ)` at `p = 2` and at inert `p`, where `R_ℓ` is the
resultant of `ℓ` and `ℓ̄` (`2mn`, `2mn`, `2`, `2(m² − n²)`, `2(m² − n²)` up to units; Lean: `support_*`). With
C1 this gives exponents at which each prime's allowed set is exactly the local image:
`N₂ = max(4, ⌈(w_max + 5)/2⌉)`; `N_p = max_j v_p(R_j) + 1` for inert `p`; `N_p = c_p + 1` for split `p`, `c_p` the
largest valuation of a resultant of two of the ten linear forms over `ℤ_p` (on the one residue disc that holds a
zero of a component, that component takes every class, and the test passes every class). These are the exponents
of §4. A builder does **not** need this lemma: it only says that no smaller certificate is being missed.

### 3.5 Lemma Q (one quartic `y² = f(x)`; asked for by the brief; reading R5). *Proved here; depends on Hensel's lemma and on `Res(f, f′) ∈ (f, f′)`.*

Let `p` be a prime, `e = v_p(2)`, `f ∈ ℤ_p[x]` of degree at most 4 with `ρ := v_p(Res(f, f′)) < ∞` (`f` squarefree;
no assumption of good reduction, and `f` may be non-primitive).

- **Q1 (lift in `y`).** If `x0, y0 ∈ ℤ_p`, `y0² ≡ f(x0) (mod p^N)` and `N > 2·v_p(2y0)`, there is `y ∈ ℤ_p` with
  `y² = f(x0)`. (Lemma C with `a = f(x0)`.)
- **Q2 (lift in `x`).** If `y0² ≡ f(x0) (mod p^N)` and `N > 2·v_p(f′(x0))`, there is `x ∈ ℤ_p`,
  `x ≡ x0 (mod p^{N − v(f′(x0))})`, with `f(x) = y0²`. (Hensel for `g(X) = f(X) − y0²`.)
- **Q3 (the bound).** Let `N₀ = max(2ρ, ρ + 2e) + 1`. Then `y² = f(x)` has a solution with `x, y ∈ ℤ_p` **if and only
  if** `y² ≡ f(x) (mod p^{N₀})` has a solution in residues.
  *Proof.* "Only if" is reduction. "If": there are `A, B ∈ ℤ_p[x]` with `A·f + B·f′ = Res(f, f′)` (the resultant lies
  in the ideal generated by the two polynomials), so `min(v(f(x0)), v(f′(x0))) ≤ ρ`. Case 1, `v(f′(x0)) ≤ ρ`:
  `N₀ > 2ρ ≥ 2v(f′(x0))`, apply Q2. Case 2, `v(f(x0)) ≤ ρ < N₀`: then `v(y0²) = v(f(x0))`, so `2v(y0) ≤ ρ` and
  `N₀ > ρ + 2e ≥ 2v(2y0)`, apply Q1. ∎
- **Q4 (points with `x ∉ ℤ_p`, and infinity).** Put `x = 1/z`, `y = w/z²`: `w² = f*(z) := z⁴f(1/z)`. Points with
  `v_p(x) < 0` are the solutions with `z ∈ pℤ_p`, `z ≠ 0`; apply Q1–Q3 to `f*` with `z0 ≡ 0 (mod p)` and
  `ρ* = v_p(Res(f*, f*′))`. The points at infinity are `z = 0`: they exist over `ℚ_p` iff the coefficient of `x⁴` is
  a non-zero square in `ℚ_p` (a square-class test: Lemma C), and they are singular on the projective closure in
  `ℙ²` but smooth on the model in weighted projective space, where Q1 at `z0 = 0` applies.
- **`p = 2`.** Nothing changes except `e = 1`: Q1 needs `N ≥ 2v(y0) + 3` (for odd `y0`: modulo 8).
- **Insolubility needs none of this**: if `y² ≡ f(x)` has no solution modulo `p^N` for some `N` (and the same for
  `f*` on `z ≡ 0`, and the leading coefficient is not a square), there is no `ℚ_p`-point. Q3 only says that
  `N = N₀` always decides.
- **Size.** `p^{N₀}` residues `x0` in the worst case; the usual refinement (test `x0` modulo `p`, lift only where
  both `v(f)` and `v(f′)` are positive) visits far fewer. A certificate of solubility is one pair `(x0, y0)` with
  one of the two inequalities; a certificate of insolubility is the exhaustive check.

The versions of this lemma in the literature (Birch–Swinnerton-Dyer, *Notes on elliptic curves I*, J. reine angew.
Math. 212 (1963), Lemmas 6 and 7, with finer case distinctions at 2; Cremona, *Algorithms for modular elliptic
curves*, §3.6: both citations from memory) were **not opened** in this session; the statement above is a coarse
form, proved here, and may be weaker than theirs.

**Where Lemma Q applies in the repository.** Not in the local step of the chain (R1–R4), whose conditions are
"a linear form over `ℤ_p` or `O_w` lies in a given square class", simultaneously for five forms: the degree-one
case, for which C1 is the whole content. It applies to the homogeneous spaces `d·w² = d² + a·d·z² + b·z⁴` of the
2-isogeny descent in the rank step of (195,28) (`indep_rank.txt`: each excluded class has a named place), which the
existing `RankZeroGen` format already covers in the three-quadric form (`excludedAt`).

## 4. The size of the finite check (from `local_step_sizes.txt`)

Where the numbers come from: the primes where the count changes, and the counts, are copied from
`experiments/census/local_step_exhaustion/local_bf_five.txt`, `local_bf_four.txt` (they agree with `indep_class.txt` for five classes); `N`
is what `local_bf.exponent` returns (the exactness exponents of §3.4; asserted equal to the committed ones where
those are printed); "evaluations" is `(p^N + p^{N−1})·|R|`; `|W_p|` (the number of local class tuples realised) is
copied from review z21's `my_five.txt`, `my_four.txt`, which print it for `p ≤ 29` only.

**Five classes.**

| ratio | primes and exponents `p^N` at the changes | evaluations per prime | total | `|W_p|` |
|---|---|---|---|---|
| (195,28) | `2⁶, 3², 5², 7², 17, 37²` | 384, 24, 60, 112, 36, 2812 | 3,428 | 56, 5, 88, 6, 94, not available (37) |
| (223,167) | `2⁷, 3², 5², 7², 17, 37²` | 768, 24, 60, 112, 36, 2812 | 3,812 | 56, 5, 88, 6, 94, not available (37) |
| (440,279) | `2⁷, 3³, 5², 7², 13³, 17, 41` | 768, 72, 60, 112, 4732, 36, 84 | 5,864 | 64, 6, 88, 6, 104, 94, not available (41) |
| (719,161) | `2⁸, 3³, 5², 7², 13³, 17, 41` | 1536, 72, 60, 112, 4732, 36, 84 | 6,632 | 64, 6, 88, 6, 104, 94, not available (41) |

**Four classes** (the exponents at the primes above are the same, except `2⁸` at (223,167) and `2⁹` at
(719,161)): totals 3,552 / 4,704 / 7,924 / 10,228 evaluations; further primes where the count changes: 61 (`N = 1`)
at (195,28), (223,167), and `31²`, 37 (`N = 1`) at (440,279), (719,161).

Other sizes:

- The committed runs use **47 primes** (195,28), (223,167) and **48 primes** (440,279), (719,161): every `p ≤ 200`
  and the bad primes; about `1.6·10⁷`, resp. `2.8·10⁸` evaluations in all, dominated by `197³`, resp. `521³`, which lie
  beyond the last change. A certificate needs only the primes where a tuple is excluded: at most the six or seven
  (or seven or nine) above.
- Without the normal form of Lemma B the enumeration is over primitive pairs: `1.9·10⁶` at `37²`, `4.8·10⁶` at `13³`.
- Local class tuples per prime: `16⁵` at 2 and at split primes, `4⁵` at inert primes (five classes).
- **Not available** in the files: the smallest exponent at each prime that still excludes what is needed (the
  exponents above are those for exactness; exclusion may need less, e.g. whether `37¹` or `13²` suffices (at (195,28), five
  classes, `37¹` and `N = 1` at every odd prime, with `2³`, suffice: review z43)); a prime
  per excluded tuple; `|W_p|` at 31, 37, 41, 61; whether a smaller set of primes suffices for the reduced target R2 (yes: `8` and `25` at (195,28), `8` and `13` at (440,279), four classes in
  Lean's candidate lists: review z43);
  whether the Lean lines of `recs4` at the moduli that have masks reduce the boxes of these ratios to the
  degenerate ones.

## 5. Lean and Mathlib: what exists, what is missing

**In the repository's Lean library (read, not built here).**

- The sets `D_j`: `support_*` (`GaussDescent.lean`), `alpha0_mem_D0`, …, `gamma4_D`, `forms_of_fullSquares`
  (`GaussValuation.lean`); three one-line steps by hand. For four classes: `exists_classes4`, complete.
- The pattern of Lemma A with masks: `sMask`, `gMask`, `gOk_of_GSqP`, `recs4`, `exists_rec4`, `line4`,
  `exists_foldl_line4`, `entryOk4`, `no_point_of_entry4`; Euler's criterion in both residue fields above an odd
  prime, without masks: `eul`, `killsE`, `not_gsq_of_killsE` (for one class `d` and the eight products).
- Normal forms and unit scalings checked by `decide`: `inv25`, `inv64`, `exists_norm5`, `exists_norm2`, `Q_scale`.
- Hensel for squares over the integers, no `ℤ_p`: `exists_sq_modEq_pow` (a unit square modulo an odd `p` is a
  square modulo every power), `sq_lift`, `gsqM_lift_split`, `gsqM_lift_inert` (`ClassLocal.lean`, `ClassHensel.lean`);
  the step to `ℤ_p` by compactness: `padic_sq_of_forall`, `padic_gsq_of_forall` (`ClassPadic.lean`). All of these are
  for *lower* bounds (a class is realised) of the eight-product class; the local step needs *upper* bounds for
  separate classes, which by Lemma A need none of them.
- The identities that turn classes into the class of the quartic: (`quartic_b`,
  `coords_quartic_b`: `SecondDescentIdentities.lean`; `quartic_b_degenerate`: `GaussDescent.lean`).
- Nothing at the prime 2 beyond checks modulo 64 (`law16Check`), and nothing for `ℤ_2[i]`.

**In Mathlib, I believe (every item to be confirmed against the pinned Mathlib; quoted from memory).**

- `ℚ_[p]`, `ℤ_[p]` (`Padic`, `PadicInt`), their norm and valuation, `PadicInt.toZModPow`,
  `PadicInt.norm_int_le_pow_iff_dvd` (the last two are used by `ClassPadic.lean`, so they exist at the repository's pin);
  compactness of `ℤ_[p]` (used there too).
- Hensel's lemma for a polynomial over `ℤ_[p]`: `hensels_lemma` (`Mathlib/NumberTheory/Padics/Hensel.lean`), with the
  hypothesis `‖F(a)‖ < ‖F′(a)‖²`, which is the form Lemmas C, Q1, Q2 use. To be confirmed: name, exact conclusion.
- `HenselianLocalRing` and an instance for adically complete rings. To be confirmed.
- `ZMod.euler_criterion` (used by the repository), `legendreSym`, quadratic reciprocity, `ZMod.exists_sq_eq_neg_one_iff`.
- `GaussianInt` as a Euclidean domain and the splitting of rational primes in it (used by `GaussValuation.lean`).
- Resultants: `Polynomial.resultant` exists in recent Mathlib, to be confirmed; whether "the resultant lies in the
  ideal `(f, f′)`" is there, I do not know.

**Missing, to my knowledge (to be confirmed by a search of Mathlib).**

- Square classes of `ℚ_p` (`ℚ_p*/ℚ_p*²` of order 4 or 8, representatives), and of `ℚ_p(i)`.
- The Hilbert symbol and its product formula. Not needed for the certificate proposed here; it would be needed to
  state the local images as the solutions of symbol equations (`CLASS.md`, Theorem C′) or for Fisher's `Θ₄`.
- Local solubility of `y² = f(x)` (or of an intersection of quadrics) decided from data modulo `p^N` (Lemma Q3).
- Unramified and ramified quadratic extensions of `ℚ_p` as concrete rings with square-class lemmas (`ℤ_2[i]`: a unit
  `≡ 1 mod π⁵` is a square).
- 2-coverings, Selmer sets, two-cover descent as theory. (`REFERENCES.md` records M. Stoll's Lean `EllipticCurves`
  with 2-Selmer groups of elliptic curves, README only, code not audited; it is not what this step needs.)

**Consequence.** For the statements of §2.3 in the integer form, *no new theory is needed*: only a checker and its
soundness proof, on the pattern of `recs4`/`killsE`. New theory is needed only to phrase the result over `ℤ_p`, or
to prove exactness.

## 6. Proposed certificate formats

Conventions of the repository (from its Lean files and from notes on kernel certificates kept outside the repository):
`decide +kernel` only, no `native_decide`; masks as hexadecimal `ℕ`, each proved equal to its definition in its own
theorem; chunks with `set_option Elab.async false`; an untrusted Python generator re-run in CI; a file of forged
certificates that must fail; `#print axioms` on every theorem. The owner's notes give about 85 µs per
list-recursion step and say that two-dimensional masks worked at modulus 128 and ran out of memory at 241
(not measured here). All sizes below are estimates unless marked.

### Format A: four classes, with the checker that exists (cheapest; feasibility unknown)

- *File lists:* per ratio `(m, n, ps, lines)` exactly as an entry of `table4`: the primes of `2mn(m−n)(m+n)` and lines
  `(p, k)`; plus the list of boxes expected after the fold (two boxes, or a short list).
- *Kernel checks:* `ps` are primes covering `2mn(m−n)(m+n)`; `foldl line4` from the box `candA × candA × candB × candB`
  equals the expected list (`decide +kernel`); every `(d0, d8)` in the expected boxes has `2S·d0·d8` a square
  (`decide`).
- *New Lean:* (i) a terminal theorem from `exists_foldl_line4`: under the hypotheses of `no_point_of_entry4`, the
  tuple of `exists_classes4` is in a box of the fold (one page; the present theorem only handles the empty fold);
  (ii) the bridge "`GSqP d0 P0`, `GSqP d8 P8`, `2S·N(γ4)` a square ⟹ `2S·d0·d8·v⁴Q_b(s0)` is a Gaussian square"
  from `coords_quartic_b` and `GSq.mul`, `GSq.conj`.
- *Size:* a few hundred bytes per ratio; `masks` has 5, 8, 13, 17,
  25, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113; 64 has `sq64`, `gs64` but is not in `masks` (a line `(2, 6)` is
  skipped).
- *Not an obstacle* (review z43, a Python twin of `line4`): lines `(2,3),(5,2)` at (195,28) and `(2,3),(13,1)` at
  (440,279) leave only boxes with `2S·d0·d8` a square; `(2,3),(17,1),(5,2)` at (223,167) and `(2,3),(5,1),(13,1),(17,1)`
  at (719,161) give the classes 37241, 115759; `z43/LEAN_TARGETS_LOCAL_STEP.md` (committed as
  `reviews/checks/z43/LEAN_TARGETS_LOCAL_STEP.md`). (`recs4` enumerates all `M²` pairs and needs `gMask M`, so
  `M` is limited to about 128.)

### Format B: a new checker in normal form (for four or five classes; the general solution)

- *File lists*, per ratio: the candidate sets; for each line `(p, N)`: the list `R` of unit representatives, a square
  root of `−1` modulo `p^N` when `p ≡ 1 mod 4`, a non-residue, and the set `W_p` of local class tuples realised
  (bit mask or list; `|W_p| ≤ 104` in the cases recorded); for each excluded tuple nothing (the checker computes its
  local class tuple and looks it up), or, to keep the kernel work linear, the index of the line that excludes it.
- *Kernel checks:* (a) `R` is complete for `p^N` (Lemma B's hypothesis; `decide`, or Euler's criterion for odd `p`);
  (b) for every point of `P¹(ℤ/p^N)` and every `r ∈ R`, the local class tuple of `(r·ℓ_j)` is in `W_p`, where "the
  class of `x` is `c`" is a residue test (`x·c⁻¹` a square modulo `p^N`, by C2 or a table modulo `p`) and a value
  whose class is not determined modulo `p^N` is accepted for every class; (c) for every candidate tuple outside the
  expected survivors, its local class tuple at its line is not in `W_p`.
- *Soundness theorem:* Lemma A, Lemma B, the definition of the residue test, and either the residue test on the global `δ` or a
  kernel-checked witness `δ ≡ ρ·s² (mod p^N)` for its local representative `ρ` (without one of them the lookup by local
  class needs Lemma C) (a true `δβ²` passes the test for the class of `δ`: one direction only).
- *Work (estimates from §4, not measured):* (b) 3,428 to 10,228 evaluations per ratio, each with 4 or 5 forms and up
  to 16 class tests; (c) 131,072 or 524,288 tuples (five Gaussian classes), or 65,536 / 262,144 (four classes as in
  `local_bf.py`), or 1,024 / 4,096 (four classes with Lean's Theorem E), each a table lookup at one line. With the
  owner's figure of 85 µs per step this is seconds to a few minutes per ratio for the small candidate sets and of
  the order of `10⁶`–`10⁷` steps for the five-class sets, to be chunked. File size: a few kB (the sets `W_p`), plus
  the tuple-to-line map if stored (up to 524,288 small integers; avoidable by storing, per line, a product
  structure of the excluded set).
- *New Lean:* the checker and its soundness (the size of `recs4` plus `killsE`, a few hundred lines); for five
  classes, also the three hand steps of chain step 2 and the passage from `GaussianInt` statements to coordinates.

### What the certificate proves, and what it does not

It proves the exclusion half of §2.3 for integers. It does not prove that the two surviving tuples are the only
solutions' *points* (that is steps 4–10 of the chain), nor exactness of the local images, nor anything over `ℤ_p`.

## 7. Work plan: the theorems, in order

Shared (any reading):

1. `prim_reduce`: coprime integers are primitive modulo every prime power; a linear form over `ℤ[i]` commutes with
   reduction (Lemma A; exists in coordinates as `P_congr`, `nrm_congr`).
2. `unit_reps p N R`: every unit modulo `p^N` is `r·μ²` with `r ∈ R` (Lemma B's hypothesis; `decide` per modulus).
3. `normal_form`: a primitive pair modulo `p^N` is `rμ²(t, 1)` or `rμ²(1, w)`, `p | w`, and scaling by `μ²` preserves
   "is `d` times a Gaussian square modulo `p^N`" (Lemma B).

Route A (four classes, existing checker):

4. `class4_mem_fold`: under the hypotheses of `no_point_of_entry4` without the emptiness, the tuple of
   `exists_classes4` lies in a box of `cs.foldl (line4 …)` (from `exists_foldl_line4`).
5. `quartic_b_class4`: `GSqP d0 P0`, `GSqP d8 P8` and `2S·N(γ4) = s²` give
   `GSqP (2S·d0·d8) (coordinates of v⁴·Q_b(s0))` (from `coords_quartic_b`).
6. Per ratio: the fold equals an explicit list (`decide +kernel`), and `2S·d0·d8` is a square on it; hence R2 for
   (195,28), (440,279).

Route B (new checker):

7. `classTest_sound`: if `x = δ·β²` in `ℤ[i]` then `x mod p^N` passes the residue test for the local class of `δ`
   at each place above `p` (per kind of prime: split with a root of `−1`, inert, and 2).
8. `allowed_sound`: if check (b) holds for `W_p`, then for every coprime `u, v` and every `δ_j` with
   `ℓ_j(u, v) = δ_j β_j²`, the local class tuple of `(δ_j)` at `p` is in `W_p` (from 1, 3, 7).
9. `excluded_of_cert`: if check (c) holds, a candidate tuple outside the listed survivors is not the tuple of a
   solution.
10. Five classes only: `tuple_mem_D`: at a solution the tuple `(δ_j)` is in `∏ D_j` up to squares of units (Lean's
    `*_mem_D*` and the three hand steps, to be written).
11. Per ratio: `local_step_m_n`: for coprime `u, v` with the five norms squares, the tuple is one of the two listed;
    corollary R2.

Optional (only for `ℤ_p` statements or exactness; not on the critical path):

12. `sq_of_modEq` (Lemma C over `ℤ_[p]`, from Mathlib's Hensel) and its instances at 8 and at `π⁵`.
13. `class_const_on_disc` (Corollary C1) and the valuation bounds of Lemma D; then "the allowed set is the local
    image".
14. `quartic_local_soluble_iff` (Lemma Q3) with Q4, for the rank-step coverings.

Partner steps, already listed in `CERTIFICATE_LIST.md` item 3: `FullSquares 223 167 t → t = 0 ∨ FullSquares 195 28 …`,
`FullSquares 719 161 t → t = 0 ∨ FullSquares 440 279 …`; with them, 6 or 11 at (195,28), (440,279) serve all four.

## 8. What was not done

No Lean was written or built; no kernel timing. No descent or local computation was run (`local_step_sizes.py`
only parses committed outputs and calls `local_bf.exponent`). Format A's feasibility at small moduli was not
tested. Mathlib was not consulted (no copy here): every Mathlib name above is from memory or from its use in the
repository. Birch–Swinnerton-Dyer's and Cremona's lemmas for quartics were not opened. The proofs of Lemmas A, B,
C, Q are short and were written here by an AI model; nobody has read them. `reviews/review_z21.md` and
`LAST_PAIR.md` §§12, 14 were read only through the notes and docstrings that summarise them.
