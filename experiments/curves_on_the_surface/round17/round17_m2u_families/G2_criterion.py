"""Written by an AI model, not read by a person.

G2_criterion.py: the reduction-free saturation criterion G2-8 and the Szpiro ratio, per curve.  Run from the
repository root:

    python3 -I experiments/research-pairing/round17_m2u_families/G2_criterion.py

For every exceptional pair with r <= 120 (both types) and every pair with 120 < r <= 500:
  sigma = G (square type) or R (twice-square type); e3, Binf, the local data of the minimal model (G2_lib);
  q0 = lcm(2 or 4, exponent of the component group at 2)   (the order of the class of sigma - T in every
       component group is at most 2, resp. 4, at odd primes: G2-4);
  an odd prime p is EXCLUDED (sigma is not in p E(Q) + E[2]) when
       p^2 > q0^2 hhat(sigma) / (log e3 - Binf - sum over primes l with p | c_l of (n_l / 4) log l)
  (denominator positive; l runs over the primes of multiplicative reduction I_{n_l} whose Tamagawa number is
  divisible by p; if p divides the Tamagawa number of an additive prime the prime p is not excluded).
  The residual set is the set of odd primes not excluded.  If it is empty, the section is saturated at every odd
  prime with no auxiliary prime at all; with G2-1 / G2-2 (the prime 2) the section then generates E(Q) modulo
  torsion whenever the rank is 1.
Also printed: a test of the underlying bound on the section itself (it could fail), the Szpiro ratio log|Delta_min| / log(conductor) along the family, and the rank labels of
G2_index.jsonl (PARI's ellrank bound) when that file is present.
Floating point: 64-bit PARI values (about 19 digits) converted to doubles.
Needs cypari2.  Deterministic.  About 3 to 5 minutes.
"""
import sys
import json
from math import gcd, log, sqrt
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2_lib as L  # noqa: E402
pari = L.pari


def say(s):
    print(s, flush=True)


say('Written by an AI model, not read by a person.')
rank_hi = {}
f = HERE / 'G2_index.jsonl'
if f.exists():
    for line in f.read_text().splitlines():
        if line.strip():
            x = json.loads(line)
            rank_hi[(x['r'], x['s'], x['typ'])] = x.get('rank_hi')


def analyse(r, s, typ):
    E, P, info = L.curve(r, s, typ)
    Em, Pm, v = L.minimal(E, P)
    h = float(pari.ellheight(Em, Pm))
    lb = L.lower_bound(Em)
    base = log(lb['e3']) - lb['Binf'] if lb['e3'] > 0 else -1.0
    e2 = [ex for (p, kod, cp, ex) in lb['loc'] if p == 2]
    q0 = 2 if typ == 'sq' else 4
    for x in e2:
        q0 = q0 * x // gcd(q0, x)
    resid = []
    pmax = int(sqrt(lb['e'] ** 2 * h / base)) if base > 0 else 97
    for p in L.primes_upto(max(pmax, 3)):
        if p == 2:
            continue
        den = base
        blocked = False
        for (l, kod, cp, ex) in lb['loc']:
            if cp % p == 0:
                if kod > 4:
                    den -= (kod - 4) / 4 * log(l)
                else:
                    blocked = True
        if blocked or den <= 0 or p * p <= q0 * q0 * h / den * (1 + 1e-9):
            resid.append(p)
    gr = pari.ellglobalred(Em)
    szp = float(pari.log(pari.abs(Em.disc()) * pari('1.'))) / float(pari.log(gr[0] * pari('1.')))
    oddc = sorted({p for (l, kod, cp, ex) in lb['loc'] for p in L.primes_upto(max(cp, 2)) if p > 2 and cp % p == 0})
    D0 = abs(info['m'] ** 2 - info['n'] ** 2)
    d = int(pari.core(D0))
    span = 2 * d * info['k'] ** 2
    return dict(r=r, s=s, typ=typ, resid=resid, szpiro=szp, base=base, h=h, q0=q0, oddc=oddc, e=lb['e'],
                e3ratio=lb['e3'] * 3 / span, k=info['k'], lj4=lb['Binf'] - 1.946 - log(2))


ok = True
ranges = (('r <= 120', L.pairs(120)), ('120 < r <= 500', L.pairs(500, 121)))
for label, plist in ranges:
    recs = [analyse(r, s, typ) for (r, s) in plist for typ in ('sq', 'tw')]
    say('## %s: %d pairs, %d curves' % (label, len(plist), len(recs)))
    for typ in ('sq', 'tw'):
        st = [x for x in recs if x['typ'] == typ]
        empty = [x for x in st if not x['resid']]
        hist = {}
        for x in st:
            for p in x['resid']:
                hist[p] = hist.get(p, 0) + 1
        notexpl = [x for x in st if any(p not in x['oddc'] for p in x['resid'])]
        say('%s: %d curves; residual set empty (saturated at every odd prime with no auxiliary prime) at %d (%.1f %%); residual primes histogram %s' % (
            typ, len(st), len(empty), 100.0 * len(empty) / len(st), sorted(hist.items())))
        say('    curves with a residual prime that divides no Tamagawa number: %d (largest M among them: %s)' % (
            len(notexpl), max([x['r'] for x in notexpl] or [0])))
        say('    Szpiro ratio log|Delta_min|/log N: min %.3f, max %.3f, mean %.3f; curves with an odd prime dividing a Tamagawa number: %d; exponent e > 4 at %d' % (
            min(x['szpiro'] for x in st), max(x['szpiro'] for x in st), sum(x['szpiro'] for x in st) / len(st),
            sum(1 for x in st if x['oddc']), sum(1 for x in st if x['e'] > 4)))
        say('    e3 / (2 |d| k^2 / 3) (d the squarefree part of m^2 - n^2): min %.4f, max %.4f; (log e3 - Binf)/log k: min %.3f, max %.3f; q0^2 hhat/(log e3 - Binf): max %.3f (second largest %.3f)' % (
            min(x['e3ratio'] for x in st), max(x['e3ratio'] for x in st), min(x['base'] / log(x['k']) for x in st), max(x['base'] / log(x['k']) for x in st),
            max(x['q0'] ** 2 * x['h'] / x['base'] if x['base'] > 0 else 1e9 for x in st),
            sorted(x['q0'] ** 2 * x['h'] / x['base'] if x['base'] > 0 else 1e9 for x in st)[-2]))
        # a test that could fail: q0*sigma lies in E0 everywhere, so hhat(q0 sigma) = q0^2 hhat(sigma) >= log e3 - Binf
        tst = [x['q0'] ** 2 * x['h'] / x['base'] for x in st if x['base'] > 0]
        say('    test of the bound on the section itself: q0^2 hhat(sigma)/(log e3 - Binf) >= 1 at %d of %d curves (smallest %.3f)' % (
            sum(1 for v in tst if v >= 1), len(tst), min(tst)))
        ok = ok and all(v >= 1 for v in tst)
        r1 = [x for x in st if rank_hi.get((x['r'], x['s'], typ)) == 1]
        if r1:
            say('    of the %d curves with rank bound 1 (G2_index.jsonl): residual set empty at %d' % (len(r1), sum(1 for x in r1 if not x['resid'])))
    if any(rank_hi.get((x['r'], x['s'], x['typ'])) == 1 for x in recs):
        P1 = {(x['r'], x['s']) for x in recs if rank_hi.get((x['r'], x['s'], x['typ'])) == 1}
        P2 = {(x['r'], x['s']) for x in recs if rank_hi.get((x['r'], x['s'], x['typ'])) == 1 and not x['resid']}
        say('pairs with rank bound 1 at one of the two ratios: %d; with rank bound 1 and empty residual set at one ratio: %d' % (len(P1), len(P2)))
say('# matches' if ok else '# DIFFERS')
