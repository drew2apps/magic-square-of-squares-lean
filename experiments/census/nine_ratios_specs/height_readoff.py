#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

Read-off for HEIGHT_CONSTANTS.md: the parts of the height constants that experiments/census/ea_dm/ea_dm.py uses at
(809,409) and (609,200), printed term by term so that a person can compare each term with the source statement.
NO new mathematics: the functions called are the repository's own, unchanged
(scripts/census/second_descent/exact_last_pair.py: Ell, height_bounds, lam_exact; scripts/census/g1_full/sigma_exact.py:
ln_bounds, lnplus_hi, LN2, hnaive), on the model and with the stored hints of experiments/census/ea_dm/ (ea_dm_hints.json:
the point G and the change of coordinates to the minimal model).  The term-by-term split below re-types the two
formulas of exact_last_pair.height_bounds and lam_exact and asserts that the sum equals what those functions return.

Printed decimals are roundings of exact rationals (upper enclosures of logarithms); they are for reading only.
No PARI.  Nothing depends on a choice of basis: G is the stored point.

Run from the repository root:  python3 -I experiments/census/nine_ratios_specs/height_readoff.py
(add --write to rewrite height_readoff.txt).  The last line is `# matches` or `# DIFFERS`."""
import sys, io, json, contextlib
from fractions import Fraction as Fr
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / 'scripts' / 'census' / 'g1_full'))
sys.path.insert(0, str(REPO / 'scripts' / 'census' / 'second_descent'))
with contextlib.redirect_stdout(io.StringIO()):
    import sigma_exact as SE
    import rank_indep as RI
    import exact_last_pair as X

HINTS = json.loads((REPO / 'experiments' / 'census' / 'ea_dm' / 'ea_dm_hints.json').read_text())
NXT = 101                                   # ea_dm.py: LMAX, NXT = 97, 101
out = []
say = out.append
f6 = lambda q: '%.6f' % float(q)


def digits(x): return len(str(abs(int(x))))


say('Written by an AI model, not read by a person.')
say('height_readoff.py: the height constants of experiments/census/ea_dm/ea_dm.py, term by term. Read-off only; upper '
    'enclosures, rounded for printing.')
for (m, n) in [(809, 409), (609, 200)]:
    S = m * m + n * n; c = 2 * S * m * m * n * n
    es = (-c, -2 * S * m ** 4, -2 * S * n ** 4)
    a2 = -(es[0] + es[1] + es[2]); a4 = es[0] * es[1] + es[0] * es[2] + es[1] * es[2]; a6 = -es[0] * es[1] * es[2]
    E = X.Ell(a2, a4, a6)                   # as ea_dm.model
    h = HINTS['%d,%d' % (m, n)]
    G = (Fr(h['G'][0]), Fr(h['G'][1])); assert E.on(G)
    say('')
    say('(%d,%d): S = %d, c = 2 S m^2 n^2 = %d; E_a: Y^2 = X^3 + a2 X^2 + a4 X + a6 with a2 = %d, a4 = %d, a6 = %d'
        % (m, n, S, c, a2, a4, a6))
    j = Fr(E.c4 ** 3, E.D); jsize = max(abs(j.numerator), j.denominator)
    t_D = SE.ln_bounds(abs(E.D))[1] / 6
    t_j = SE.lnplus_hi(abs(j)) / 6
    t_b = SE.lnplus_hi(Fr(abs(E.b2), 12))
    t_2 = SE.LN2[1] if E.b2 else Fr(0)
    t_hj = SE.ln_bounds(jsize)[1] / 12
    B, U = X.height_bounds(E)
    assert B == t_D + t_j + t_b + t_2 + t_hj + Fr(1946, 1000) and U == t_D + t_j + t_b + t_2 + Fr(214, 100)
    say('  model of the listing (integral, a1 = a3 = 0): b2 = 4 a2 = %d; Delta has %d digits; j = c4^3/Delta has '
        'numerator of %d digits, denominator of %d digits' % (E.b2, digits(E.D), digits(j.numerator), digits(j.denominator)))
    say('  terms: log|Delta|/6 = %s; log+|j|/6 = %s; log+|b2/12| = %s; log 2* = %s; h(j)/12 = %s'
        % (f6(t_D), f6(t_j), f6(t_b), f6(t_2), f6(t_hj)))
    say('  B = log|Delta|/6 + log+|j|/6 + log+|b2/12| + log 2* + h(j)/12 + 1.946 = %s   (h(x(P)) - hhat(P) <= B)' % f6(B))
    say('  U = log|Delta|/6 + log+|j|/6 + log+|b2/12| + log 2* + 2.14            = %s   (hhat(P) - h(x(P)) <= U)' % f6(U))
    logc = SE.ln_bounds(c)[1]
    say('  2 log c = %s;  B + U + 2 log c = %s' % (f6(2 * logc), f6(B + U + 2 * logc)))
    # enclosure of hhat(G), as ea_dm.enclose (kmax = 8, hcap = 60000)
    x = G[0]; k = 0
    while k < 8 and SE.hnaive(x)[1] < 60000:
        x = E.dup_x(x); k += 1
    hx = SE.hnaive(x)
    lo, hi = (hx[0] - B) / 4 ** k, (hx[1] + U) / 4 ** k
    say('  hhat(G): k = %d doublings, h(x(2^k G)) = %s; lo = (h - B)/4^k = %s, hi = (h + U)/4^k = %s; hi - lo = (B + U)/4^k = %s'
        % (k, f6(hx[1]), f6(lo), f6(hi), f6(hi - lo)))
    Xb = (B + U + 2 * logc) / lo
    say('  listing: (B + U + 2 log c)/lo = %s; amax = floor((that + 1)/2) = %d' % (f6(Xb), int((Xb + 1) / 2)))
    # the minimal model and the lower bound, as ea_dm.run step (5)
    u, r = Fr(h['u']), Fr(h['r'])
    am = (Fr(E.a2 + 3 * r, u ** 2), Fr(E.a4 + 2 * r * E.a2 + 3 * r * r, u ** 4),
          Fr(E.a6 + r * E.a4 + r * r * E.a2 + r ** 3, u ** 6))
    assert all(v.denominator == 1 for v in am)
    Em = X.Ell(int(am[0]), int(am[1]), int(am[2]))
    need = hi / (NXT - 1) ** 2
    with contextlib.redirect_stdout(io.StringIO()):
        L = X.lam_exact(Em, need)
    jm = Fr(Em.c4 ** 3, Em.D); assert jm == j
    bad = sorted(RI.factor_int(Em.D))
    mult = [(p, RI.vp(Em.D, p)) for p in bad if Em.c4 % p]
    addi = [(p, RI.vp(Em.D, p)) for p in bad if Em.c4 % p == 0]
    s_j = SE.lnplus_hi(abs(jm)) / 4
    s_b = SE.lnplus_hi(Fr(abs(Em.b2), 12))
    s_2 = SE.LN2[1] if Em.b2 else Fr(0)
    assert L['Binf'] == s_j + s_b + s_2 + Fr(1946, 1000)
    say('  minimal model [0, %d, 0, %d, %d] (x = %s x\' + %s): b2 = %d; Delta_min has %d digits'
        % (Em.a2, Em.a4, Em.a6, u * u, r, Em.b2, digits(Em.D)))
    say('  bad primes with v_p(c4) = 0 (multiplicative; (p, v_p(Delta_min))): %s; with v_p(c4) > 0 (additive): %s'
        % (mult, addi))
    say('  m = lcm(12, v_p(Delta_min) at the multiplicative primes) = %d' % L['m'])
    say('  terms: log+|j|/4 = %s; log+|b2/12| = %s; log 2* = %s;  Binf = their sum + 1.946 = %s'
        % (f6(s_j), f6(s_b), f6(s_2), f6(L['Binf'])))
    say('  need = hi/100^2 = %s; hb = m^2 need + Binf = %s; exp(hb) < %d, so the search is over x = a/e^2 with '
        '|a|, e^2 <= X0 = %d (no point found there by lam_exact: it returned)' % ('%.9f' % float(need), f6(L['hb']), L['X0'] + 1, L['X0']))
    say('  index: hhat(G)/hhat(G1) <= hi/need = 100^2, so G = k G1 + T with k <= 100; every k in 2..100 has a prime '
        'factor <= 97 (101 is the next prime)')

s = '\n'.join(out) + '\n'
path = HERE / 'height_readoff.txt'
if '--write' in sys.argv:
    path.write_text(s)
sys.stdout.write(s)
print('# matches' if path.exists() and path.read_text() == s else '# DIFFERS')
