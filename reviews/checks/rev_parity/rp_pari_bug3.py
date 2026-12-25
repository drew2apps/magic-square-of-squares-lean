# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Is the PARI 2.17.4 ellrootno(E, 2) anomaly generic? Constructed curves in KD row (0, C6 >= 6, 2) with v2(c6) = 60..150.
# Mathematical control: for fixed c4 and c6 -> 0 2-adically the Q_2-class is eventually constant (local constancy), and
# the KD rule gives the same sign for every C6 >= 6. Report v2(c6) values where PARI disagrees with the KD rule.
import random, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def v2(x):
    x = abs(int(x)); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
rng = random.Random(23); badv = {}
for v6 in range(60, 151):
    for it in range(6):
        m = 0; u4 = rng.randrange(1, 10**6, 2)*rng.choice([1, -1]); u6 = rng.randrange(1, 10**6, 2)
        c4 = 4*u4; c6 = 2**v6*u6; C6 = v6
        c4p = u4; c64 = c6 // 2**(v6 - C6 + 4)
        rule = (1 if (c4p + 4*c64) % 16 in (5, 9) else -1) if c4p % 4 == 1 else -1
        w = int(pari.ellrootno(pari.ellinit([0, 0, 0, -27*c4, -54*c6]), 2))
        if w != rule: badv[v6] = badv.get(v6, 0) + 1
print('v2(c6) of the constructed (c4, c6) where PARI != KD rule (count of 6):', badv)
