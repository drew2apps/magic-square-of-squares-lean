# Written by an AI model (ms), not read by a person.
# The ten genus-1 quotients y^2 = F_i(t) F_j(t) of the fibre over m:n (B-model forms with x = m/n, t = u/v,
# cleared to integer quartics in t), their rank bounds by PARI ellrank, for the six open on-locus rows and for
# closed on-locus rows of the same block; and over the Pythagorean family m = s^2 - 1, n = 2s (specialisations).
import sys, random, itertools, cypari2
pari = cypari2.Pari(); pari.allocatemem(1500*10**6)
def forms(m, n):
    t = pari('t')
    return {'0': m*m + n*n*t*t, '8': n*n + m*m*t*t, 'L': (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2,
            'U': (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, '4': 2*(m*m+n*n)*(t*t+1)}
PAIRS = list(itertools.combinations('08LU4', 2))
def ranks(m, n, effort=1):
    F = forms(m, n); out = {}
    for i, j in PAIRS:
        q = F[i]*F[j]
        try:
            E = pari.ellinit(pari.ellfromeqn(pari('y')**2 - q))
            r = pari.ellrank(E, effort)
            out[i+j] = (int(r[0]), int(r[1]))
        except Exception as e:
            out[i+j] = ('err',)
    return out
mode = sys.argv[1]
if mode == 'open':
    rows = [l.rstrip('\n').split('\t') for l in open(__import__('pathlib').Path(__file__).resolve().parents[4] / 'experiments' / 'census_extended' / 'extended_table' / 'CENSUS_EXTENDED.tsv') if l[0].isdigit()]
    OPEN = [(11165, 7548), (12201, 7360), (12204, 9853), (13348, 3795), (13899, 1180), (12703, 2767)]
    random.seed(3)
    closed = [(int(r[0]), int(r[1]), r[4]) for r in rows if r[2] in ('square', 'twice') and 11000 < int(r[0]) <= 14000 and r[4] != 'open']
    sample = random.sample(closed, 12)
    for (m, n) in OPEN:
        rk = ranks(m, n); print("OPEN   (%d,%d): " % (m, n), {k: v for k, v in rk.items()}, flush=True)
    for (m, n, step) in sample:
        rk = ranks(m, n); print("closed (%d,%d) by %s: " % (m, n, step), {k: v for k, v in rk.items()}, flush=True)
else:
    for s in [2, 3, 4, 5, 7, 8, 11, 13, 17, 19]:
        m, n = s*s - 1, 2*s
        from math import gcd
        g = gcd(m, n); m //= g; n //= g
        rk = ranks(m, n); print("Pythagorean s=%d (m,n)=(%d,%d):" % (s, m, n), rk, flush=True)
