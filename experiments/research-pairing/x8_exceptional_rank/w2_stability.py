import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
# Written by an AI model (X8), not read by a person.
# Does the 2-adic image W_2 of y^2 = x(x+a^2)(x-b^2) depend only on (a, b) mod 2^N?  Test N = 3, 4, 5.
import sys, random
sys.path.insert(0, str(_I16A_HERE))
import explicit_selmer as X
rnd = random.Random(7)
for N in (3, 4, 5):
    seen = {}; bad = 0
    for _ in range(3000):
        a = rnd.randrange(1, 10**6, 2); b = rnd.randrange(1, 10**6, 2)
        X._W2cache.clear()
        w = tuple(sorted(X.W2(a, b, N=20, seed=rnd.randrange(10**9))))
        key = (a % 2**N, b % 2**N)
        if key in seen and seen[key] != w: bad += 1
        seen.setdefault(key, w)
    print("N", N, "classes", len(seen), "conflicts", bad, "distinct images", len(set(seen.values())))
