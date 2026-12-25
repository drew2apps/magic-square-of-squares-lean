# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Per-prime root-number audit of R6, R4, R5 and of every local claim in rankstones S1/S1b, on adversarial tau.
# For each tau: factor the small forms (r, s, r+-s, N, a, b, P8+-) -> the primes of bad reduction (plus 2, 3); then PARI
# ellrootno(E, p) and elllocalred(E, p) at each, for all ten curves.
import sys, json, random, math, time, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs, forms
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
def primes_of(R, S):
    ps = {2, 3}
    for v in forms(R, S).values():
        v = abs(v)
        if v > 1:
            for p in pari.factor(v)[0]: ps.add(int(p))
    return sorted(ps)
def v_(p, x):
    x = abs(int(x)); k = 0
    if x == 0: return 99
    while x % p == 0: x //= p; k += 1
    return k
def audit(R, S):
    C = {k: pari.ellinit(c) for k, c in coeffs(R, S).items()}
    ps = primes_of(R, S)
    f = forms(R, S); ab = f['a']*f['b']; k2 = v_(2, R*S)
    bad = []
    W = {k: -1 for k in C}            # infinity
    loc = {}
    for p in ps:
        w = {k: int(pari.ellrootno(E, p)) for k, E in C.items()}
        for k in C: W[k] *= w[k]
        pair = {nm: w[(nm, 1)]*w[(nm, -1)] for nm in ('M4a', 'M6', 'M4c', 'M4e', 'M4b')}
        loc[p] = pair
        r6 = pair['M4a']*pair['M6']
        if p == 2:
            if pair['M4a'] != -1: bad.append(('M4a pair at 2', pair['M4a']))
            if pair['M6'] != 1: bad.append(('M6 pair at 2', pair['M6']))
            if pair['M4c'] != 1 or pair['M4e'] != 1 or pair['M4b'] != -1: bad.append(('S1b 2-adic pairs', pair))
            # finer claims: M6^{+2ab} split multiplicative (w2 = -1), M6^{-2ab} w2 = -1
            if w[('M6', 1)] != -1 or w[('M6', -1)] != -1: bad.append(('M6 w2 each -1', w[('M6', 1)], w[('M6', -1)]))
            if k2 == 1:
                c6 = int(C[('M4a', 1)][10]); c6p = c6 // 2**v_(2, c6)
                rule = 1 if c6p % 4 == 3 else -1
                if w[('M4a', 1)] != rule: bad.append(('KD row rule M4a+', w[('M4a', 1)], rule))
        else:
            if r6 != 1: bad.append(('R6 odd p', p, pair))
        if p == 3:
            for nm in ('M4a', 'M6', 'M4b'):
                if pair[nm] != -1: bad.append(('pair at 3 != -1', nm, pair[nm]))
            for nm in ('M4c', 'M4e'):
                for e in (1, -1):
                    f3 = int(pari.elllocalred(C[(nm, e)], 3)[0])
                    if f3 != 0: bad.append(('not good at 3', nm, e, f3))
    glob = {k: W[k] for k in C}
    R6 = glob[('M4a', 1)]*glob[('M4a', -1)]*glob[('M6', 1)]*glob[('M6', -1)]
    wK = {nm: glob[(nm, 1)]*glob[(nm, -1)] for nm in ('M4a', 'M6', 'M4c', 'M4e', 'M4b')}
    sab = 1 if ab > 0 else -1
    if R6 != -1: bad.append(('R6 global', R6))
    if wK['M4c']*wK['M4e'] != sab: bad.append(('R4', wK['M4c']*wK['M4e'], sab))
    if wK['M4a']*wK['M4c']*wK['M4b'] != 1: bad.append(('R5', wK))
    return bad, glob
def pick(kind, rng):
    while True:
        if kind == 'small': R, S = rng.randrange(-300, 301), rng.randrange(-300, 301)
        elif kind == 'v2big': k = rng.randrange(2, 11); R, S = rng.randrange(1, 3000, 2), 2**k*rng.randrange(1, max(3, 3000 >> k), 2)
        elif kind == 'v2one': R, S = rng.randrange(1, 3000, 2), 2*rng.randrange(1, 1500, 2)
        elif kind == 'pow2': k = rng.randrange(1, 12); R, S = 2**k, rng.randrange(1, 3000, 2)
        elif kind == 'pow3': k = rng.randrange(1, 8); R, S = 3**k, rng.randrange(1, 3000)
        elif kind == 'v3big':  # r - s or r + s divisible by a high power of 3
            k = rng.randrange(2, 8); S = rng.randrange(1, 300); R = S + 3**k*rng.randrange(1, 4)*rng.choice([1, -1])
        elif kind == 'near': S = rng.randrange(1, 1000); R = S + rng.choice([1, -1, 2*S + 1, 2*S - 1, 3*S, -3*S])
        elif kind == 'swap': S = rng.randrange(1, 3000); R = rng.randrange(1, S + 1)
        elif kind == 'neg': R, S = -rng.randrange(1, 3000), rng.randrange(1, 3000)
        if S == 0 or R == 0 or abs(R) == abs(S): continue
        if math.gcd(R, S) != 1 or (R - S) % 2 == 0: continue
        return R, S
if __name__ == '__main__':
    kinds = sys.argv[1].split(','); n = int(sys.argv[2]); seed = int(sys.argv[3]); tl = float(sys.argv[4])
    rng = random.Random(seed); t0 = time.time(); cnt = {}; nbad = 0
    out = open(f'rp_w_{seed}.jsonl', 'w')
    i = 0
    while i < n and time.time() - t0 < tl:
        kind = kinds[i % len(kinds)]; R, S = pick(kind, rng); i += 1
        try:
            bad, glob = audit(R, S)
        except Exception as ex:
            print('ERR', R, S, ex, flush=True); continue
        cnt[kind] = cnt.get(kind, 0) + 1
        if bad: nbad += 1; print('BAD', R, S, bad, flush=True)
        out.write(json.dumps({'r': R, 's': S, 'kind': kind, 'bad': [str(x) for x in bad]}) + '\n'); out.flush()
    print('done', cnt, 'fibres with a violation:', nbad, round(time.time() - t0), 's', flush=True)
