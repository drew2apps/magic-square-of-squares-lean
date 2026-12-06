"""Written by an AI model, not read by a person.

CK2_heights.py (hostile review of Theorem M2-U, item 2): the inequality of step (2) and its normalisation, on 20
ratios (10 of each type, rank bound 1, spread over r <= 120; taken from CK2_table.jsonl).  Run from the repository
root after CK2_table.py (about 1 minute):

    python3 -I experiments/research-pairing/moonshot_m2_check/CK2_heights.py

Needs cypari2.  Imports the repository's scripts/census/second_descent/exact_last_pair.py only to COMPARE its B, U with
my own transcription of Silverman 1990, Theorem 1.1 (in CK2_table.py).

 N1  my B, U (floats) against exact_last_pair.height_bounds (Fractions): agree to 0.01 at the 20 ratios.
 N2  PARI's ellheight is the normalisation hhat = lim h(X(2^k P))/4^k (h = log max(|num|, |den|), no factor 1/2):
     |h(X(64 P)) / 4096 - ellheight(P)| <= max(B, U)/4096 at the 20 ratios (P = G or Gd).  With the other
     normalisation (half of it) the left side would be about hhat/2, far outside.
 N3  the two-sided bound itself, tested where it can be tested: for P = jG (resp. j Gd), j = 1..12,
     -U <= h(X(P)) - j^2 hhat(G) <= B.  Reported: the extreme values of the difference and of -U, B.
 N4  K = (B + U + 2 log c)/hhat at the 20 ratios (min, max per type), against the ranges printed in
     M2c_uniform_data.txt ([35.69, 37.06] and [17.09, 20.00]).
 N5  what a wrong factor 2 would do: with hhat halved, K doubles (reported), and the thresholds 48 / 24 would fail.
 N6  the direction of step (2): for P, P' with X(P) X(P') = c^2:  hhat(P) - hhat(P') <= (h(X(P)) + U) - (h(X(P')) - B)
     and h(c^2/x) <= h(x) + 2 log c for every non-zero rational x (tested on 2,000 random rationals, exact
     numerators and denominators; it is the elementary h(ab) <= h(a) + h(b), h(1/x) = h(x)).
Prints only facts independent of PARI's choices.  Last line "# matches" if N1-N4 and N6 hold.
"""
import sys, json, random
from math import log, gcd
from fractions import Fraction as Fr
from pathlib import Path
import cypari2
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parent
sys.path.insert(0, str(REPO / 'scripts' / 'census' / 'second_descent'))
sys.path.insert(0, str(REPO / 'scripts' / 'census' / 'g1_full'))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import exact_last_pair as XL
sys.set_int_max_str_digits(0)
pari = cypari2.Pari(); pari.allocatemem(400 * 10 ** 6, silent=True)
ok = True


def biglog(x):
    x = abs(int(x)); b = x.bit_length()
    return log(x) if b < 900 else log(x >> (b - 900)) + (b - 900) * log(2)


def hq(q):
    return max(biglog(pari.numerator(q)), biglog(pari.denominator(q))) if q != 0 else 0.0


rows = [json.loads(l) for l in open(HERE / 'CK2_table.jsonl')]
sel = []
for typ in ('sq', 'tw'):
    R1 = [d for d in rows if d['typ'] == typ and d['hi'] == 1]
    sel += [R1[(i * len(R1)) // 10] for i in range(10)]
print('20 ratios (r, s, type): %s' % [(d['r'], d['s'], d['typ']) for d in sel])
n1 = n2 = 0; lo = 1e9; hi = -1e9; n3 = 0; n3bad = 0; Ks = {'sq': [], 'tw': []}; BUs = []
for d in sel:
    m, n, typ = d['m'], d['n'], d['typ']; k = d['r'] ** 2 + d['s'] ** 2
    S = m * m + n * n; c = 2 * S * m * m * n * n
    e = [-c, -2 * S * m ** 4, -2 * S * n ** 4]
    a2, a4, a6 = -(e[0] + e[1] + e[2]), e[0] * e[1] + e[0] * e[2] + e[1] * e[2], -e[0] * e[1] * e[2]
    Bx, Ux = XL.height_bounds(XL.Ell(a2, a4, a6))
    n1 += abs(float(Bx) - d['B']) < 0.01 and abs(float(Ux) - d['U']) < 0.01
    E = pari.ellinit([0, a2, 0, a4, a6])
    P = [c, 2 * c * k ** 3] if typ == 'sq' else [0, 2 * c * m * n * k]
    h = float(pari.ellheight(E, P))
    assert abs(h - d['h']) < 1e-6
    Q = pari.ellmul(E, P, 64)
    n2 += abs(hq(Q[0]) / 4096 - h) <= max(d['B'], d['U']) / 4096
    for j in range(1, 13):
        Q = pari.ellmul(E, P, j)
        if Q[0] == 0:
            diff = 0.0 - j * j * h          # h(0) = 0
        else:
            diff = hq(Q[0]) - j * j * h
        n3 += 1
        if not (-d['U'] - 1e-6 <= diff <= d['B'] + 1e-6):
            n3bad += 1
        lo = min(lo, diff / d['U']); hi = max(hi, diff / d['B'])
    Ks[typ].append(d['BU'] / h); BUs.append((d['B'], d['U'], 2 * biglog(c)))
print('N1. my B, U against exact_last_pair.height_bounds: agree to 0.01 at %d of 20' % n1)
print('N2. |h(X(64P))/4096 - ellheight(P)| <= max(B, U)/4096 at %d of 20 (PARI normalisation: hhat = lim h(X(2^k P))/4^k)' % n2)
print('N3. -U <= h(X(jP)) - j^2 hhat(P) <= B for j = 1..12: %d of %d inside; the difference ranges over [%.3f U below, %.3f B above] (as fractions of the bounds)' % (n3 - n3bad, n3, -lo, hi))
print('N4. K at the 20 ratios: sq in [%.2f, %.2f] (M2c: [35.69, 37.06] on 849), tw in [%.2f, %.2f] (M2c: [17.09, 20.00] on 986)' % (min(Ks['sq']), max(Ks['sq']), min(Ks['tw']), max(Ks['tw'])))
print('    typical sizes: B = %.1f, U = %.1f, 2 log c = %.1f at the first ratio; B = %.1f, U = %.1f, 2 log c = %.1f at the last' % (BUs[0] + BUs[-1]))
print('N5. with hhat halved (the other normalisation, B and U kept) K would be: sq in [%.2f, %.2f], tw in [%.2f, %.2f]: above 48 and 24' % (2 * min(Ks['sq']), 2 * max(Ks['sq']), 2 * min(Ks['tw']), 2 * max(Ks['tw'])))
ok = ok and n1 == 20 and n2 == 20 and n3bad == 0
ok = ok and 35.6 < min(Ks['sq']) and max(Ks['sq']) < 37.1 and 17.0 < min(Ks['tw']) and max(Ks['tw']) < 20.01
random.seed(20261129); bad = 0
for _ in range(2000):
    a = random.randrange(1, 10 ** 12) * random.choice((1, -1)); b = random.randrange(1, 10 ** 12); cc = random.randrange(2, 10 ** 9)
    x = Fr(a, b); y = Fr(cc * cc) / x
    hx = log(max(abs(x.numerator), x.denominator)); hy = log(max(abs(y.numerator), y.denominator))
    bad += abs(hy - hx) > 2 * log(cc) + 1e-9
print('N6. |h(c^2/x) - h(x)| <= 2 log c on 2,000 random rationals: %d violations' % bad)
ok = ok and bad == 0
print('# matches' if ok else '# DIFFERS')
