# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# KD Appendix A rows used by S1b, checked against PARI ellrootno(E, 2) on random curves (v2(c6) < 80, below the
# PARI bug): rows (0, >=6, 2): c4' = 1 (4): +1 iff c4' + 4 c_{6,4} = 5 or 9 (16); c4' = 3 (4) and C6 != 4: -1.
# Row (>=4, 3, 2): +1 iff c6' = 3 (4). Curves built as y^2 = x^3 - 27 c4 x - 54 c6 from admissible (c4, c6) with the
# target valuations (non-minimal models included), random odd parts.
import random, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def v2(x):
    x = abs(int(x)); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
def triple(c4, c6, D):
    vD, v6, v4 = v2(D), v2(c6) if c6 else 999, v2(c4) if c4 else 999
    m = min(vD // 12, v6 // 6, v4 // 4); return (vD - 12*m, v6 - 6*m, v4 - 4*m), m
rng = random.Random(21); stats = {}; bad = []
tries = 0
while tries < 400000 and sum(stats.values()) < 3000:
    tries += 1
    a = [rng.randrange(-2**12, 2**12) for _ in range(5)]
    sc = rng.choice([1, 2, 4, 8])
    a = [a[0]*sc, a[1]*sc**2, a[2]*sc**3, a[3]*sc**4, a[4]*sc**6]
    try:
        E = pari.ellinit(a)
    except Exception: continue
    c4, c6, D = int(E[9]), int(E[10]), int(E[11])
    if D == 0 or c6 == 0 or c4 == 0: continue
    (CD, C6, C4), m = triple(c4, c6, D)
    if v2(c6) >= 80: continue
    c4p = c4 // 2**v2(c4); c6p = c6 // 2**v2(c6)
    if (CD, C4) == (0, 2) and C6 >= 6:
        c64 = c6 // 2**(v2(c6) - C6 + 4)
        if c4p % 4 == 1: rule = 1 if (c4p + 4*c64) % 16 in (5, 9) else -1
        else: rule = -1
        row = '(0,>=6,2)'
    elif CD >= 4 and (C6, C4) == (3, 2):
        rule = 1 if c6p % 4 == 3 else -1; row = '(>=4,3,2)'
    else: continue
    w = int(pari.ellrootno(E, 2))
    stats[row] = stats.get(row, 0) + 1
    if w != rule: bad.append((row, a))
print('rows tested:', stats, 'mismatches:', len(bad), bad[:3], 'tries', tries)
