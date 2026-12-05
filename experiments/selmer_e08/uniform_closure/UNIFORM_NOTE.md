# Can 2-descent close an infinite family of ratios uniformly?

Written by an AI model (Claude) on 4 Dec 2026. Not read by a person. Tier D. Every computation used one program
(PARI/GP 2.15.4, ellrank 2-descent upper bounds). This was a timeboxed bet; it did not pay off.

## Question

A ratio m:n is closed as soon as one of the four generic-rank-0 Lemma F quotients (E08, ELU, E', E'') has rank 0
there. Is there an explicit infinite family of admissible ratios on which 2-descent proves rank 0 for one of them,
uniformly? That would be the first closure beyond ratio-by-ratio. [I25/REF25: by 2-descent; infinite families of ratios are already excluded by congruence laws, e.g. `IsMSS.edge_norm` and the 484 residue classes of `G1Full`; no prior-art search was made.]

## Data (closure_summary.txt)

Admissible = gcd 1, m - n odd, 4 | mn, edge-norm law. "Closed" = some quotient has 2-descent upper bound 0.

| sample | ratios | closed | share |
|---|---|---|---|
| every admissible ratio, m < 60 | 198 | 114 | 0.58 |
| random, m in [1000, 2000) | 120 | 56 | 0.47 |
| random, m in [10^4, 2·10^4) | 120 | 50 to 82 | 0.42 to 0.68 |
| random, m in [10^5, 2·10^5) | 120 | 50 to 102 | 0.42 to 0.85 |

The ranges come from ellrank calls on E' and E'' that ran out of memory; 59 of 176 were rerun with a larger stack
(redo.out) before the run was stopped. The lower ends are firm.

## Why the bet stalls

1. Never all ratios: about 1/16 have all four root numbers -1 (parity_barrier/), and many more have even Selmer
   rank >= 2 on every quotient. At these sizes 2-descent leaves roughly 15% to 60% open.
2. An infinite family closed by one argument needs the 2-Selmer conditions to hold uniformly. Those conditions are
   congruence and quadratic-residue conditions at every odd prime of m, n, m - n, m + n and m^2 + n^2. A family with
   that control would need those five forms to take values with prescribed factorisations infinitely often, a
   Schinzel-type statement that is open. The earlier E08 Selmer-matrix analysis found only a family the Lean
   development already excludes; nothing here changes that.
3. What the data suggest instead: a positive proportion (roughly 40% or more) of ratios is closed by 2-descent at
   every size tried. Proving a positive proportion would need Selmer-distribution results for a thin one-parameter
   family with varying j-invariant, which are not known as far as I can tell.

## Conclusion

No uniform family found. The useful outputs are the measured closure share and the reason it cannot reach 1.
This does not change any census count.

## Files

selscan.gp/selscan.out (exhaustive, stopped at m = 60), selsamp3/4/5.gp and .out (random samples),
redo.gp/redo.out (partial rerun), summary.py and closure_summary.txt, formula.gp (helper, copied from
parity_barrier/), SHA256SUMS. Run gp scripts with `gp -q FILE.gp < /dev/null` and summary.py with
`python3 -I -B summary.py`, from this folder.
