# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Constructed curves in the KD rows used by S1/S1b (controlled C_Delta, C6, m, random odd parts), vs PARI ellrootno(E,2).
# E: y^2 = x^3 - 27 c4 x - 54 c6 (invariants 6^4 c4, 6^6 c6; the 2-adic reduced triple is that of (c4, c6)).
import random, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def v2(x):
    x = abs(int(x)); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
rng = random.Random(22); stats = {}; bad = []
def rule_row1(c4, c6, C6):
    c4p = c4 // 2**v2(c4); c64 = c6 // 2**(v2(c6) - C6 + 4)
    if c4p % 4 == 1: return 1 if (c4p + 4*c64) % 16 in (5, 9) else -1
    return -1
for it in range(4000):
    m = rng.randrange(0, 5)
    if it % 2 == 0:   # row (0, C6 >= 6, 2)
        C6 = rng.randrange(6, 50); u4 = rng.randrange(1, 10**8, 2)*rng.choice([1, -1]); u6 = rng.randrange(1, 10**8, 2)*rng.choice([1, -1])
        c4 = 2**(2 + 4*m)*u4; c6 = 2**(C6 + 6*m)*u6; row = '(0,>=6,2)'
        if v2(c4**3 - c6**2) != 6 + 12*m: continue
        rule = rule_row1(c4, c6, C6)
    else:             # row (C_D >= 4, 3, 2)
        CD = rng.randrange(4, 40); K = CD + 3
        u6 = rng.randrange(1, 10**8, 2)*rng.choice([1, -1])
        e = pow(3, -1, 2**(K - 2)); u4 = pow(u6*u6 % 2**K, e, 2**K)
        assert (u4**3 - u6*u6) % 2**K == 0
        u4 = u4 + 2**CD*rng.randrange(1, 99, 2) + 2**K*rng.randrange(0, 10**6)
        c4 = 2**(2 + 4*m)*u4; c6 = 2**(3 + 6*m)*u6; row = '(>=4,3,2)'
        if v2(c4**3 - c6**2) != 6 + 12*m + CD: continue
        rule = 1 if (c6 // 2**v2(c6)) % 4 == 3 else -1
    E = pari.ellinit([0, 0, 0, -27*c4, -54*c6])
    w = int(pari.ellrootno(E, 2))
    stats[row] = stats.get(row, 0) + 1
    if w != rule: bad.append((row, c4, c6))
print('constructed curves per row:', stats, 'mismatches with the KD rule:', len(bad), bad[:3])
