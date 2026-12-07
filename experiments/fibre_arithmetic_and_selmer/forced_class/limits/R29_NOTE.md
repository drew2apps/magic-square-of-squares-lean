Written with Claude (an AI model), 6 December 2026 (UTC), research round r29 (the "wall" session); source file `r29/NOTE.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Round 29: how far the pairing goes, and where it stops

AI-written and unreviewed. Status words are no stronger than what was shown. Nothing here was pushed or sent.

## 1. Density of Theorem B (heuristic, with numbers)
- Among both-odd, non-square tier-A survivors, Theorem B closes a share predicted by
  ½ Π_{p≡5(8)} (p²−1)/(p²+1) = 0.45331.
- Local reason: for p ≡ 5 mod 8, P(v_p(N) = 0) = (p−1)/(p+1) and P(v_p(N) even ≥ 2) = 2/(p+1)², which gives the factor (p²−1)/(p²+1). The ½ is the sign (−1)^{s/4}.
- Observed at H = 32000: 0.4536. The sign split is 22970/46003 = 0.4993.
- B or B′ together: the heuristic is ½ Π p²/(p²+1); observed 0.4758.
- A rigorous route is only sketched: Selberg–Delange for Gaussian integers with frobenian prime conditions (Serre 1976, Odoni), plus equidistribution of s mod 8 in ray classes.

## 2. Correction: both-odd ratios are only a third of survivors
- Opposite-parity (OP) ratios with mn ≡ 0 mod 4 also pass tier A. At H ≤ 32000 there are 100,534 OP non-square survivors and 50,643 both-odd ones.
- So Theorem B closes about 15% of all tier-A survivors, not 45%.
- OP and both-odd ratios are different curves. Round 2's "m²+n² prime" family is OP, so it does not contradict Theorem B.

## 3. Theorem B's method on OP ratios (conjectured sign law, checked)
Setting: b = N = m²+n² ≡ 1 mod 8, a = m²−n², d = sqf(N), N = d f², e the even one of m, n. c = (1,2d,2d), s0′ = (2d,1,2d).
- Norm-conic point: Q_r: v² − w² = d f⁴ a z² has (f m², f n², 1). Tangent L = (v+w−fN)(v−w−fa).
- Claim: ⟨c,s0′⟩ = Π_v (L(P_v), 2d)_v, and the local terms are (−1)^{e/4} at 2, (2/p)₄ at p | d, and 1 elsewhere.
- By the Gauss-type product used in Theorem B this gives ⟨c,s0′⟩ = (−1)^{Σ_{p≡5(8)} e_p/2}.
- Per-place check (verify_op.py, two random local points per place): 11/11 ratios agree at every place and with cassels_own.
  - 6 random OP survivors, all +1.
  - 5 with 5² | N, all −1 as predicted.
- Selmer criterion: s0′ ∈ Sel exactly when (2d/p) = 1 for every p ≡ 5 mod 8 dividing N. It held for 14/14 ratios in vop5. In op_s0.txt it held for 44/44 random OP survivors, and so did the predicted sign (35 at +1, 5 at −1, 4 not in Sel).
- Not proved: the 2-adic term and the Selmer criterion.
- Consequence: OP ratios in family F always pair +1 with s0′. The analogue closes only ratios with a 5-mod-8 prime squared, about 4.6% of OP survivors (op_share.py, 20,000 sample).

## 4. Closure by every Selmer class (c paired with each basis element)
| group | sample | closed |
|---|---|---|
| both-odd F4 (Theorem B) | 106 | 106 |
| both-odd F0 | 114 | 65 (57%) |
| both-odd E | 20 | 13 (65%) |
| both-odd all | 240 | 184 (77%) |
| OP (run stopped; see note) | 159 | 93 (58%) |
The OP run was stopped after 159 of 240 rows. Rows finish out of order, so the 159 lean toward faster (smaller) cases.

Weighting by population (H ≤ 32000) gives roughly 65% of all non-square survivors closed by some ⟨c,s⟩. This counts only pairings of c; Round 2's higher coverage also used rank-0 proofs and other pairings.

## 5. The wall: what is left after every pairing
For each unclosed ratio, PARI ellrank (effort 0, then 2 or 4) on E: y² = Π(x−e_i), e = (−2bm²n², −2bm⁴, −2bn⁴), and whether c = (1, sqf(2b)) lies in the span of the torsion and found points.
- Both-odd, 56 unclosed:
  - 13 have r = R = 1 (ellrank finds no point; its bounds say the rank is 1, which rests on parity). In each, c pairs trivially with all of Sel, so c lies in the 4-Selmer image, which has the same dimension as E(Q)/2E(Q) when the rank is 1. If Sha is finite, c is the class of a rational point, D_c(Q) ≠ ∅, and no pairing argument of any kind can close these ratios. (Conditional; no point found up to effort 8 on 28187:25459.)
  - 43 have r < R (23 with r=0, R=2; 2 with r=0, R=4; 18 with r=1, R=3). Effort 4 changed none. Either the rank is higher (then c may be realized) or Sha has 4-torsion and c lies in 2·Sha[4]; in the second case a 4-descent (Cassels–Tate on Sel⁴) could still close them.
- OP, 66 unclosed: 13 with r = R = 1 (same conditional ceiling) and 53 with r < R.
- Weighted by population: about 7% of survivors look like the conditional ceiling, and about 28% wait on a 4-descent or a better rank bound.
- No unclosed ratio had c in the span of points actually found.

## 6. Structure (remark, not proved)
For a general class s, ⟨c,s⟩ is a product of Hilbert symbols of tangent values at the residues of global points on the norm conics Q_s, Q_m at primes of d and at the split primes of t, m, n. That is a Rédei-symbol-type quantity, which would explain why r27 item 2 found no closed form. Theorem B and its OP analogue are the cases where the relevant global point is explicit.

## 7. How close this is to the whole problem
- With Theorem B, B′ and the OP analogue, a pairing closes a positive share (heuristically) of tier-A survivors, but not almost all.
- About 7% of survivors look like the ceiling in §5: c is (conditionally) the class of a rational point, so the covering curve D_c has rational points and no argument that uses only D_c can exclude these ratios. (A point on D_c is not a magic square; it only removes this obstruction.) Excluding them needs different input (a point-counting / Bombieri–Lang-type argument on the magic-square surface, or a different fibration).
- The 4-descent candidates (§5, second bullet) are the next concrete experiment.

## Next steps
1. Prove the 2-adic term (−1)^{e/4} and the OP Selmer criterion (§3).
2. 4-descent on one r=0, R=2 ratio (e.g. the first in ceiling/rs_e4.txt): if c pairs −1 on Sel⁴, it closes; if the rank turns out 2, it joins the ceiling.
3. Find an explicit point for one r=R=1 ratio (Heegner points are out of reach at this conductor; a 4-covering search might work) to make §5's first bullet unconditional for that ratio.
4. Make §1 rigorous along the sketched route.
