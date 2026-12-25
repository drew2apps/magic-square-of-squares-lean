Written with Claude (an AI model) for this project.

# `reviews/checks/rev3/`: programs of the review REV3

The programs of [review_rev3.md](../../review_rev3.md), the separate AI review (not peer review) of
`experiments/centre_primes/nine_three_primes_squarefree/`, written from that folder's note alone. They are a record:
machine paths are replaced by `<workspace>/` (`<workspace>/tree/` is the repository root; `<workspace>/work/REV3/`
held the review's intermediate files `orbs.json`, `classes.json`, `arr.json`, which `t2.py` and `t3.py` write), so they
do not run from the tree as they are. Exact arithmetic; sympy and cypari2 at the versions of `requirements.txt`.

| Program | What it checks (section of the report) |
|---|---|
| `t2.py` | the enumeration from the definitions: 48 rows, 67,968 matrices, 384 orbits, 39 classes, 177 supports (task 2) |
| `t3.py`, `t3b.py` | rank 2: `K = B·C` for the 28 orbits; no solution with four non-zero steps for the 144 signed arrangements, by Gröbner bases (task 3) |
| `t4.py` | its own checker of the 74 + 54 + 26 certificates, with the mutation switches (tasks 4(c), 4(d)) |
| `t4b.py` | the identity of Lemma R and the norm identity of link 3 on random Gaussian primes (task 4(b)) |
| `t5.py` | the nine curve models: Jacobians, conductors, PARI `ellrank` bounds, torsion, points of small height (task 5(a)) |
| `t5c.py` | the three-term condition of every link-1 orbit with a zero exponent, from its own relation (task 5(c)) |
| `t5f.py` | Lemma D orbit by orbit for the classes (1,1,2,2) and (2,2,1,1) (task 5(c)) |

Not copied here: `t1.py`, `t2b.py`, `t3c.py`, `t5b.py`, `t5d.py`, `t5e.py`, `t5g.py`, `t5h.py`, `t5i.py` (controls and
small variants; the report gives their results).
