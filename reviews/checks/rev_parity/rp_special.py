# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Full per-prime audit (rp_w.audit) on special tau: a = +-1 or b = +-1 (Pell families), r - s = +-1, s = +-1,
# N prime, r or s = 3^k or 2^k exactly, both signs and orders; plus P in 2E(K) (b3box's P_M = 2H) on a few tau.
import sys, math, cypari2
sys.path.insert(0, '.')
from rp_w import audit
pari = cypari2.Pari()
taus = set()
# Pell: (r+s)^2 - 2 s^2 = +-1  -> a = +-1;  (r-s)^2 - 2 s^2 = +-1 -> b = +-1
x, y = 1, 1
for _ in range(12):
    for (u, v) in [(x, y)]:
        for sg in (1, -1):
            taus.add((u - v, v)); taus.add((u + v, v)); taus.add((sg*(u - v), -v))
    x, y = x + 2*y, x + y
for R in range(2, 400): taus.add((R, 1)); taus.add((R, R - 1)); taus.add((1, R))
for k in range(1, 12): taus.add((2**k, 1)); taus.add((1, 2**k)); taus.add((3**min(k, 7), 2)); taus.add((2, 3**min(k, 7)))
for R in range(1, 120):
    for S in range(1, 120):
        if pari.isprime(R*R + S*S) and R*R + S*S > 1000: taus.add((R, S))
taus = [(R, S) for R, S in taus if R*S*(R*R - S*S) != 0 and math.gcd(R, S) == 1 and (R - S) % 2 == 1]
nb = 0
for R, S in taus:
    bad, _ = audit(R, S)
    if bad: nb += 1; print('BAD', R, S, bad)
print('special tau audited:', len(taus), 'with a violation:', nb)
