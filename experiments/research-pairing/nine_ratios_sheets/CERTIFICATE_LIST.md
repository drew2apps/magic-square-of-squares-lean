Written by an AI model, not read by a person. Reviewed in run 15 by a separate hostile AI agent (z39, `reviews/review_z39.md`:
holds with fixes; its replacement texts applied; the Lean statements it asks for are in its report, Part A).

# Certificates for the Lean builders, most valuable and most feasible first

28 November 2026 (UTC), agent `nine`. A work list, not a result. Nothing below was built: this session had no Lean
toolchain. "Exists" refers to the repository at `2a58aee`. Conventions to keep (read from the Lean files): no
`native_decide`; finite tables by `decide +kernel`, in chunks (`CoverDescentTable.lean`, `G1Classes.lean`);
untrusted Python generators whose output Lean re-checks (`lean_rank/scripts/gen_rank_zero_certs.py`); a file of
forged certificates that must fail (`lean_rank/scripts/*Forge.lean`); `#print axioms` on every new theorem.
Sizes marked "est." are estimates, not measurements.

## A. Ready: statements and checkers exist, little or no data

1. **Four of the eight products are the `q₊` quartics, up
   to `±2i` and conjugation** (serves (861,620), (627,364), (991,263)). Data: none. Four `ring`
   identities for all `m, n, u, v` in the pair coordinates of `CoverDescent.lean`, with `s·v = −i·u`:
   `P0·P8·PL·PU = −2i·conj(v⁴q₊L2L3)`, `P0·P8·conj(PL)·conj(PU) = 2i·v⁴q₊L1L4`,
   `P0·conj(P8)·conj(PL)·conj(PU) = 2i·v⁴q₊L1L3`, `P0·conj(P8)·PL·PU = −2i·conj(v⁴q₊L2L4)` (sympy: `cert_probe.txt`
   (B); `±2i = (1 ± i)²`). Lean statements they yield, with `class_of_mem_structTable`:
   - for coprime `u, v` with the four norms squares at (861,620): `713842·v⁴·q₊L2L3(−iu/v)` is a square in `ℤ[i]`;
   - the same at (627,364) for `521266·v⁴·Q₁`, `521266·v⁴·Q₂` (`Q₁ = q₊L1L3`, `Q₂ = q₊L2L4`).
   Value: removes the hand step of `audit/THEOREM_A_SHEET.md` item 7, and replaces steps 2–3 of the second-descent
   chain (its first two risks) for (861,620) by tier A. Neighbouring statements: `coords_quartic_p14`,
   `coords_quartic_p23` (`SecondDescentIdentities.lean`).
2. **Rank 0 of the closing curve of (195,28)** (serves (195,28), (223,167)). Checker:
   `LeanRank.RankZeroGen.Cert` (exists). Data, from `cert_probe.txt` (C): `e₂ = 77618`, `e₃ = 49729`,
   `S₁ = [2, 197, 223]`, `S₂ = [2, 167, 197]`, `good = [(1, 1), (1, −1), (2, 2), (2, −2)]`, six tables of squares
   (mod 4, 8, 16, 32, 167, 197; 199 residues, under 2 kB), three torsion witnesses. Lean statement:
   `Module.finrank ℤ (curve 77618 49729).Point = 0`, the curve `y² = x(x − 223²)(x − 2·197²)`, a translate of
   `y² = x(x + 223²)(x − 167²)`. Work: at most 1.7·10⁷ residue tests under `decide +kernel` (9,264,398 when evaluated in
   Lean's order; review z39) (the 12 classes excluded
   at 167 and 197 cost 9.5·10⁶ and 7.8·10⁶); the census certificates stop at tables modulo 49, so the kernel time is
   unknown: if it is too long, state `check` per value of `d₁` (16 lemmas) or exclude at 167, 197 by an
   Euler-criterion test. Generator change: accept `(e₂, e₃)`, restrict the moduli to `p` for `p > 13`.
   No curve of an open ratio has a kernel-checked rank in this repository yet; it does not by itself close a ratio.
3. **The partner implications** (serve (223,167), (719,161), (991,263), (609,200)). Data: none. From `partner_forms_half`:
   `FullSquares 223 167 t → FullSquares 195 28 ((t+1)/(t−1))`, and the same for `719 161 → 440 279` and
   `991 263 → 627 364`; from `partner_forms`: `FullSquares 609 200 t → t = 1 ∨ FullSquares 809 409 ((t+1)/(t−1))`.
   The first three need only that `t = 1` is no solution, `¬ IsSquare (S : ℚ)` for `S = 77618, 542882, 1051250`
   (at `t = 1` the middle diagonal cell is `S`); at (609,200) `t = 1` is degenerate. The repository has the identities
   and, for magic squares, `LeanRank.CensusClosure.ratio_ne_partner`, not these implications. I found the identities, not these implications; not searched
   exhaustively.
4. **`E_a` at (809,409): the two maps and `rank ≥ 1`.** Data: `c = 179936682704271364`, the point `G` of
   `ea_dm_hints.json`, under 1 kB. Statements: `y² = F0·F8·F4 → φ₁, φ₂ ∈ E_a` (`ring`), and `1 ≤ finrank E_a(ℚ)` in
   the style of `lean_rank/LeanRank/Rank.lean`. Of little use alone (the upper bound and the heights are in C, D).

## B. Finite and exact, needing a moderate amount of new Lean

5. **`E` over `ℚ(i)`: torsion and the `σ`-equation** (serves (195,28), (223,167), (440,279), (719,161),
   (861,620)). New: the base change of a Weierstrass curve to `ℚ(i)` with conjugation, `P ± σP` rational or in the
   twist. Certificates: two point counts at split good primes and the explicit torsion points (under 1 kB per
   curve); for each torsion point an integer polynomial in `t`, its rational roots, and a prime modulo which the
   cofactor has no root (est. a few kB per curve; the polynomials were not extracted). Statement, per curve:
   a rational `t` whose point satisfies `σP = ∓P + T` with `T` torsion is `0` or `±1`. The algebra exists
   (`sigma_x`, `sigma_equation`, `quartic_b_frey`, `quartic_root_weierstrass`).
6. **Torsion of `E_a(ℚ)` and of the closing curves over ℚ** by reduction (pattern: `TorsionE1.lean`,
   `CensusClosure.lean`). Under 1 kB each.
7. **The local step of the five Gaussian classes** (serves the seven second-descent ratios; for (440,279),
   (719,161) no argument avoids it, and it is the first risk of the chain). New: local images of the five forms in
   `ℤ_p[i]`-square classes, Hensel for units `≡ 1 mod (1+i)⁵`; the repository has the analogues for the
   eight-product class (`ClassLocal`, `ClassHensel`, `ClassPadic`) and the sets `D_j` (`GaussValuation`).
   Certificate per ratio: for each prime where the count changes (six or seven primes ≤ 41) the realised patterns
   modulo `p^N`; the kernel then checks 131,072 or 524,288 tuples (est. 10⁶–10⁷ steps, tens of kB). A smaller
   target suffices for (195,28) and (440,279): only the class of `α0·ᾱ8` is used (`2S·d0·d8 = 1`). Statement: for
   coprime `u, v` with the five norms squares, `α0·ᾱ8·N(γ4)` is a rational square times a square of `ℤ[i]`.
   The most valuable item of the list, and the largest of part B.
8. **Rank 0 of the closing curve of (223,167)** on its 2-isogenous curve with `dim Sel² = 2`: the existing format
   leaves 36 or 96 classes with tables up to 2500 (`cert_probe.txt` (C)); needs deeper local tests and the 2-isogeny
   in Lean. Not needed if item 3 is used.

## C. Finite and exact, needing a new checker

9. **A 2-descent over `ℚ × ℚ(i)` for the curve of (861,620)** (`dim Sel² = 1`): classes in `ℤ[i]`, twelve bad
   primes up to 17755657, so Euler-criterion certificates instead of tables; the repository's program stores no
   per-class certificate for it. Est. tens of kB. Statement: `finrank = 0` for that curve. It is the one
   computation between (861,620) and an argument whose class step and rank step are both kernel-checked.
10. **`rank ≤ 1` for `E_a` of (809,409)** (`dim Sel² = 3`, bad primes up to 809): the existing checker with
    "at most 8 classes" and tests at 409, 641, 809 that are not tables (10⁷–10⁸ residue tests per class otherwise).
11. **Saturation and listings** ((809,409): 25 primes, multiples to 38, about 10⁵ digits; (627,364): 46 primes;
    the sieve's 38,603 allowed pairs): finite, but of no use before the height bounds.

## D. Not certifiable with present tools

12. **Height bounds**: Silverman 1990 and Cremona–Prickett–Siksek 2006 at (809,409)/(609,200) and in Lemma 1 of
    Theorem A. No canonical height in the repository's Lean. An elementary substitute (explicit duplication
    inequalities with rational constants) is new theory.
13. **The explicit Mordell bound** of Checcoli–Veneziano–Viada at (627,364)/(991,263). No route to a certificate.
14. **`L(E,1) > 0`** at (440,279)/(719,161): modularity and Kolyvagin are not formalised (to my knowledge; not
    checked on the web). Its descent substitute, Fisher's `Θ₄`, is exact arithmetic but needs his paper formalised.
15. **The Cassels–Tate pairing on `Sel²`** (second descent of (609,200)/(809,409); `E_a` at (223,167),
    (609,200)): not formalised. Avoided by the arguments chosen in the sheets.

## What the list would give, ratio by ratio

- (195,28), (223,167): items 2, 3 now; then 5 and 7. With all four, every computation of the argument is
  kernel-checked; steps by hand remain (the Galois descent, the degenerate squares).
- (861,620): item 1 now; then 5 and 9.
- (440,279), (719,161): items 3, 5, 7; item 14 stays.
- (809,409), (609,200): items 3, 4, 6, 10; item 12 stays.
- (627,364), (991,263): items 1, 3; items 12, 13 stay.
