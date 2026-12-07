# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1); REV-B's cas.py is now read from ../revb. Not checked by a person.
# REV-L: does <c, s_delta> depend only on (d, delta) (r31 Conjecture R2 as stated), or also on the class (r32 Prop R')?
# Fix d = p1*p2 (primes = 1 mod 8); enumerate primitive classes with N = d*f^2 (f odd, primes = 1 mod 4), r odd, s = 0 mod 4;
# pair c with every ELS s_delta (REV-B pairing) and group the values by (d, delta).
import sys, random, math, json
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'revb'))
from cas import pari, sqf, els, pairing, Eprime
rng = random.Random(int(sys.argv[1])); out = open(sys.argv[2], 'w')
P8 = [p for p in range(17, 500) if pari.isprime(p) and p % 8 == 1]
ds = [p*q for i, p in enumerate(P8) for q in P8[i+1:] if p >= 41 and pow(p, (q-1)//2, q) == 1][:8]
print('d list', ds)
fs = [f for f in range(1, 150, 2) if all(int(p) % 4 == 1 for p in pari.factor(f)[0])] if True else []
res = {}
for d in ds:
    p1, p2 = [int(x) for x in pari.factor(d)[0]]
    for f in fs:
        N = d * f * f
        if N % 8 != 1: continue
        # primitive representations N = r^2 + s^2, r odd, s = 0 mod 4
        reps = []
        for s in range(4, math.isqrt(N) + 1, 4):
            r2 = N - s*s; r = math.isqrt(r2)
            if r*r == r2 and r % 2 == 1 and math.gcd(r, s) == 1: reps.append((r, s))
        for (r, s) in reps:
            m, n = r + s, abs(r - s)
            th = Eprime(m, n); c = (1, d, d)
            for dl in (p1, p2):
                sd = (dl, 1, dl)
                ok, _ = els(th, sd, rng)
                if not ok: continue
                v, info = pairing(th, c, sd, rng)
                q4 = 1 if pow(2, (dl - 1)//4, dl) == 1 else -1
                row = {'d': d, 'delta': dl, 'f': f, 'r': r, 's': s, 'm': m, 'n': n, 'pair': v, 'q4_2_delta': q4,
                       'theoremB_sign': (-1)**((s//4) % 2), 'consistent': info['consistent'] if isinstance(info, dict) else info}
                out.write(json.dumps(row) + '\n'); out.flush()
                res.setdefault((d, dl), []).append(v * q4)
for k, v in sorted(res.items()):
    print(k, 'values of <c,s_delta>*(2/delta)_4 over classes:', sorted(set(v)), 'n =', len(v))
