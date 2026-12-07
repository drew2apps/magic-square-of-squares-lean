# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# Non-family ratios with c in Sel^2: pair c with every element of an own-computed Sel^2 basis.
# Groups: OPP (opposite parity, 4 | mn, P5), E (odd-odd, some p = 5 mod 8 to even power),
# CTRL_N2 (odd-odd, N square: c trivial), CTRL_B2 (b square, i.e. Pythagorean m:n).
import sys, random, time, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cas import *
seed = int(sys.argv[1]); per = int(sys.argv[2]); out = sys.argv[3]
rng = random.Random(seed)
def group(m, n):
    b = m*m + n*n
    fac = {int(p): int(e) for p, e in zip(*pari.factor(b))} if b > 1 else {}
    p5 = all(e % 2 == 0 for p, e in fac.items() if p % 8 == 5)
    if (m - n) % 2:
        if math.isqrt(b)**2 == b: return 'CTRL_B2'
        return 'OPP' if (p5 and (m*n) % 4 == 0) else None
    N = b // 2
    if math.isqrt(N)**2 == N: return 'CTRL_N2'
    if not p5: return None
    if any(p % 8 == 5 for p in fac): return 'E'
    return 'F'
want = {'OPP': per, 'E': per, 'CTRL_N2': 6, 'CTRL_B2': 6}
got = {k: 0 for k in want}
f = open(out, 'w')
f.write('group\tm\tn\tdimSel\tc_in_Sel\tpairings(c,basis)\tconsistent\ts0_in_Sel\t<c,s0>\tB_prime_pred\n')
# controls from parametrisations
ctrl = []
for (u, v) in [(2, 1), (3, 2), (4, 1), (4, 3), (5, 2), (5, 4), (6, 1), (7, 4)]:
    ctrl.append((u*u - v*v, 2*u*v) if u*u - v*v > 2*u*v else (2*u*v, u*u - v*v))  # b square
for (x, y) in [(5, 0), (13, 0), (25, 0), (17, 0), (29, 0), (37, 0)]:
    pass
# N square: m^2 + n^2 = 2 k^2 with m, n odd: (m, n) = (|u^2 - v^2 + 2uv|, |u^2 - v^2 - 2uv|)
for (u, v) in [(2, 1), (3, 2), (4, 1), (4, 3), (5, 2), (5, 4), (6, 5)]:
    a1 = abs(u*u - v*v + 2*u*v); a2 = abs(u*u - v*v - 2*u*v)
    ctrl.append((max(a1, a2), min(a1, a2)))
queue = ctrl[:]
tries = 0
while any(got[k] < want[k] for k in want) and tries < 200000:
    tries += 1
    if queue: m, n = queue.pop(0)
    else:
        m = rng.randrange(3, 400); n = rng.randrange(1, m)
    if math.gcd(m, n) != 1 or m == n: continue
    g = group(m, n)
    if g not in want or got[g] >= want[g]: continue
    th = Eprime(m, n); b = m*m + n*n
    c = (1, sqf(2*b), sqf(2*b))
    try:
        sel, S = selmer2(th, rng)
    except RuntimeError as e:
        continue
    span = span_classes(sel)
    cin = c in span
    if not cin and g != 'CTRL_B2':
        continue
    got[g] += 1
    vals = []; cons = True
    if cin:
        for sb in sel:
            v, info = pairing(th, c, sb, rng)
            vals.append(v); cons = cons and isinstance(info, dict) and info['consistent']
    s0 = None; v0 = None; pred = None
    if b % 2 == 0:
        d = sqf(b // 2); s0 = (d, 1, d)
        if cin and s0 in span:
            v0, info = pairing(th, c, s0, rng)
            r_, s_ = (m + n)//2, (m - n)//2
            if r_ % 2 == 0: r_, s_ = s_, r_
            fac = {int(p): int(e) for p, e in zip(*pari.factor(b // 2))}
            pred = 1
            for p, e in fac.items():
                if p % 8 == 1 and pow(2, (p-1)//4, p) != 1: pred *= (-1)**e
    f.write(f'{g}\t{m}\t{n}\t{len(sel)}\t{cin}\t{vals}\t{cons}\t{(s0 in span) if s0 else None}\t{v0}\t{pred}\n'); f.flush()
print(got)
