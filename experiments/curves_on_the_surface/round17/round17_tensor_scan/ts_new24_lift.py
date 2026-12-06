"""Written by an AI model, not read by a person.

Degree 24, trivial character: lift to Q of the space of tensors regular on V~, one Klein eigenspace at a time.
Input: the reduced echelon bases modulo p written by `ts_new20_compute.py PRIME 24 [S N]`
(new24_p<prime>.npy for the eigenspace (+,+), new24_s<S><N>_p<prime>.npy for the others) and, for further primes,
the faster support-restricted computations of ts_new24_support.py (new24r..._p<prime>.npy), as listed in PRIMES.  For each eigenspace of dimension d:
  - the dimension and the pivots are the same for all primes (the upper bound for the dimension over Q comes
    from the full computations only: results_eigen.jsonl);
  - Chinese remainders over all primes but the last one of the list; the integer vectors congruent to a combination
    of the d echelon rows form a lattice; on d + 50 coordinates (the pivots and 50 others) a reduced basis is found
    by LLL (PARI qflll); its first d vectors are extended to all coordinates (rational reconstruction with a
    small denominator, in case the chosen coordinates have a common factor), denominators cleared, content
    removed; the d integer vectors are LLL-reduced once more as full vectors (qflllgram on their Gram matrix);
  - check on data not used for the lift: every lifted vector, reduced modulo the last prime of the list, lies in
    the space computed for that prime, coordinate by coordinate.
Output: new24_exact.json (first line: the authorship sentence; second line: one JSON object):
  {"tensors": {name: {"k": {"a,b": coefficient of x^a y^b in Q_k}}}},  names pp_1..pp_9, pm_1, mp_1, mm_1..mm_3,
  tensor = sum_k W_k Q_k dx^k dy^(24-k) / [(x^3-x)(y^3-y)((x+y)^3-4(x+y))]^12,
  W_k = (x^3-x)^(12 - floor(k/2)) (y^3-y)^(12 - floor((24-k)/2)),   x = (E-alpha)/beta, y = (E+alpha)/beta.
The exact verification of that file over Q is ts_new24_exact.py.
Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_new24_lift.py [b]
(no argument: eigenspaces (+,+), (-,-) -> new24_exact.json; argument b: (+,-), (-,+) -> new24_exact_b.json)
Needs numpy, cypari2 and ts_core.py (for the list of monomials only).  Last line: # matches / # DIFFERS against
ts_new24_lift.txt (ts_new24_lift_b.txt).
"""
import hashlib
import json
import sys
from math import gcd
from pathlib import Path

import numpy as np
from cypari2 import Pari

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402

M = 24
# eigenspace: (file tag, primes); 'r' marks a prime whose file is new24r<tag>_p<prime>.npy (computed by
# ts_new24_support.py with the unknowns restricted to the support found modulo 67108763); the others are full
# computations (ts_new20_compute.py).  The last prime of each list is held out of the lift; it is a full one.
PRIMES = {
    'pp': ('', [(67108763, ''), (67108757, ''), (67108739, ''), (67108753, 'r'), (67108859, '')]),
    'pm': ('_s1-1', [(67108859, ''), (67108757, ''), (67108753, 'r'), (67108747, 'r'), (67108739, 'r'), (67108729, 'r'),
                     (67108721, 'r'), (67108763, '')]),
    'mp': ('_s-11', [(67108859, ''), (67108757, ''), (67108753, 'r'), (67108747, 'r'), (67108739, 'r'), (67108729, 'r'),
                     (67108721, 'r'), (67108763, '')]),
    'mm': ('_s-1-1', [(67108859, ''), (67108757, ''), (67108753, 'r'), (67108747, 'r'), (67108729, 'r'), (67108763, '')]),
}
NOTHERS = 50
pari = Pari()
pari.allocatemem(800 * 10 ** 6)
out = []
ok = True


def say(s):
    out.append(s)
    print(s, flush=True)


def lift(name, tag, primes):
    """returns (list of integer vectors as dicts column -> value) or None."""
    kinds = dict(primes)
    primes = [p for p, kind in primes]
    data = {p: np.load(HERE / ('new%d%s%s_p%d.npy' % (M, kinds[p], tag, p))) for p in primes}
    d = data[primes[0]].shape[0]
    pivs = {p: [int(np.nonzero(R[i])[0][0]) for i in range(R.shape[0])] for p, R in data.items()}
    same = all(R.shape[0] == d for R in data.values()) and len({tuple(v) for v in pivs.values()}) == 1
    if not same:
        say('%s: dimensions or pivots differ between the primes %s: %s' % (name, primes, {p: R.shape[0] for p, R in data.items()}))
        return None, d
    piv = pivs[primes[0]]
    use, held = primes[:-1], primes[-1]
    N = 1
    for p in use:
        N *= p
    # Chinese remainders (vectorised with Python integers)
    nz = [int(c) for c in np.nonzero(np.any([R != 0 for R in data.values()], axis=(0, 1)))[0]]
    res = []
    for i in range(d):
        x = [0] * len(nz)
        mod = 1
        for p in use:
            col = data[p][i][nz]
            inv = pow(mod, -1, p)
            x = [xi + mod * ((int(r) - xi) * inv % p) for xi, r in zip(x, col)]
            mod *= p
        res.append(dict(zip(nz, x)))
    others = [c for c in nz if c not in piv]
    sel = piv + others[5::max(1, len(others) // NOTHERS)][:NOTHERS]
    k = len(sel)
    gen = [[res[i][c] for c in sel] for i in range(d)] + \
          [[N if j == jj else 0 for j in range(k)] for jj in range(d, k)]
    L = pari.matrix(k, k, [v for row in gen for v in row]).mattranspose()
    Bred = L * pari.qflll(L)

    def ratrecon(a0):
        r0, r1, s0, s1 = N, a0 % N, 0, 1
        while r1 >= (N >> 17):                     # numerator below N / 2^17, denominator below 2^16
            q = r0 // r1
            r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
        if s1 == 0 or abs(s1) >= 2 ** 16:
            return None
        return (r1, s1) if s1 > 0 else (-r1, -s1)

    vecs, nfail = [], 0
    for col in range(d):
        a = [int(Bred[col][i]) for i in range(d)]
        fr, G = {}, 1
        for c in nz:
            rr = ratrecon(sum(a[i] * res[i][c] for i in range(d)))
            if rr is None:
                nfail += 1
                continue
            fr[c] = rr
            G = G * rr[1] // gcd(G, rr[1])
        v = {c: nu * (G // de) for c, (nu, de) in fr.items() if nu}
        g = 0
        for x in v.values():
            g = gcd(g, abs(x))
        vecs.append({c: x // g for c, x in v.items()})
    if nfail:
        say('%s (dimension %d): lift from %d primes (%d bits) failed: %d coordinates not reconstructed'
            % (name, d, len(use), N.bit_length(), nfail))
        return None, d
    # LLL on the full vectors through their Gram matrix
    if d > 1:
        cols = sorted(set().union(*[set(v) for v in vecs]))
        gram = [[sum(vecs[i].get(c, 0) * vecs[j].get(c, 0) for c in cols) for j in range(d)] for i in range(d)]
        T = pari.qflllgram(pari.matrix(d, d, [x for row in gram for x in row]))
        new = []
        for col in range(d):
            t = [int(T[col][i]) for i in range(d)]
            v = {}
            for c in cols:
                x = sum(t[i] * vecs[i].get(c, 0) for i in range(d))
                if x:
                    v[c] = x
            new.append(v)
        vecs = new
    vecs = [v if v[min(v)] > 0 else {c: -x for c, x in v.items()} for v in vecs]
    # check on the prime not used
    heldok = True
    Rh = data[held]
    for v in vecs:
        a = [v.get(piv[i], 0) % held for i in range(d)]
        for c in nz:
            if (v.get(c, 0) - sum(a[i] * int(Rh[i][c]) for i in range(d))) % held:
                heldok = False
                break
    sizes = [max(abs(x) for x in v.values()).bit_length() for v in vecs]
    say('%s: dimension %d modulo each of the %d primes %s, same pivots; lift from the first %d (product of %d bits), '
        'LLL on %d coordinates; entries of the %d integer vectors: at most %s bits; non-zero coordinates: %s; '
        'reduction modulo the unused prime %d (a full computation) lies in the space computed for it: %s'
        % (name, d, len(primes), ['%d%s' % (p, kinds[p]) for p in primes], len(use), N.bit_length(), k, d, sizes,
           [len(v) for v in vecs], held, heldok))
    return (vecs if heldok else None), d


# Two runs: without argument the eigenspaces (+,+) and (-,-) -> new24_exact.json, ts_new24_lift.txt;
# with the argument "b" the eigenspaces (+,-) and (-,+) -> new24_exact_b.json, ts_new24_lift_b.txt.
# (The split was made so that the long exact verification of the first file need not be repeated when the second
# became available; in each file "status" refers to that file only.)
MODE = sys.argv[1] if len(sys.argv) > 1 else ''
FAMILIES = ['pp', 'mm'] if MODE == '' else ['pm', 'mp']
SUFFIX = '' if MODE == '' else '_' + MODE
st = ts.Setup(M, (), ts.P1)
tensors = {}
status = {}
for name, (tag, primes) in PRIMES.items():
    if name not in FAMILIES:
        say('%s: not treated in this run' % name)
        status[name] = 'not lifted'
        continue
    primes = [(p, kind) for p, kind in primes if (HERE / ('new%d%s%s_p%d.npy' % (M, kind, tag, p))).exists()]
    if len(primes) < 4 or primes[-1][1] != '':
        say('%s: fewer than 4 primes with data (or no full computation to hold out), not lifted' % name)
        status[name] = 'not lifted'
        continue
    vecs, d = lift(name, tag, primes)
    if vecs is None:
        status[name] = 'not lifted'
        continue
    status[name] = 'lifted'
    for j, v in enumerate(vecs):
        Q = {}
        for k in range(M + 1):
            q = {}
            for n, (a, b) in enumerate(st.mons[k]):
                x = v.get(st.off[k] + n)
                if x:
                    q['%d,%d' % (a, b)] = x
            if q:
                Q[str(k)] = q
        tensors['%s_%d' % (name, j + 1)] = Q
ok &= all(status.get(f) == 'lifted' for f in FAMILIES)
text = 'Written by an AI model, not read by a person.\n' + json.dumps({
    'note': 'Integer coefficients of the polynomials Q_k of regular symmetric 24-differentials of the trivial '
            'character (Klein eigenspaces pp = (+,+), pm = (+,-), mp = (-,+), mm = (-,-)); tensor = sum_k W_k Q_k '
            'dx^k dy^(24-k) / [(x^3-x)(y^3-y)((x+y)^3-4(x+y))]^12, W_k = (x^3-x)^(12-floor(k/2)) '
            '(y^3-y)^(12-floor((24-k)/2)), x = (E-alpha)/beta, y = (E+alpha)/beta.  Each family is an LLL-reduced '
            'basis of a lattice of integer points of the eigenspace.', 'status': status, 'tensors': tensors},
    sort_keys=True) + '\n'
(HERE / ('new24_exact%s.json' % SUFFIX)).write_text(text)
say('status: %s; new24_exact%s.json written with %d tensors; SHA-256 %s'
    % (status, SUFFIX, len(tensors), hashlib.sha256(text.encode()).hexdigest()))

body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
txt = HERE / ('ts_new24_lift%s.txt' % SUFFIX)
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
