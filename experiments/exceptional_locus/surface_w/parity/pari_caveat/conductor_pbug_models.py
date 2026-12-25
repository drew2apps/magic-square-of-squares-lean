# Written with Claude (an AI model), 23 December 2026 (UTC), by the conductor of this research (a second run of rev_parity's finding F-TOOL); copied by INT094, unchanged otherwise.
# Conductor's independent check (Written with Claude (an AI model)): is ellrootno(E,2) model-invariant at large v2(c6)?
import random, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
rng = random.Random(7); out = {}
for v6 in list(range(58, 72)) + [126, 127, 128, 129, 130]:
    bad = 0; n = 0
    for it in range(6):
        u4 = rng.randrange(1, 10**6, 2)*rng.choice([1, -1]); u6 = rng.randrange(1, 10**6, 2)
        c4 = 4*u4; c6 = 2**v6*u6
        E = pari.ellinit([0, 0, 0, -27*c4, -54*c6])
        w0 = int(pari.ellrootno(E, 2))
        ws = set([w0])
        for k in range(4):
            r, s, t = rng.randrange(-50, 50), rng.randrange(-5, 5), rng.randrange(-50, 50)
            E2 = pari.ellchangecurve(E, [1, r, s, t])
            ws.add(int(pari.ellrootno(E2, 2)))
        # 2-adically closer curve: c6 + 2^400 (same Q_2 class by local constancy for fixed c4, Delta valuation)
        E3 = pari.ellinit([0, 0, 0, -27*c4, -54*(c6 + 2**400)])
        ws.add(int(pari.ellrootno(E3, 2)))
        # model with c6 -> 0 limit point approximated: c6 replaced by 2^v6*u6 with larger v (should stay same once v>=C)
        n += 1; bad += (len(ws) > 1)
    out[v6] = (bad, n)
print(out)
