"""Written by an AI model, not read by a person.

ck_pseudo_more.py: the pseudo-instance test of ck_pseudo.py (same code, same checks, P = 43, primes <= 3000) on six
more degenerate base ratios, with fewer ratios each (60 of family A, 40 of family B):
    square type: (15, 8) at (1, 1); (21, 20) at (-1, 1); (120, 119) at (1, 1);
    twice-square type: (17, 7) at (1, 0); (23, 7) at (0, 1); (41, 1) at (0, 1).
See the docstring of ck_pseudo.py for what is checked.  For these bases the two-sided closed forms are the
reviewer's CK-C (REVIEW_M1.md section 3); at the octic primes only Lemma M1-B (one-sided) is compared.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_pseudo_more.py   (about 4 min)
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_pseudo as C

BASES = [((15, 8), [(1, 1)], 60, 40), ((21, 20), [(-1, 1)], 60, 40), ((120, 119), [(1, 1)], 60, 40),
         ((17, 7), [(1, 0)], 60, 40), ((23, 7), [(0, 1)], 60, 40), ((41, 1), [(0, 1)], 60, 40)]
ok = True
for b in BASES:
    ok &= C.run(*b)
print('# matches' if ok else '# DIFFERS')
