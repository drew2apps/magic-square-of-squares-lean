Written with Claude (an AI model), 6 December 2026 (UTC), research round r31 (the "wall" session); source file `r31/STRUCTURE.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# The structure behind the 93%: four curves, a Rédei–Monsky matrix, and what κ₂ should be

AI-written (round 31, 6 December 2026) and **unreviewed**. Rounds 27–30 are assumed true. This file is mostly
outline and conjecture; each item is marked. One quick computation was run (§1, root numbers, under a second);
nothing else was recomputed.

## 1. A partner class carries four elliptic curves, not eight

For a partner class with odd member m : n and OP member R : S, round 30 found (recount/quotients.txt):
E08(OP) ≅ ELU(odd) (proved, from the partner map), ELU(OP) ≅ E08(odd), and E′(OP) ~ E″(odd), E″(OP) ~ E′(odd)
(numerical: equal conductors and a_p for p < 2000 on 4 classes). So every curve-level obstruction of either member
is an obstruction on one of the four curves of the odd member:

    E′ = Jac(F0·F8·F4 in X = t²),  E″ = Jac(L·U·F4 in X),  ELU: y² = L(t)U(t),  E08: y² = F0(t)F8(t).

The two forced classes live on different curves: c_odd on E′, c_OP on E′(OP) ~ E″.

**Observation (root numbers; structure/rootno.py, structure/w_*.jsonl).** For the 340 recount classes, the number
of the four curves with root number −1 is 0, 1, 2, 3, 4 for 19, 80, 141, 81, 19 classes, against 21.25, 85, 127.5,
85, 21.25 for four independent fair signs. The 29 classes left undecided before the isogeny closer are spread the
same way (1, 7, 14, 6, 1). So at this size the four root numbers look independent and do not predict closure. Of
the 19 classes with all four root numbers −1, 18 were closed by a pairing.

## 2. Sel²(E′) as the kernel of a Rédei–Monsky matrix (outline)

E′ has full 2-torsion and bad primes dividing 2Namn (a = 4rs for the odd member). The Kummer map identifies Sel²(E′)
with the triples (s1, s2, s3) of squarefree integers supported on Σ = {−1, 2} ∪ {p | Nrsmn}, with s1s2s3 a square,
that satisfy a local condition at each v ∈ Σ ∪ {∞}. At an odd p ∈ Σ the local image is 2-dimensional over 𝔽₂ and
the condition is linear, with coefficients Legendre symbols (q/p), q ∈ Σ. So

    Sel²(E′) = ker M,   M an 𝔽₂-matrix with blocks indexed by (primes of d, of N/d, of r, s, of m, n, and 2),

exactly as the Monsky matrix does for congruent numbers (Heath-Brown, Swinnerton-Dyer, Kane, Smith). What is known
of M here:
- the column of c: Theorem 1 (r30 PROOF.md §2): c ∈ ker M on tier A;
- the column of s0: Part A and LAWS.md §1;
- the columns s_δ, δ | d: the d-block is Rédei's matrix of d (LAWS.md Proposition R1), i.e. the matrix whose kernel
  computes the 4-rank of Cl⁺(ℚ(√d));
- the rows at p | rs and p | mn, and the columns supported there: **not derived**.

## 3. The pairing row ⟨c, ·⟩

The Cassels–Tate pairing restricted to Sel²(E′) is alternating, kills the image of E′(ℚ)[2], and its kernel is the
image of Sel⁴. A class closes at the 2-descent level exactly when the linear form ⟨c, ·⟩ on ker M is non-zero.

| column | value of ⟨c, ·⟩ | status |
|---|---|---|
| torsion images | 1 | proved (alternating, torsion in the kernel) |
| s0 (F, and B′ groups) | (−1)^{s/4 + Σ v_p(N)/2} = Π (2/p)₄ over p ≡ 1 (8) | proved (Theorem B, B′) |
| s0′ of the OP member | (−1)^{Σ_{p≡5(8)} v_p(N)/2} | proved modulo LAWS.md O4 |
| s_δ, δ | d | (2/δ)₄ · ρ(δ, δ′), ρ a Rédei-type quartic symbol | conjectured (LAWS.md R2) |
| classes supported on primes of rs, mn | unknown | open |

The pattern is that of Smith's and Koymans–Pagano's work: the 2-Selmer group is cut out by quadratic symbols and
the first pairing layer is given by quartic (Rédei) symbols with explicit governing fields. Here the governing
fields that appear so far are ℚ(ζ₈, 2^{1/4}) (Theorem B) and, conjecturally, Rédei fields of D-decompositions of d.

## 4. κ₂: what share closes at the 2-descent level

**A random-row model.** Suppose that, on the classes, ⟨c, ·⟩ behaves like a uniformly random linear form on the
part of Sel² beyond the torsion image and c itself, independently on the two members. Then a class closes at the
2-descent level with probability 1 − 2^{−r}, r = (dim Sel²_odd − 3) + (dim Sel²_OP − 3). On the recount's own
Selmer dimensions (r30 recount jsonl, no new computation) the distribution of r over the 340 classes is
1: 1, 2: 18, 3: 40, 4: 81, 5: 73, 6: 54, 7: 35, 8: 25, 9: 10, 10: 2, 11: 1, and the model predicts a closure
share of **0.945**. The recount's pairing closure alone was **0.903** (0.935 with the rank-0 closers).

The model over-predicts. Two plausible reasons, neither checked: some columns pair with c deterministically
(for example ⟨c, s0⟩ = +1 on F with s ≡ 0 (mod 8)), and the two members are not independent (E′(OP) ~ E″(odd), so
their Selmer groups are linked by the isogeny).

**Conjecture K2.** The share of tier-A classes (ordered by N) closed at the 2-descent level converges to a constant
κ₂ < 1, with κ₂ ≈ 0.90–0.95.

*Why a constant and not 1.* In families of curves with full 2-torsion, 2-Selmer ranks do not grow with the number
of prime factors: their distribution converges to a fixed law (Heath-Brown for congruent numbers; Swinnerton-Dyer's
and Kane's Markov chains for quadratic twist families). If that holds here, r is a bounded-in-law random variable
and E[2^{−r}] stays positive. This matches the flat 93–95% across 1k, 4k, 16k. **So a density-one statement at the
2-descent level is not expected to be true.**

## 5. Higher descent (sketch)

At the 2^k-descent level a class survives when c lies in the image of Sel^{2^k}. For quadratic twist families with
full 2-torsion (and no cyclic 4-isogeny), Smith proved that the 2^∞-Selmer groups follow the predicted
Poonen–Rains/Delaunay-type distribution, through 2^k-Rédei symbols and their governing fields. If an analogue held
in this two-parameter family (it is not a twist family: the base curve varies with m : n, so Smith's theorem does
not apply as stated), then:
- with Sha finite, c survives every level exactly when c is the class of a rational point;
- the share closed at some 2^k level would tend to 1 − δ_pt, where δ_pt is the share of classes whose forced classes
  are both point classes and whose other closers fail.

FINISH.md argues that δ_pt > 0 is expected. So **higher descent on c alone is not expected to give density one**
either. Density one would need further obstructions that are not supported on E′ and E″, which is where FINISH.md
points: mixed quotients and a joint Mordell–Weil sieve on the fibre.

## 6. What a referee must check

1. §1: the isomorphism E08(OP) ≅ ELU(odd) (proved in r30) and the isogeny E′(OP) ~ E″(odd) (only numerical; a
   proof would come from the partner map on the genus-2 curve y² = ffL·ffU·ff4).
2. §2: the shape of the local conditions and that the d-block is Rédei's matrix (LAWS.md R1).
3. §4: the definition of r from the recount's `seldim` fields, and the claim about limiting Selmer distributions
   (Heath-Brown, Swinnerton-Dyer, Kane), which is quoted, not opened.
4. §5: the statement of Smith's theorem as used; it was not opened this round.
