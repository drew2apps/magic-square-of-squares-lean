"""Written by an AI model, not read by a person.

M2_closed_forms.py: the root number of each live route as an explicit product of Legendre symbols in (r, s),
tested against PARI.  Run from the repository root (after M2_inventory.py and M2_rootno_data.py 190):

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_closed_forms.py > .../M2_closed_forms.txt

The formula (statement M2-7).  Forms at (r, s): r, s, r+s, r-s, k = r^2+s^2, a = r^2-2rs-s^2, b = r^2+2rs-s^2,
G+(r, s), G-(r, s) (the octics of M2_inventory.txt, homogenised).  For a route, each form f is of one of three
kinds, read off the Kodaira fibre of the surface at the place of f (M2_local_rules.py):
   good            f does not occur;
   multiplicative  every odd prime p | f(r, s) contributes  -(c_f(r, s)/p),  c_f a constant in {1, -1, 2, -2} or
                   one of r s, 2 r s, s (s + r), s (s - r)  (the class of -c6 in the residue field of the place);
   additive        every odd prime p | f(r, s) with v_p(f(r, s)) odd contributes (-1/p).
   w = - w_2 * (product of these),   w_2 = -1, except for tw:1236:0:- and tw:1345:0:-: w_2 = -(2/u)^v, rs = 2^v u.
The script derives c_f for each route and place from the minimal model (PARI number fields: nfeltissquare), prints
the table, and compares the formula with PARI's ellrootno (the column w of M2_rootno_data_r190.jsonl) on all pairs
with r <= 110 for which every additive form has only odd exponents (the others are counted as "skipped").
Needs cypari2.  Deterministic.  About 1 minute.
"""
import sys
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401

LIVE = ['sq:1356:+', 'sq:1356:-', 'sq:+14:+', 'sq:+23:-',
        'tw:1235:0:-', 'tw:1346:0:-', 'tw:1236:0:-', 'tw:1345:0:-', 'tw:1356:0:-',
        'tw:+15:0:-', 'tw:+45:0:-', 'tw:+16:0:-', 'tw:+46:0:-', 'tw:+25:0:-', 'tw:+35:0:-', 'tw:+26:0:-', 'tw:+36:0:-']
GP = 'T^8 + 4*T^7 + 4*T^6 - 28*T^5 + 6*T^4 + 28*T^3 + 4*T^2 - 4*T + 1'
GM = 'T^8 - 4*T^7 + 4*T^6 + 28*T^5 + 6*T^4 - 28*T^3 + 4*T^2 + 4*T + 1'
NAMES = {'T': 'r', 'T + 1': 'r+s', 'T - 1': 'r-s', '1/T': 's', 'T^2 + 1': 'k', 'T^2 + 2*T - 1': 'b', 'T^2 - 2*T - 1': 'a', GP: 'G+', GM: 'G-'}
tab = json.loads((HERE / 'M2_inventory.json').read_text())
issq = pari('(nf, x) -> nfeltissquare(nf, x)')
CANDS = [('1', '1'), ('-1', '-1'), ('2', '2'), ('-2', '-2'), ('y', 'r*s'), ('2*y', '2*r*s'), ('1+y', 's*(s+r)'), ('1-y', 's*(s-r)')]


def split_class(c6, N, place):
    if place == '1/T':
        val = -pari.polcoef(c6, 6 * N, T)
        return str(int(pari.core(pari.numerator(val) * pari.denominator(val))))
    pi = pari(place)
    if pari.poldegree(pi, T) == 1:
        t0 = -pari.polcoef(pi, 0, T) / pari.polcoef(pi, 1, T)
        val = -subsT(c6, t0)
        return str(int(pari.core(pari.numerator(val) * pari.denominator(val))))
    pol = pari.subst(pi, T, pari('y'))
    nf = pari.nfinit(pol)
    alpha = pari.Mod(pari.subst(-c6, T, pari('y')), pol)
    for c, expr in CANDS:
        if issq(nf, pari.Mod(pari(c), pol) * alpha):
            return expr
    raise ValueError('class not in the candidate list: ' + place)


rules = {}
print('# route: form -> kind (mult: the constant or expression c_f; add)')
for nm in LIVE:
    ai = [pari(c) for c in tab[nm]['ai']]
    sd = surface_data(ai)
    rl = {}
    for (p, d, kod, mv, eu) in sd['fibres']:
        f = NAMES[p]
        rl[f] = ('add', None) if kod.endswith('*') else ('mult', split_class(sd['c6'], sd['N'], p))
    rules[nm] = rl
    print('%-13s %s' % (nm, '  '.join('%s: %s' % (f, 'add' if k == 'add' else 'mult c=' + c) for f, (k, c) in rl.items())))


def forms(r, s):
    hom = lambda P: int(pari.subst(pari(P), T, pari(r) / pari(s)) * pari(s) ** 8)
    return {'r': r, 's': s, 'r+s': r + s, 'r-s': r - s, 'k': r * r + s * s, 'a': r * r - 2 * r * s - s * s, 'b': r * r + 2 * r * s - s * s,
            'G+': hom(GP), 'G-': hom(GM)}


def odd_primes(n):
    n = abs(n)
    if n <= 1:
        return []
    fa = pari.factor(n)
    return [(int(fa[0][i]), int(fa[1][i])) for i in range(len(fa[0])) if int(fa[0][i]) != 2]


rows = [json.loads(l) for l in (HERE / 'M2_rootno_data_r190.jsonl').read_text().splitlines()]
rows = [x for x in rows if x['r'] <= 110]
agree = [0] * len(LIVE); total = [0] * len(LIVE); skipped = [0] * len(LIVE)
for x in rows:
    r, s = x['r'], x['s']
    fv = forms(r, s)
    fac = {f: odd_primes(v) for f, v in fv.items()}
    for i, nm in enumerate(LIVE):
        w = 1; skip = False
        for f, (kind, c) in rules[nm].items():
            for p, e in fac[f]:
                if kind == 'add':
                    if e % 2 == 0:
                        skip = True
                    w *= int(pari.kronecker(-1, p))
                else:
                    cv = eval(c, {'r': r, 's': s})
                    kr = int(pari.kronecker(cv, p))
                    if kr == 0:
                        skip = True
                    w *= -kr
        if nm in ('tw:1236:0:-', 'tw:1345:0:-'):
            n_ = r * s; v_ = 0
            while n_ % 2 == 0:
                n_ //= 2; v_ += 1
            w2 = -1 if (v_ % 2 == 0 or n_ % 8 in (1, 7)) else 1
        else:
            w2 = -1
        w = -w2 * w
        if skip:
            skipped[i] += 1; continue
        total[i] += 1
        agree[i] += (w == (1 if x['w'][i] == '+' else -1))
print('# test against PARI ellrootno, pairs with r <= 110: %d' % len(rows))
ok = True
for i, nm in enumerate(LIVE):
    print('%-13s agree %d of %d (skipped: %d)' % (nm, agree[i], total[i], skipped[i]))
    ok = ok and agree[i] == total[i]
print('# total: agree %d of %d; pairs: %d' % (sum(agree), sum(total), len(rows)))
print('# matches' if ok else '# DIFFERS')
