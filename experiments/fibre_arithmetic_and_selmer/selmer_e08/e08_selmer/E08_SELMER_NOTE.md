# E_08's 2-Selmer matrix M(m, n)

Written by an AI model (Claude), 4 Dec 2026; not read by a person. Everything here is tier D. It was computed by one
program; the parts that agree with PARI say so.

## 1. The curve

E_08 = Jac(y² = F_0·F_8), F_0 = m² + n²t², F_8 = n² + m²t², with gcd(m, n) = 1 and m − n odd. Put
a = m² − n², b = m² + n², c = 2mn (so a² + c² = b²). Then

    E_08 :  y² = x (x − a²)(x − b²).

This model has the same j as Jac(y² = F_0F_8) and the same a_p at every good p ≤ 200 for all m ≤ 60 (`iso.gp`); for
row (11165, 7548) it is the long runner's model exactly.

Structure: λ = a²/b² and 1 − λ = c²/b² are both squares, so E_08 is the Legendre curve over the level-4 modular
curve (full 4-torsion over Q(i)). Over Q its torsion is Z/4 × Z/2 generically; the 4-torsion point has
x = b(b + c). The torsion image in (Q*/Q*²)² is {(1, 1), (1, −1), (b, 2mn), (b, −2mn)}.

## 2. Local images (found by p-adic sampling, `sel08.py`, `mine.py`, `two.py`, `an.out`, `two.out`)

The descent map is P ↦ (x, x − a²) mod squares. On 13,386 bad primes from 1,500 random ratios the local image W_p
depended only on which factor p divides and on p mod 4:

| place | W_p |
|---|---|
| ∞ | d1 > 0 |
| p odd, p \| mn | {(1, ·)}: d1 a local square |
| q \| b (q ≡ 1 mod 4) | {(·, 1)}: d2 a local square |
| p \| m ± n, p ≡ 1 mod 4 | {(d, d)}: d1·d2 a local square |
| p \| m ± n, p ≡ 3 mod 4 | units × units |
| 2, v₂(mn) = 1 | d1 ∈ {1, 5}, d2 odd |
| 2, v₂(mn) ≥ 2 | d1 a 2-adic square, d2 anything |

The valuation of p in the factor never mattered. These rules were first observed, not proved; a written proof of
every row is now in `NOTE_4DEC_PART2.md` §3 (not checked by a person).

## 3. The matrix

Unknowns: β (sign of d2), γ (2 in d2, only when v₂(mn) ≥ 2), x_q for q | b, z_p for odd p | mn, and y_s for
s | m² − n² with s ≡ 1 mod 4 (s appears in both d1 and d2). So

    d1 = ∏ q^{x_q} · ∏ s^{y_s},   d2 = (−1)^β 2^γ ∏ p^{z_p} · ∏ s^{y_s}.

Primes ≡ 3 mod 4 dividing m² − n² drop out completely. The rows, one per prime:

- row p | mn:  Σ (q|p) x_q + Σ (s|p) y_s = 0
- row q | b:   (2|q) γ + Σ (p|q) z_p + Σ (s|q) y_s = 0
- row s:       Σ (q|s) x_q + (2|s) γ + Σ (p|s) z_p = 0
- if v₂(mn) ≥ 2: Σ_{q ≡ 5 (8)} x_q + Σ_{s ≡ 5 (8)} y_s = 0

dim Sel₂ = 1 + (number of x, z, y, γ) − rank. With reciprocity the blocks are A = [(p|q)], B = [(p|s)],
C = [(q|s)] and their transposes. `selm.py` builds this; it agrees with PARI's `ellrank` (dim Sel₂ − 2 = R + s) on
the 500 ratios of `val2_pari.out` (m ≤ 20000) and on the 60 family members of `fam_pari.out` [where PARI's
`dim Sel₂ = 2` is the family's prediction; `selm.py`'s own output on them is not committed]; the other 60 ratios of
`xchk/all560.txt` have no committed PARI output (PARI 2.19.1 agrees on them, review r2). [0.9.0 (PROMO): this sentence
said "all 560 ratios tried (`val2_pari.out`, m ≤ 20000)"; `val2_pari.out` has 500; replacement text from
`tier_c_w2/PROOF.md` §6 (review r2's wording). The rule itself has a written proof at tier C since 0.9.0:
`tier_c_w2/`.]

## 4. What it says about target A

> Correction (4 Dec, later): the p : 2 family below is already excluded by Result 1b (Lean `IsMSS.edge_norm`); see
> `NOTE_4DEC_PART3.md` §1. The Selmer computations stand.

**A forced Selmer increase.** If m² − n² has no prime factor ≡ 5 mod 8, b is not a square and 2mn is not ± a
square, then (b, 1) is in Sel₂ and not in the torsion image, so dim Sel₂ ≥ 3 and E_08 cannot close the ratio by
2-descent. Checked on 5,013 random such ratios: minimum 3. Row (11165, 7548) is in this situation
(m² − n² = 3617·18713, both ≡ 1 mod 8); there b is a square, and dim Sel₂ = 6.

**A forced rank 0, on a thin family.** Take n = 2, m = p an odd prime with q = p² + 4 prime. Then every Legendre
symbol in M is fixed by reciprocity, and if t = #{primes s ≡ 1 mod 4 dividing p² − 4}, then dim Sel₂ = t + 1 when
one of them is ≡ 5 mod 8, and t + 3 otherwise (predicted for 418 primes p < 30000, 0 mismatches). So:

> If p and p² + 4 are prime and p² − 4 has exactly one prime factor ≡ 1 mod 4, which is ≡ 5 mod 8, then
> dim Sel₂(E_08) = 2, rank E_08(Q) = 0, and the ratio p : 2 closes (given that the torsion of E_08 pulls back to
> t = 0, ∞, ±1 only).

PARI agrees on the first 60 members (R = 0, Sha bound 0, torsion [4, 2]; `fam_pari.out`). There are 240 members with
p < 2·10⁵ and 12 with p ≤ 1000 (first ones 3, 7, 13, 17, 47, 73, 97, 137, 163, 233, 277, 313).

**Why this does not give the uniform theorem.** The family is infinite only under Bunyakovsky / Schinzel-type
hypotheses (p² + 4 prime). As soon as b or mn has two or more prime factors, the individual symbols (q|p) are free
(only their product is fixed), and the dimension behaves randomly: over all 73,031 ratios with m ≤ 600 the
dimensions are 2: 7,726, 3: 22,357, 4: 25,007, 5: 13,360, 6: 3,979, 7: 584, 8: 18. No family defined only by
congruence conditions forces dim 2. So M does simplify, and A survives for E_08 only as a conditional statement
(on Schinzel's hypothesis), not as an unconditional theorem.

## 5. The 10 pair quotients (`jpairs.gp`, `jpairs.out`)

For the ten curves y² = F_iF_j, with r = m/n, none of the j(r) is constant, so none is isotrivial. They fall into four
j-classes: {F_0F_8, F_LF_U}, {F_0F_L, F_0F_U, F_8F_L, F_8F_U}, {F_0F_4, F_8F_4}, {F_LF_4, F_UF_4}. j(F_0F_8) has
degree 24 in r, as expected for level 4. The other ten of Lemma F's 20 classes need LEMMA_F_NOTE.md, which I don't
have.

## Files

`selm.py` (the matrix; `python3 selm.py m n` prints it), `sel08.py` (sampling descent), `mine.py` + `an.py` (rule
mining; `mine.py` writes `rows.pkl`, which `an.py` reads), `two.py` (2-adic), `fam.py`, `famcheck.py`, `iso.gp`,
`jpairs.gp`, and their outputs.
