"""Written by an AI model, not read by a person.

Exact basis over Q of H_m (trivial character) for the nine lines of the magic square (default m = 4), and its
exact verification.

1. The solution space is computed modulo several primes (sd_common.py), brought to reduced echelon form
   (a canonical basis), and lifted to Q by the Chinese remainder theorem and rational reconstruction.
2. The lifted tensors are verified exactly with PARI (independently of the linear system of sd_common.py):
   (i) for each of the nine lines l: with f = l, s = X, the coefficient N_k of (df)^k ds^(m-k) of the numerator
       tensor is divisible by f^(e - floor(k/2)), e = floor(m/2);
   (ii) at infinity: Z0^m divides sum_j P_j^h(Z) (Z0 v1 - v0 Z1)^j (Z0 v2 - v0 Z2)^(m-j).
   So each lifted tensor is an element of H_m over Q, and the lifted tensors are linearly independent (echelon
   form).  Together with the upper bound dim <= (dimension modulo one prime) this gives dim H_m exactly.
3. The basis is written to sd_basis_m<m>.txt (one PARI expression per line: a vector [P_0, ..., P_m] of
   polynomials in X, Y; the tensor is sum_j P_j dX^j dY^(m-j) / prod(l_i)^e, in the affine coordinates
   X = a/L, Y = b/L, L = E + 3a + 5b, where the cells are E + i a + j b).
Run from the repository root:
    python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_exact.py [m]
Needs numpy, gcc, cypari2.
"""
import sys
from fractions import Fraction
from math import comb, isqrt
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sd_common as sd                                            # noqa: E402
from sd_nine import LINES                                         # noqa: E402
import cypari2                                                    # noqa: E402

pari = cypari2.Pari()
pari.allocatemem(800 * 10**6, silent=True)


def primes_below(n, count):
    out = []
    q = n
    while len(out) < count:
        q -= 1
        if pari.isprime(q):
            out.append(int(q))
    return out


def canonical(K, p):
    """reduced echelon basis (rows) of the column space of K modulo p; returns (pivots, matrix rows x ncols)."""
    rank, piv, R = sd.rref(K.T.copy(), p)
    return piv, R[:rank].astype(np.int64)


def ratrec(a, M):
    """rational reconstruction of a mod M with |num|, den <= sqrt(M/2); None if it fails."""
    bound = isqrt(M // 2)
    r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    return Fraction(r1, s1)


def lift(m, nprimes=40, T=(), nu0=0):
    ps = primes_below(2**26, nprimes)
    data = []
    for p in ps:
        if nu0:
            import sd_nodes
            pr, _ = sd_nodes.problem(m, nu0, p=p)
        else:
            pr = sd.Problem(LINES, m, T=T, p=p)
        dim, K = pr.solve()
        piv, R = canonical(K, p)
        data.append((p, dim, piv, R))
    dims = {d[1] for d in data}
    pivs = {tuple(d[2]) for d in data}
    assert len(dims) == 1 and len(pivs) == 1, (dims, pivs)
    dim = data[0][1]
    pr = sd.Problem(LINES, m, T=T, p=ps[0])
    M = 1
    acc = np.zeros(data[0][3].shape, dtype=object)
    for p, _, _, R in data:
        # CRT: acc mod M, R mod p
        Minv = pow(M, -1, p)
        Ro = R.astype(object)
        acc = acc + ((Ro - acc) * Minv % p) * M
        M *= p
    basis = []
    for i in range(dim):
        row = []
        for c in range(acc.shape[1]):
            fr = ratrec(int(acc[i, c]), M)
            if fr is None:
                return None, pr, ps
            row.append(fr)
        basis.append(row)
    return basis, pr, ps


def to_pari(basis, pr):
    """list of lists [P_0..P_m] of PARI polynomials in X, Y."""
    X, Y = pari('X'), pari('Y')
    out = []
    for row in basis:
        polys = []
        for j in range(pr.m + 1):
            s = pari(0)
            for n, (a, b) in enumerate(pr.mons):
                c = row[j * pr.nm + n]
                if c != 0:
                    s = s + pari('%d/%d' % (c.numerator, c.denominator)) * X**a * Y**b
            polys.append(s)
        out.append(polys)
    return out


def verify(polys, m, T=()):
    """exact check of the local conditions (trivial character only if T is empty; T handled the same way)."""
    X, Y, f, s = pari('X'), pari('Y'), pari('f'), pari('s')
    Tset = set(T)
    e = [(m + 1) // 2 if i in Tset else m // 2 for i in range(len(LINES))]
    N = sum(e) - m - len(Tset) // 2
    good = True
    for i, (c0, c1, c2) in enumerate(LINES):
        # Y = (f - c0 - c1 s)/c2, X = s;  dX = ds, dY = (df - c1 ds)/c2
        sub = [pari.subst(pari.subst(P, Y, (f - c0 - c1 * s) / pari(c2)), X, s) for P in polys]
        for k in range(m + 1):
            allowed = (k + 1) // 2 if i in Tset else k // 2
            order = e[i] - allowed
            if order <= 0:
                continue
            Nk = pari(0)
            for j in range(m - k + 1):
                Nk = Nk + sub[j] * comb(m - j, k) * pari(-c1)**(m - j - k) / pari(c2)**(m - j)
            for l in range(order):
                if pari.polcoef(Nk, l, f) != 0:
                    good = False
    # infinity
    Z0, Z1, Z2, v0, v1, v2 = [pari(n) for n in ('Z0', 'Z1', 'Z2', 'v0', 'v1', 'v2')]
    br = pari(0)
    for j, P in enumerate(polys):
        Ph = pari.subst(pari.subst(P, X, Z1 / Z0), Y, Z2 / Z0) * Z0**N
        br = br + Ph * (Z0 * v1 - v0 * Z1)**j * (Z0 * v2 - v0 * Z2)**(m - j)
    for q in range(m):
        if pari.polcoef(br, q, Z0) != 0:
            good = False
    if pari.poldegree(br, Z0) < 0:
        good = False
    return good


if __name__ == '__main__':
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    tag = sys.argv[2] if len(sys.argv) > 2 else ''
    from sd_nine import CELLS                                     # noqa: E402
    T = ()
    nu0 = 0
    if tag == 'edges':
        T = tuple(CELLS.index(c) for c in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    if tag.startswith('nu'):
        nu0 = int(tag[2:])
    out = []
    ok = True
    basis, pr, ps = lift(m, T=T, nu0=nu0)
    if basis is None:
        print('rational reconstruction failed with %d primes' % len(ps))
        print('# DIFFERS')
        sys.exit()
    polys = to_pari(basis, pr)
    out.append('m = %d, character %s: dimension modulo each of %d primes below 2^26: %d; same pivot columns for '
               'all primes' % (m, tag or 'trivial', len(ps), len(basis)))
    hmax = max(max(abs(c.numerator), c.denominator) for row in basis for c in row) if basis else 0
    out.append('lifted to Q: largest numerator or denominator has %d decimal digits' % len(str(hmax)))
    for n, pl in enumerate(polys):
        g = verify(pl, m, T=T)
        out.append('tensor %d: local conditions on the nine lines and at infinity hold exactly: %s' % (n + 1, g))
        ok &= g
    out.append('dimension over Q = %d (lower bound: %d verified independent tensors; upper bound: dimension mod p)'
               % (len(basis), len(basis)))
    name = 'sd_basis_m%d%s.txt' % (m, '_' + tag if tag else '')
    with open(HERE / name, 'w') as fh:
        fh.write('\\\\ Written by an AI model, not read by a person. Basis of H_%d (%s): vectors [P_0,...,P_%d].\n'
                 % (m, tag or 'trivial character', m))
        for pl in polys:
            fh.write(str(pari.Vec(pl)) + '\n')
    print('\n'.join(out))
    print('# matches' if ok else '# DIFFERS')
