# Written by an AI model (Claude), 4 Dec 2026; not read by a person.
# Sanity test of descent2.py on congruent-number curves y^2 = x^3 - N^2 x = x(x - N)(x + N),
# whose 2-Selmer dimensions are classical: dim Sel_2 = 2 + rank + dim Sha[2]:
# N = 1, 2, 3: 2 (rank 0); N = 5, 6, 7: 3 (rank 1); N = 34: 4 (rank 0, Sha[2] = (Z/2)^2).
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from descent2 import selmer
expect = {1: 2, 2: 2, 3: 2, 5: 3, 6: 3, 7: 3, 34: 4}
print("# Written by an AI model (Claude), 4 Dec 2026; not read by a person. Output of selftest_descent.py.")
ok = True
for N, d0 in expect.items():
    d, _ = selmer((0, N, -N))
    print(f"N = {N}: dim Sel_2 = {d}, classical value {d0}, {'agree' if d == d0 else 'DISAGREE'}")
    ok &= d == d0
print("all agree" if ok else "DISAGREEMENT")
