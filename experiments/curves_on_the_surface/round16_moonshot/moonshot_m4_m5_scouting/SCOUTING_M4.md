# M4 (scouting): descent on the `(ℤ/2)^k` torsors, uniformly on the exceptional locus

Written by an AI model, not read by a person. Sub-agent `m45`, round 16, 29–30 November 2026. Tier D (experiment)
with one written argument (M4-H; tier C at best, read by nobody). No census count changes, no existing file edited,
nothing sent or published. No novelty or priority is claimed. Status words: **proved given X** = written out here,
depending on the named statements X of other folders (not re-derived); **computed** = output of the scripts here;
**tested on N** = experiment on N distinct cases; **heuristic**; **obstacle**; **not done**.

**Kill test of the lane: FAILED as a theorem target.** The uniform claim in its strict form is false if Schinzel's
Hypothesis H holds (M4-H), by the mechanism of LG-H; so it cannot be proved by any local argument without disproving
H. On the data it holds without exception (M4-D). What survives is listed in §5.

Notation: `AGENT_RULES.md`. Tuples `(d0, d8, dL, dU)` and forms exactly as `scripts/census/cover_descent/tuple_descent.py`
(`magic(m, n)`): `γ0 = mv + i·nu`, `γ8 = nv − i·mu`, `γL = (m+n)(u−v) + i(m−n)(u+v)`, `γU = (m−n)(u−v) + i(m+n)(u+v)`;
the fifth form is the centre `γ4 = (1+i)(m+in)(u+iv)`, class `d4`. "Locus" = ratios with `m² + n²` a square (square
type) or twice a square. For a ratio `ρ = m:n`, `C_ρ` is the curve "`F0, F8, L, U` squares" (genus 17, a
`(ℤ/2)⁴`-cover of the `t`-line branched at 8 points; `COMPLETE.md` §7) and `C⁵_ρ` the same with `F4` (genus 49, 10
branch points).

## 1. (i) The uniform claim, stated precisely

**Descent sets.** `Sel⁴(ρ)` = the set of tuples `τ = (d0, d8, dL, dU)` of squarefree positive integers (supports:
`d0, d8 | 2mn`, `dL, dU | 2(m² − n²)`) such that for **every** prime `p` there is a primitive `(u, v) ∈ ℤ_p²` with all
four `d_j·γ_j(u, v)` squares in `ℚ_p ⊗ ℚ(i)`. `Sel⁵(ρ)` = the same with a fifth class `d4 ∈ {1, 2}` (on the locus) and
`d4·γ4`. (No condition at the real place: `−1` is a square in `ℚ(i)`.) `Deg(ρ)` = the tuples of the degenerate points
(`t = ±1` on the square type, `t = 0, ∞` on the twice-square type); they are two distinct tuples at each of the 1,954
ratios of §4 (computed).

- **Claim M4-U⁴ (strict, four classes).** For every ratio `ρ` on the locus, `Sel⁴(ρ) = Deg(ρ)`.
- **Claim M4-U⁵ (strict, five classes).** For every ratio `ρ` on the locus, `Sel⁵(ρ) = Deg⁵(ρ)`.
- **Claim M4-W (weak; what the curve `E_b` needs, XF-5/XF-8).** For every square-type ratio every `τ ∈ Sel⁵(ρ)` has
  `d0·d8 = 2` modulo squares (for the twice-square type: `dL·dU = 2`).

What the census does is the finite-prime version: bad primes and good primes up to a bound (150, 200 or 600).
The exact sets need the good primes up to the Hasse–Weil window (`p < 67,583` for four classes, quoted from
`GOOD_PRIME.md` §1; for five classes the window is larger and is not written out in the repository).

## 2. (ii) Plausible or false? The strict claim is false under Hypothesis H

**M4-H (four classes: proved given Hypothesis H, Proposition N (a), (c) of `good_prime_mechanism/GOOD_PRIME.md`
§3.1, and LG-1, LG-4, LG-5, LG-6 of `weak_form_tau/LG.md`; none of these re-derived here).**
Let `P ≥ 67,583`, `N = 2·M_P` (`M_P = 2³·5³·7²·∏_{p ≤ P, p ∤ 70} p`), `s = 1 + Nk`, and

    (m, n) = (2s(s+1), 2s+1),   m − n = 2s² − 1,   m + n = 2s² + 4s + 1,   m² + n² = (2s² + 2s + 1)²,
    m + in = i·((s+1) − is)².

This is a square-type ratio, `m > n > 0` coprime, `(m, n) ≡ (4, 3) (mod N)`. Put

    f1 = s, f2 = (s+1)/2, f3 = (2s+1)/3, f4 = 2s² − 1, f5 = (2s² + 4s + 1)/7, f6 = (2s² + 2s + 1)/5,
    f7 = Q1(m, n)/457, f8 = Q2(m, n)/793        (Q1·Q2 = m⁸ + 14m⁴n⁴ + n⁸).

1. (computed, `M4_family.txt` part 1.) As polynomials in `s` the eight numerators are irreducible over `ℚ` with
   positive leading coefficient, and `f_j = 1` at `s = 1`; as polynomials in `k` they have integer coefficients
   (the divisors 2, 3, 5, 7, 457, 793 = 13·61 divide `N` often enough) and value 1 at `k = 0`, so their product has no
   fixed prime divisor. Hypothesis H gives infinitely many `k > 0` with all eight values prime.
2. Every value is `≡ 1 (mod 56)` (checked on 59 members of a smaller progression, `M4_family.txt`), and a prime value
   exceeds `P` for `k` large.
3. If all eight values are prime, then `τ⁺ = (2, 1, 1, 7)` and `τ⁻ = (2, 1, 14, 2)` (the degenerate tuples of the
   ratio 4:3) are in `Sel⁴(m:n)`: at the primes `≤ P` by Proposition N (a); at the good primes `> P` by
   Proposition N (c); the bad primes `> P` are `f1, …, f8`, and there LG-1 (`f1, f2, f3 ≡ 1 mod 28`), LG-4
   (`f4, f5 ≡ 1 mod 8`), LG-5 (`f6 ≡ 1 mod 56`; its sufficiency proof uses unit points and does not see that the
   valuation of `m² + n²` is 2) and LG-6 (`f7, f8 ≡ 1 mod 56`) say "pass".
4. `Deg(m:n) = {(2, 1, f4, 7f5), (2, 1, 14f5, 2f4)}` (the classes of `γ_j(±1, 1)`: `γL(1,1) = 2i(m−n)`,
   `γU(1,1) = 2i(m+n)`), and `f4 > 1`. So `τ^± ∉ Deg`, and **`|Sel⁴(m:n)| ≥ 4`: Claim M4-U⁴ fails at this ratio.** ∎

**M4-H⁵ (five classes: argument in outline, conditional on Hypothesis H; the closed forms it needs are tested on 116
cases, not proved; status "heuristic with a tested key step").** The same family with the five-tuples
`(2,1,1,7; d4 = 2)`, `(2,1,14,2; d4 = 1)`. (a) Small primes: the witness `(u, v) = (±1, 1)` of Proposition N still
works, because `γ4(m, n)/γ4(4, 3) = ((s+1−is)/(2−i))²` is a global square. (b) Large bad primes: modulo `q` the
centre adds one more "pair condition" when its root collides with a root of another form; worked out by the pair
argument of LG §1, the conditions for `(2,1,1,7; 2)` at a prime `q > 1300` are those of LG-C, plus **`q ≡ 1 (mod 8)`
when `q | n`, `q ≡ 1 (mod 4)`**; nothing new at `q | m`, `q | m² − n²`, `q | k`, `q | Q1Q2`. Tested by explicit
witnesses at 116 distinct (ratio, prime) cases with `1300 < q < 30000` (8 members of the family shape and 40 random
square-type ratios): 0 disagreements (`M4_family.txt` part 2; a witness proves "pass"; "fail" is "no witness found",
which agrees with the pair argument but is not a proof). In the family `f3 ≡ 1 (mod 8)`, so the extra condition
holds. (c) Good primes above the five-class Hasse–Weil window: **not written out anywhere** (GOOD_PRIME §3.1 says
"the threshold is then that of `G = 769`"); `P` can be taken above any fixed window, so only its existence is used.
Not done: (b) and (c) as proofs.

**Consequences.**
- M4-U⁴ cannot be proved by local arguments, reciprocity included, unless Hypothesis H is false; the same for
  M4-U⁵ if the outline is right. This is LG-H transported to the locus; the base ratio here is itself degenerate,
  which is exactly the scenario of the brief ("p-adically close, at all small primes, to another degenerate ratio
  with a different tuple").
- The family has **`d0·d8 = 2`** in `τ^±`: every degenerate base has. So **this mechanism does not touch Claim
  M4-W.** (Heuristic, not done: a CRT construction without a base ratio — choose for each small prime a residue
  of `(r:s)` at which a fixed tuple with `d0·d8 ≠ 2` passes — would attack M4-W under H as well, if such residues
  exist at every prime and no reciprocity law forbids it. Whether they exist was not examined.)
- Size: the members have about 29,000 digits; no explicit counter-example is given. Off the locus the density of
  ratios passing all primes to 1153 is `1.55·10⁻¹⁴` of a congruence class (LG §10); on the locus (about `0.18·M`
  ratios with `m ≤ M`) no counter-example is to be expected in any computable range. **The data of §4 and
  M4-H do not conflict.**
- Stoll's conjecture is not contradicted: it concerns the whole tower of finite abelian covers of `C_ρ`, not the
  one `(ℤ/2)⁴`-level. The sentence of `COMPLETE.md` §7 ("is what M. Stoll's conjecture predicts") is, read
  strictly, too strong: under H the one-level set is larger than `Deg` at infinitely many ratios. (I report this
  as a disagreement in wording, not an error in a count.)

## 3. (iii) The framework

**The fibre.** For one ratio, the classes define a torsor `T → C_ρ` under `μ₂⁴` (the covers `z_j² = d_j·γ_j`; each is
unramified on `C_ρ` because `div γ_j` is even there, `COMPLETE.md` §7, proof of C′), with twists `T^τ`;
`C_ρ(ℚ) = ⋃_τ π_τ(T^τ(ℚ))` and `Sel⁴(ρ) = {τ : T^τ(𝔸) ≠ ∅}`. This is finite abelian descent on a curve of genus 17
(Bruin–Stoll two-cover descent is the hyperelliptic case; quoted from `REFERENCES.md`, not re-opened). The
pair `(dL, dU)` alone is the 2-descent on the genus-1 curve `{L, U squares}` (Jacobian `E_LU`; on the locus `C ± B`
are squares, so by the halving criterion its point `(C², 0)` is twice a rational point), `(d0, d8)` that of `E_08`;
so `Sel⁴` lies in the product of the two genus-1 descent sets, cut down by the requirement of **one** local point
for both (the fibre product). (The identification of these two sets with cosets of `Sel²` is the standard
picture and is the map "tuple ↦ `Sel²` of each pair curve" of `AGENT_RULES.md`; not re-checked here.)

**The surface.** The five-form surface is `X5 ≅ V` of Auel–Singer (`docs/NOVELTY.md` DES-24, review z24: holds), fibred
over the line of ratios. Sketch (heuristic, **not checked**): near a generic point of the curve `{γ_j = 0}` on the
surface `w_j² = γ_j·γ̄_j` with `γ̄_j` a unit, so `γ_j = w_j²·(unit)` and `z² = γ_j` is unramified there; hence the
tuple torsor is a torsor over the **smooth locus** `V° = V ∖ {nodes}`, not over a resolution (a nodal complete
intersection of quadrics and its resolution are simply connected, so over the resolution it must ramify along
exceptional curves: an "even set of nodes"). The relevant obstruction is therefore the descent obstruction on the
open surface `V°` (for open varieties: Cao–Demarche–Xu, arXiv:1604.02709, seen in a result list, **not opened**), or
equivalently on the fibres ratio by ratio; on a smooth projective model the étale–Brauer set (Skorobogatov 1999;
equal to the descent set by Demarche and Skorobogatov 2009; **from memory, not opened**) sees these torsors only
through Brauer classes ramified nowhere on the model. Known limits of the method (from memory, not opened): Poonen
(Annals 2010) and Harpaz–Skorobogatov (Ann. Sci. ENS 2014) give varieties, the second a surface, where the
étale–Brauer set is non-empty without rational points; for curves Stoll's conjecture (2007) says finite abelian
descent suffices. Nothing found in the literature computes any of these sets for `V` (see `PRIOR_ART.md`).

On the locus there are rational points (the degenerate ones), so **no obstruction to the existence of points on the
fibre can exist**; the question is only whether descent **cuts out exactly** the known points, which is the
"`C(𝔸)^{f-ab} = C(ℚ)`" form of Stoll's conjecture, for the tower, not for one level.

**One level up, concretely.** For a tuple `τ ∈ Sel⁴(ρ)` (on the data: a degenerate tuple), `T^τ` maps to the
genus-1 curves `Y² = d·Q(s)` of `SECOND_DESCENT_CHAIN.md` steps 4–5 (`Q = L1L3L5L6`, `q₊L1L4`, `q₊L2L3`; the class
`d` is a fixed function of `τ`: `2S·d0·d8`, resp. `2·d0·d8·dL·dU`), with a `ℚ(i)`-point and Jacobian `E` (for `Q_b`
the Frey curve `E(a, b)`). "Iterating" = descent on that elliptic quotient: its 2-Selmer group (XF-1 = X8 Theorem
B), then the Cassels–Tate pairing (XF-3/4, Theorem P), i.e. abelian covers of `T^τ` pulled back from `E`: a
two-step solvable tower over `C_ρ`. If `E` or `E^(−1)` has rank 0, steps 6–8 (X8's R3, uniform) finish.

**Why the uniform version runs into ranks.** (a) The second level succeeds only if a quotient has rank 0; by XF-7
the root number of `E(a, b)` is `(−1)^{|A|+|B₁|+|K|}`, and both `E(a,b)`, `E(b,a)` have root number `−1` at 1,350 of
the 5,356 square-type ratios to 30000 (25.2 per cent; `M5_density.txt`): there no descent of any depth on `E_b` can
give rank 0 (given the 2-parity theorem). (b) The other elliptic quotients `E^±` of `F0·F8·GL` have rank ≥ 1 at
every ratio and ≥ 2 on the twice-square type (`UNIFORM_RANK.md`, Theorems 1, 2). (c) At rank ≥ 1 one needs
Chabauty over `ℚ(i)` on a curve of rank `rk E + rk E^(−1)`, which is ≥ 2 exactly in case (a). So a uniform
second-level theorem is blocked by parity, not by the class step.

## 4. (iv) First computation

`M4_scan.py` (the repository's `tuple_descent.descend`, four classes, bad primes and good primes to 150, then to
600 when needed), `M4_analyse.py`, `M4_witness.py`. **All ratios of the two types with `m ≤ 6400`: 1,954 distinct
ratios (1,147 square type, 807 twice-square type); `m ≤ 3000`: 910 (534 + 376).**

**M4-D (computed; tested on 1,954 distinct ratios).**
1. `Deg ⊂` descent set at 1,954 of 1,954, and `Deg` has two tuples at each.
2. After the bad primes and the good primes to 150 the descent set equals `Deg` at 1,775 (1,040 + 735); after the
   good primes to 600 at 1,949. (`m ≤ 3000`: 839 after 150, 908 of 910 after 600.)
3. **Five ratios keep two extra tuples after 600:** the square-type (2664,73), (5073,2336), (5936,327) and the
   partners (2737,2591), (6263,5609) of the first and third (the partner of (5073,2336) has `m = 7409 > 6400`).
   (5073,2336) is not in XF-8's list (its range was `r < 58`; here `r = 73`).
4. **All five are removed by a good prime between 600 and 2000** (`M4_witness.txt`, part A, the repository's local
   test, which can only allow too much): (2664,73) and its partner at 677 and 797; (5073,2336) at 797 and 1861;
   (5936,327) and its partner at 821. An independent explicit-witness search (`m4lib.py`) finds witnesses for the
   extra tuples at every other prime `≤ 2000` except the bad prime 5 at the two partners (its box is too small
   there; undecided by that search, allowed by the repository's test), and none at the excluding primes.
   **So with the good primes to 2000 the four-class descent set equals `Deg` at 1,954 of 1,954 ratios**
   (an upper-bound computation: the remaining 1,949 were only run to 150 or 600, which already gives equality).
   XF-8's two "exceptions" are exceptions of the bound 600, not of the claim.
5. With the fifth form the extra tuples are excluded much earlier, for both values of `d4`: at 5, 41, 73, 229;
   at 5, 73, 277; at 5, 97 (part C; repository test on five forms, primes below 300).
6. Weak claim M4-W: `d0·d8 = 2` (resp. `dL·dU = 2`) at every tuple left, at every stage: 1,954 of 1,954.
7. Partner symmetry: for the 807 square-type ratios whose partner is in the scan, the two descent sets
   correspond under the exchange `(d0, d8) ↔ (dL, dU)`: 807 of 807.

**The exceptions analysed.** In each case `extra = degenerate × (1, 1, x, x)`: the pair `(dL, dU)` moves by the
same class `x`, `(d0, d8)` does not move. `x ∈ {2·7·23, 17·a}` at (2664,73) (`a = 2591`, `b = 7·17·23`),
`x ∈ {2·7·23, 17·b}` at (5073,2336) (`a = 7·17·23`, `b = 31·239`), `x ∈ {b, 2a}` at (5936,327) (`b = 6263` prime).
- *Nearby degenerate ratio?* **No evidence.** The extra pairs `(dL, dU)` are not the pair `(m′−n′, m′+n′)` of
  another degenerate ratio (`x² + y²` is neither twice a square nor a square in all 10 cases, `M4_analyse.txt`),
  and they die at good primes below 2000, whereas a tuple carried by a nearby base would survive all small
  primes. The number `2737 = 7·17·23` occurs as `m + n` in one exception and as `m − n` in another; I have no
  explanation (two cases; not a pattern I can state).
- *Isogeny or symmetry?* The shift `(x, x)` fixes `dL·dU` and `(d0, d8)`, i.e. it is a class on the `E_LU` side
  only: an element of the coset of `Sel²(E_LU)` that happens to be compatible with `(d0, d8) = (2, 1)` at every bad
  prime and every good prime to 600. This is the ordinary Selmer mechanism (a larger `Sel²(E_LU)`), not a
  symmetry of the surface: the partner symmetry is accounted for in item 7 and maps exceptions to exceptions.
  **Not done:** `Sel²(E_LU)` at the three ratios against the other 1,144; a law for which `x` survive the bad primes.

## 5. Verdict and what survives

- **Negative result (the lane's kill test).** "For every ratio on the locus the descent set is `Deg`" is not a
  theorem one can prove locally: false under H for four classes (M4-H, proved given the named statements), and by
  the same construction for five (outline, key step tested on 116 cases).
- **Survives:** (1) the claim on the data, now without exception to `m ≤ 6400` once good primes to 2000 are used;
  (2) Claim M4-W, untouched by the base-ratio mechanism, tested on 1,954 ratios, proved under S3 (XF-8); (3) the
  right uniform target is therefore the pair (M4-W, rank 0 of a quotient), and its obstruction is parity (§3).
- **A caution for the census method:** the bound on the good primes matters. 600 is not always enough (5 of
  1,954); the exact set needs the window to 67,583 (four classes) or the fifth form.

## 6. Not done

A reading by a person. Proposition N, LG-1…LG-6 and the Hasse–Weil windows are quoted, not re-derived. M4-H⁵ steps
(b), (c) as proofs. The surface-level torsor statement of §3 (sketch only). The good primes between 150 (or 600)
and 67,583 for the 1,949 ratios that were already clean (not needed for an upper bound). `m > 6400`. An
independent implementation of the exclusions at 677, 797, 821, 1861 (my search confirms only that it finds no
witness there). The five-class descent as a scan. `Sel²(E_LU)` at the exceptions. The CRT attack on M4-W.
Nothing in Lean.
