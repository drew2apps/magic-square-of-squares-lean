# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/op/s0_local.py`); copied into the repository by
# INT31 for release 0.9.1; its first argument is now the programs folder (it was <r27>, whose item2/ held the programs). Not checked by a person.
"""r30 (AI-written, unreviewed): where does s0' = (2d, 1, 2d) fail to be locally solvable?
For each m:n, for each place p in {2} u primes of 2 N a m n (and infinity), search x in Q_p with
x - e1 in 2d Q_p^2, x - e2 in Q_p^2, x - e3 in 2d Q_p^2 (e = (-2Nm^2n^2, -2Nm^4, -2Nn^4)).
Usage: python3 -I s0_local.py <r27dir> TRIES m:n ..."""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, sys.argv[1])
from cassels_own import factor, sqf, is_square_p, vp
T = int(sys.argv[2]); rng = random.Random(5)
for arg in sys.argv[3:]:
    m, n = map(int, arg.split(':')); N = m*m + n*n; a = m*m - n*n; d = sqf(N); fac = factor(N)
    es = [-2*N*m*m*n*n, -2*N*m**4, -2*N*n**4]
    places = sorted(set(factor(2*N*abs(a)*m*n)))
    res = {}
    # real place: need x - e1, x - e3 > 0 (2d > 0) and x - e2 > 0: x > max(e)
    res['inf'] = True
    for p in places:
        ok = False
        for _ in range(T):
            e = rng.choice(es); x = e + Fr(rng.randint(1, p**6) * rng.choice([1, -1])) * Fr(p) ** rng.randint(-8, 40)
            q = [x - es[0], x - es[1], x - es[2]]
            if 0 in q: continue
            if is_square_p(q[0] / (2*d), p) and is_square_p(q[1], p) and is_square_p(q[2] / (2*d), p): ok = True; break
        res[p] = ok
    five = {p: (k, pow((2*d) % p, (p-1)//2, p) == 1) for p, k in fac.items() if p % 8 == 5}
    print(arg, 'N', '*'.join('%d^%d' % kv for kv in sorted(fac.items())), 'p=5mod8 (exp, (2d/p)=1):', five, 'locally solvable:', res, flush=True)
