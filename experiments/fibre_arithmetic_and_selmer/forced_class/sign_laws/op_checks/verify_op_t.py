# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/op/verify_op_t.py`); copied into the repository by
# INT31 for release 0.9.1; its first argument is now the programs folder (it was <r27>, whose item2/ held the programs); its input d32000b.txt (4 MB, round 29) is not in the repository. Not checked by a person.
"""r30 (AI-written, unreviewed): checks for the OP analogue's local terms in the t-parametrisation.
On Q_r: v + w = f N t, v - w = f a / t (z = 1), the D_c condition becomes 2 N G(t) in Q_v^{*2}, G = N^2 t^4 - 2 a^2 t^2 + a^2,
and L = -f^2 N a (t - 1)^2 / t, so the local term is (-N a t, 2d)_v.
For each ratio and each place in {2} u {p | N}, sample t in Q_p with 2 N G(t) a square and record the set of values of
(-N a t, 2d)_p (should be one value: (-1)^(e/4) at 2, (2/p)_4 at p | d, 1 at p = 5 mod 8 when (2d/p) = 1).
Also: for s0' = (2d, 1, 2d), is D_{s0'}(Q_p) nonempty (x - e1 = 2d sq, x - e2 = sq, x - e3 = 2d sq), sampled.
Usage: python3 -I verify_op_t.py <r27dir> density_out.txt COUNT SEED out.txt"""
import sys, os, random, math
from fractions import Fraction as Fr
sys.path.insert(0, sys.argv[1])
from cassels_own import factor, sqf, hilbert, is_square_p, vp, padic_sqrt
def q4(x, p): return 1 if pow(x % p, (p - 1)//4, p) == 1 else -1
def rand_t(p, rng):
    return Fr(rng.randint(1, p**6) * rng.choice([1, -1])) * Fr(p) ** rng.randint(-3, 3)
def guided_t(p, rng, N, a, m, n):
    """t from the proofs: at 2, Nt^2 -/+ a = 2^(1+nu) A' (nu = v_2 of the even one); at p | N, 2t^2 = 1 + p*(random)."""
    if p == 2:
        ev = n if n % 2 == 0 else m; nu = vp(ev, 2); sg = -1 if n % 2 == 0 else 1
        A = 2**(1 + nu) * (2 * rng.randint(0, 2**20) + 1)
        t2 = Fr(A - sg * a, N)
    else:
        t2 = Fr(1 + p * rng.randint(1, p**3), 2)
    if not is_square_p(t2, p): return None
    return Fr(padic_sqrt(t2, p, 60)) * rng.choice([1, -1])
def rand_x(p, rng, es):
    e = rng.choice(es); return e + Fr(rng.randint(1, p**6) * rng.choice([1, -1])) * Fr(p) ** rng.randint(-8, 30)
rows = [l.split() for l in open(sys.argv[2]) if not l.startswith('H')]
rows = [(int(r[0]), int(r[1])) for r in rows if r[2] == 'OP' and r[3] == 'False']
COUNT, SEED = int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(SEED); rng.shuffle(rows)
out = open(sys.argv[5], 'w'); bad = 0; tot = 0
for m, n in rows[:COUNT]:
    N = m*m + n*n; a = m*m - n*n; fac = factor(N); d = sqf(N); e = m if m % 2 == 0 else n
    es = [-2*N*m*m*n*n, -2*N*m**4, -2*N*n**4]
    five = {p: k for p, k in fac.items() if p % 8 == 5}
    crit = all(pow((2*d) % p, (p - 1)//2, p) == 1 for p in five)
    line = [m, n, 'e/4 mod 2', (e // 4) % 2, 'crit', crit]
    for p in [2] + sorted(fac):
        vals = set(); hits = 0
        for _ in range(4000):
            t = rand_t(p, rng) if _ % 2 else guided_t(p, rng, N, a, m, n)
            if t is None: continue
            G = N*N*t**4 - 2*a*a*t*t + a*a
            if G == 0 or t == 1: continue
            if not is_square_p(2*N*G, p): continue
            hits += 1; vals.add(hilbert(-N*a*t, 2*d, p))
            if hits >= 25: break
        if p == 2: pred = -1 if e % 8 == 4 else 1
        elif fac[p] % 2: pred = q4(2, p)
        elif p % 8 == 5: pred = 1 if pow((2*d) % p, (p-1)//2, p) == 1 else None
        else: pred = 1
        s0 = False
        for _ in range(20000):
            x = rand_x(p, rng, es)
            q = [x - es[0], x - es[1], x - es[2]]
            if 0 in q: continue
            if is_square_p(q[0] / (2*d), p) and is_square_p(q[1], p) and is_square_p(q[2] / (2*d), p): s0 = True; break
        ok = hits > 0 and (pred is None or vals == {pred})
        tot += 1; bad += not ok
        line += ['| p', p, 'k', fac.get(p, 0), 'pts', hits, 'terms', sorted(vals), 'pred', pred, 'D_s0 local pt', s0, 'OK' if ok else 'BAD']
    print(*line, file=out, flush=True)
print('TOTAL places', tot, 'bad', bad, file=out)
