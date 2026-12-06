> **Reading order (run 13): read `NOTES.md` of this folder and the review (`reviews/review_z21.md`) first; this
> file is committed unchanged apart from this line.**

# Round 12, priority A: an independent brute force of SECOND_DESCENT_CHAIN step 3

Written by an AI model (Claude, long-running session); not read by a person. **Experiment, not counted; tier D.**
Nothing here changes the census. No PARI anywhere in this folder (Python integers, numpy, sympy 1.14.0 for factoring
and listing primes).

## Result

At all nine ratios (195,28), (223,167), (440,279), (609,200), (627,364), (719,161), (809,409), (861,620), (991,263),
for both systems, the primitive pairs modulo p^N at every prime p ≤ 200 and every bad prime leave **exactly the two
degenerate tuples**: computed (exact), as an enumeration, given the exponent argument below.

Compared with the repository's programs at the same bounds (`local_bf_compare.txt`, `# matches`):

- **four classes** (α0, α8, (1+i)γL, (1+i)γU, rational classes) against `scripts/census/cover_descent/tuple_descent.py magic m,n 200`:
  - the same two tuples at all nine, after a class map;
  - the map is derived from the forms and checked coefficient by coefficient: tuple_descent's GL is i·conj((1+i)γL), so
    its dL is squarefree(2 dL); its F8 is conj(α8), with the same class.
- **five classes** (α0, α8, γ4, γL, γU over ℚ(i)) against `scripts/census/second_descent/indep_class.py --pmax=200`:
  - the same count after every prime where the count changes, at all nine ratios;
  - the same two survivors as square classes of ℚ(i).
  - The last change is at 37, 37, 41, 29, 37, 41, 29, 37, 37 (in the order above), as the prose says.
- The four-class step needs larger primes: its last change is at 61, 61, 41, 53, 41, 41, 53, 37, 41.

Nothing differs.

## How (written from the prose only)

`local_bf.py` was written from SECOND_DESCENT_CHAIN.md step 3, LAST_PAIR.md §§12, 14 and GAUSS_DESCENT.md §1, before
reading any of the programs it is compared with. It shares no code with them; the docstring has the full argument.

- Every primitive (u, v) mod p^N is λ·(t, 1) or λ·(1, w) (p | w) with λ a unit. λ runs over representatives of
  Z_p*/Z_p*² (the unit scaling is built in), since multiplying by μ² changes no class.
- **The exponent N, and why it makes each prime's allowed set exact rather than only sound:**
  - p = 2: N = max(4, ⌈(w_max + 5)/2⌉), where w_max bounds v_π(ℓ(u, v)) through the resultant of ℓ and its
    conjugate. A unit ≡ 1 mod π⁵ is a square.
  - odd p inert in ℚ(i): N = max_j v_p(R_j) + 1.
  - odd p split: N = c_p + 1, from the two linear factors over Z_p.
- **Large p^N (521³, 641³, 1061³; 1481², 991², …):** a disc of level k < N is kept whole when every form has
  valuation < k at its centre at every place above p, so its class is constant on the disc. Otherwise it is cut into
  p sub-discs, down to level N.
  - The self-test checks this partition against the full list of pairs at every odd prime ≤ 200 and every bad prime
    with p^N ≤ 5·10⁷, in both systems, for (195,28), (440,279) and (861,620): the same class tuples at 46, 46 and 47
    primes.
- **Further self-tests (`local_bf_selftest.txt`):**
  - lemma sq against a list of all squares;
  - the scaled enumeration against a literal one;
  - GAUSS_DESCENT.md §3's counts for (820,799) and (889,320).
- The mutation run (`local_bf_mutation.txt`) takes out the unit scaling (λ = 1 only):
  - The end result at the nine ratios does not change, because the degenerate points need no unit.
  - Prime by prime, the unscaled set misses class tuples of true primitive pairs at 46 of 76 (ratio, system, prime)
    tried, roughly half of each set. So the scaling is needed for soundness in general, as LAST_PAIR.md §12 says.

## Files and times

| file | what | time |
|---|---|---|
| `local_bf.py --selftest` | `local_bf_selftest.txt` | 102 s |
| `local_bf.py four` | `local_bf_four.txt` | 100 s |
| `local_bf.py five` | `local_bf_five.txt` | 124 s |
| `local_bf.py --mutation` | `local_bf_mutation.txt` | 114 s |
| `local_bf_compare.py` | `local_bf_compare.txt` (runs tuple_descent.py and indep_class.py) | 105 s |

Times are on a 4-core machine shared with three I8 workers (load about 5). Every script prints `# matches` or
`# DIFFERS` against its committed output and writes only with `--write`.

Proposed CI lines, with `hm`:

```
python3 -I experiments/census/local_step_exhaustion/local_bf.py --selftest
python3 -I experiments/census/local_step_exhaustion/local_bf.py four
python3 -I experiments/census/local_step_exhaustion/local_bf.py five
python3 -I experiments/census/local_step_exhaustion/local_bf_compare.py
```

`--mutation` is not proposed for CI.
