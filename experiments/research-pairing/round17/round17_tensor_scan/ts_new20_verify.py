"""Written by an AI model, not read by a person.

Verification of the regular tensors of degree 20 (trivial character, Klein eigenspace (+,+)) found by the scan.
Input: new20_p<prime>.npy for the seven primes listed in PRIMES below (written by
ts_new20_compute.py: the reduced echelon basis of the space of regular tensors, in the coordinates of the
coefficients of the Q_k of ts_core.Setup(20)).

 1. For each prime: the dimension is 2; both basis tensors pass the independent test of ts_direct.py (direct
    expansion in 23 charts: nine lines, line at infinity, two charts at each affine triple point, one chart at
    each triple point at infinity) at two values of s; negative control: after adding 1 to one coefficient the
    test fails.
 2. For each prime: the fifth power of the regular tensor of degree 4 (omega_4, computed by ts_core) lies in the
    space (rank of the three numerators' vectors is 2).
 3. Lift: Chinese remainders over all primes but the last; the integer vectors congruent to a combination of
    the two echelon rows form a lattice, whose two shortest vectors are found by LLL (PARI qflll) on 16
    coordinates and then extended to all coordinates (rational reconstruction, in case the 16 coordinates have a
    common factor); check on data not used for the lift: the reduction of both
    vectors modulo the last prime lies in the plane computed for that prime.
 4. The two integer vectors (content 1) are written to new20_exact.json (first line: the authorship sentence;
    second line: the JSON object) with their numerators A_k = W_k Q_k:
    {"row1" | "eta20": {"k": {"a,b": coefficient of x^a y^b in A_k}}},
        tensor = sum_k A_k dx^k dy^(20-k) / [(x^3-x)(y^3-y)((x+y)^3-4(x+y))]^10 .
    The exact verification over Q of this file is ts_new20_exact.py (PARI).
Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_new20_verify.py
Needs numpy, python-flint, cypari2, gcc.  Last line: # matches / # DIFFERS against ts_new20_verify.txt.
"""
import hashlib
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402
import ts_direct as td                                             # noqa: E402

M20 = 20
PRIMES = [67108763, 67108859, 67108757, 67108747, 67108753, 67108729, 67108721]
out = []
ok = True


def say(s):
    out.append(s)
    print(s, flush=True)


def conv2(A, B, p):
    C = np.zeros((A.shape[0] + B.shape[0] - 1, A.shape[1] + B.shape[1] - 1), dtype=np.int64)
    if A.size > B.size:
        A, B = B, A
    for i, j in zip(*np.nonzero(A)):
        C[i:i + B.shape[0], j:j + B.shape[1]] = (C[i:i + B.shape[0], j:j + B.shape[1]] + int(A[i, j]) * B) % p
    return C


def trim(A):
    n = 1 + max([i + j for i, j in zip(*np.nonzero(A))], default=0)
    return A[:n, :n]


def rank_small(V, p):
    return ts.to_flint(np.asarray(V, dtype=np.int64) % p, p).rank()


data = {}
for p in PRIMES:
    f = HERE / ('new%d_p%d.npy' % (M20, p))
    if f.exists():
        data[p] = np.load(f)
say('primes with data: %s' % sorted(data))
ok &= len(data) == len(PRIMES)

pivots = {}
for p in sorted(data):
    R = data[p]
    st = ts.Setup(M20, (), p)
    A = st.arrays(R.T % p)                       # (dim, 21, M+1, M+1)
    den, TT = td.den_of(st)
    nbad = ntest = 0
    for v in range(R.shape[0]):
        for s0 in (7, 1234567):
            n, bad = td.violations(M20, A[v], den, TT, s0, p)
            ntest += n
            nbad += len(bad)
    # negative control
    Ac = A[0].copy()
    Ac[3, 5, 6] = (Ac[3, 5, 6] + 1) % p
    n, badc = td.violations(M20, Ac, den, TT, 7, p)
    # omega_4^5
    res4, st4, K4, N4 = ts.analyse(4, (), p)
    A4 = st4.arrays(ts.matmul_mod(K4, N4, p))[0]
    base = [trim(A4[k]) for k in range(5)]
    cur = list(base)
    for j in range(4):
        new = [np.zeros((1, 1), dtype=np.int64) for _ in range(len(cur) + 4)]
        for k1, a1 in enumerate(cur):
            for k2, a2 in enumerate(base):
                c = conv2(a1, a2, p)
                s = max(new[k1 + k2].shape[0], c.shape[0], new[k1 + k2].shape[1], c.shape[1])
                t = np.zeros((s, s), dtype=np.int64)
                t[:new[k1 + k2].shape[0], :new[k1 + k2].shape[1]] += new[k1 + k2]
                t[:c.shape[0], :c.shape[1]] += c
                new[k1 + k2] = t % p
        cur = new
    W = np.zeros((1, M20 + 1, st.M + 1, st.M + 1), dtype=np.int64)
    fits = True
    for k in range(M20 + 1):
        c = trim(cur[k])
        fits &= c.shape[0] <= st.M + 1
        W[0, k, :c.shape[0], :c.shape[1]] = c
    r3 = rank_small(np.vstack([A.reshape(R.shape[0], -1), W.reshape(1, -1)]), p)
    piv = [int(np.nonzero(R[i])[0][0]) for i in range(R.shape[0])]
    pivots[p] = piv
    good = R.shape[0] == 2 and nbad == 0 and len(badc) > 0 and fits and r3 == 2
    ok &= good
    say('prime %d: dimension of the regular space %d; direct chart test of the basis: %d conditions tested, %d '
        'violated; negative control violates %d; omega_4^5 lies in the space: %s; pivots of the echelon basis %s'
        % (p, R.shape[0], ntest, nbad, len(badc), r3 == 2, piv))

# ---- lift ---------------------------------------------------------------------------------------------------
if ok:
    from cypari2 import Pari
    pari = Pari()
    use, held = PRIMES[:-1], PRIMES[-1]
    same_piv = len({tuple(pivots[p]) for p in PRIMES}) == 1
    piv = pivots[PRIMES[0]]
    N = 1
    for p in use:
        N *= p

    def crt(res):
        x, mod = 0, 1
        for r, p in zip(res, use):
            x += mod * ((r - x) * pow(mod, -1, p) % p)
            mod *= p
        return x

    nz = [int(c) for c in np.nonzero(np.any([data[p][i] != 0 for p in use for i in range(2)], axis=0))[0]]
    res = [{c: crt([int(data[p][i][c]) for p in use]) for c in nz} for i in range(2)]
    # the integer vectors v with v = a*row1 + b*row2 modulo N form a lattice; on 16 coordinates (the two pivots
    # and 14 others) its two shortest vectors are found by LLL (PARI qflll); then a = v[pivot 1], b = v[pivot 2].
    others = [c for c in nz if c not in piv]
    sel = piv + others[5::max(1, len(others) // 14)][:14]
    k = len(sel)
    gen = [[res[0][c] for c in sel], [res[1][c] for c in sel]] + \
          [[N if j == jj else 0 for j in range(k)] for jj in range(2, k)]
    L = pari.matrix(k, k, [v for row in gen for v in row]).mattranspose()
    Bred = L * pari.qflll(L)
    def ratrecon(a0):
        """a0 mod N -> (numerator, denominator) with |numerator| < N / 2^30, 0 < denominator < 2^29, or None."""
        r0, r1, s0, s1 = N, a0 % N, 0, 1
        while r1 >= (N >> 30):
            q = r0 // r1
            r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
        if s1 == 0 or abs(s1) >= 2 ** 29:
            return None
        return (r1, s1) if s1 > 0 else (-r1, -s1)

    vecs, heldok, sizes, nfail = [], True, [], 0
    for col in range(2):
        aa, bb = int(Bred[col][0]), int(Bred[col][1])
        # the 16 selected coordinates of the true integer vector may have a common factor: the other coordinates
        # are then rationals with a small common denominator G; reconstruct them and multiply by G.
        fr = {}
        G = 1
        for c in nz:
            rr = ratrecon(aa * res[0][c] + bb * res[1][c])
            if rr is None:
                nfail += 1
                continue
            fr[c] = rr
            G = G * rr[1] // gcd(G, rr[1])
        aa, bb = aa * G, bb * G
        v = {}
        for c, (nu, de) in fr.items():
            x = nu * (G // de)
            if x:
                v[c] = x
            heldok &= (x - aa * int(data[held][0][c]) - bb * int(data[held][1][c])) % held == 0
        g = 0
        for x in v.values():
            g = gcd(g, abs(x))
        v = {c: x // g for c, x in v.items()}
        if v[min(v)] < 0:
            v = {c: -x for c, x in v.items()}
        vecs.append(v)
        sizes.append(max(abs(x) for x in v.values()).bit_length())
    heldok &= nfail == 0
    ok &= same_piv and heldok
    say('lift: Chinese remainders over the primes %s (product of %d bits); the two shortest integer vectors of the '
        'plane (LLL on 16 coordinates) have entries of at most %d and %d bits and %d and %d non-zero coordinates; '
        'their reduction modulo the unused prime %d lies in the plane computed for it, coordinate by coordinate: %s'
        % (use, N.bit_length(), sizes[0], sizes[1], len(vecs[0]), len(vecs[1]), held, heldok))
    if ok:
        st = ts.Setup(M20, (), use[0])
        results = {}
        for name, ints in (('row1', vecs[0]), ('eta20', vecs[1])):
            # numerators A_k = W_k Q_k as exact integer polynomials
            Ak = {}
            for k in range(M20 + 1):
                q = {}
                for n, (a, b) in enumerate(st.mons[k]):
                    v = ints.get(st.off[k] + n)
                    if v:
                        q[(a, b)] = v
                if not q:
                    continue
                # W_k = (x^3-x)^(10 - floor(k/2)) (y^3-y)^(10 - floor((20-k)/2)), exact
                ex, ey = 10 - k // 2, 10 - (M20 - k) // 2
                poly = q
                for (var, e) in (('x', ex), ('y', ey)):
                    for _ in range(e):                      # multiply by (v^3 - v)
                        new = {}
                        for (a, b), v in poly.items():
                            hi = (a + 3, b) if var == 'x' else (a, b + 3)
                            lo = (a + 1, b) if var == 'x' else (a, b + 1)
                            new[hi] = new.get(hi, 0) + v
                            new[lo] = new.get(lo, 0) - v
                        poly = {k2: v for k2, v in new.items() if v}
                Ak[str(k)] = {'%d,%d' % ab: v for ab, v in sorted(poly.items())}
            results[name] = Ak
        text = json.dumps({'note': 'Written by an AI model, not read by a person.  Exact numerators A_k of two '
                           'integer vectors (content 1) spanning the space of regular symmetric 20-differentials '
                           'of the trivial character, eigenspace (+,+): the two shortest vectors found by lattice '
                           'reduction; tensor = sum_k A_k dx^k dy^(20-k) / '
                           '[(x^3-x)(y^3-y)((x+y)^3-4(x+y))]^10, x = (E-alpha)/beta, y = (E+alpha)/beta.  '
                           'row1 = first (shortest) vector, eta20 = second vector.',
                           'row1': results['row1'], 'eta20': results['eta20']}, sort_keys=True)
        text = 'Written by an AI model, not read by a person.\n' + text       # first line, then one JSON line
        (HERE / 'new20_exact.json').write_text(text + '\n')
        nterms = sum(len(v) for v in results['eta20'].values())
        maxc = max(abs(v) for d in results['eta20'].values() for v in d.values())
        say('new20_exact.json written: eta20 has %d non-zero numerators A_k, %d monomials in all, largest '
            'coefficient with %d digits; SHA-256 of the file %s'
            % (len(results['eta20']), nterms, len(str(maxc)),
               hashlib.sha256((text + '\n').encode()).hexdigest()))

body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
txt = HERE / 'ts_new20_verify.txt'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
