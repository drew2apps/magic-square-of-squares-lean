#!/usr/bin/env python3
# Written by an AI model (N9), not read by a person.
"""The last step of Theorems 90 and 124 (NINE_TWO_PRIMES.md section 4): pattern B at both places.

By Proposition FS2 and the exact table fs2_primes_180.txt (K <= 90) resp. fs2_primes_248.txt (K <= 124), a solution
with k, l <= K in pattern BB has p, q in {5, 13, 17} (K <= 90) resp. {5, 13, 17, 1093} (K <= 124), p != q, and
g = h = 1 (every exponent in the table is <= 3), i.e. S1 = (k, +-(l-1)), S2 = (k-1, +-l), and {S1, S2} = {c, d}.
For every such case, every pair (p, q) that FS2 admits for that case (uniform.analyse), and both Gaussian primes
above p and above q, the script evaluates P1 and P2 exactly at z0 = (pi/pibar)^2, w0 = (sigma/sigmabar)^2.
A solution needs both to vanish.  Asserted: never.  Control (--unfiltered KMAX): the same evaluation for every
ordered pair of distinct primes in {5, 13, 17} with no FS2 filter, all k, l <= KMAX: also never.
It also re-asserts, for every enumerated case in patterns AB and BA, that uniform.analyse closes it, and (first output
line) checks the mixed patterns AB / BA for all k (resp. l) <= K: for every prime q of the table, h <= v_q/2 and
d <= h, no prime P = 1 mod 4, P != q, has P^2 | Re or Im of sigma^(2d) (Lemma S, exact).
Positive control (review z33, run 14; asserted, prints nothing, so the outputs are unchanged): for every evaluated
case and sign triple, P1 = P2 = 0 at the degenerate point (1, 1), where every T(v) vanishes; and for every evaluated
case, pair (p, q) and pair of points, at the first sign triple, with G_v = pi^(k+al) pibar^(k-al) sigma^(l+be)
sigmabar^(l-be) for the Gaussian primes pi, sigma of the points and x_v = Im(G_v^2): e^2 - x_v and e^2 + x_v are
squares (the parametrisation gives real lines of squares) and P1 = z0^k w0^l (2i/e^2)(s_c x_c - x_a - s_b x_b),
P2 = z0^k w0^l (2i/e^2)(s_d x_d - x_a + s_b x_b) exactly. A wrong evaluator (e.g. a sign flip in T) fails these.
Ends with '# matches' against direct<K>.txt / direct90_unfiltered_<K>.txt (--write to create).
"""
import sys, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import uniform as U
import cypari2
pari = cypari2.Pari()
I = pari('I')
GP = {5: (2, 1), 13: (3, 2), 17: (4, 1), 1093: (33, 2)}
GP_UNF = (5, 13, 17)

def T_at(v, k, l, z0, w0):
    a, b = v
    return z0**(k + a) * w0**(l + b) - z0**(k - a) * w0**(l - b)

def evals(k, l, perm, signs, z0, w0):
    va, vb, vc, vd = perm; sb, sc, sd = signs
    t = {v: T_at(v, k, l, z0, w0) for v in perm}
    P1 = sc * t[vc] - t[va] - sb * t[vb]
    P2 = sd * t[vd] - t[va] + sb * t[vb]
    return P1, P2

def bb_cases(k, l, gmax=1):
    """Supports with g, h <= gmax (pattern BB forces 2g <= v_p and 2h <= v_q, v from the table)."""
    X1, X2 = (k, l), (k, -l)
    S1s = sorted({(k, s * (l - h)) for h in range(1, gmax + 1) if l - h >= 0 for s in (1, -1)})
    S2s = []
    for g in range(1, gmax + 1):
        a = k - g
        if a == 0: S2s.append((0, l))
        elif a > 0: S2s += [(a, l), (a, -l)]
    for S1 in S1s:
        for S2 in S2s:
            for perm in itertools.permutations([X1, X2, S1, S2]):
                yield S1, S2, perm

def points(p):
    a, b = GP[p]
    return [((a + b * I) / (a - b * I))**2, ((a - b * I) / (a + b * I))**2]

def gauss_primes(p):
    """The Gaussian primes pi with points(p)[j] = (pi/pibar)^2, in the same order."""
    a, b = GP[p]
    return [a + b * I, a - b * I]

def control(k, l, perm, signs, p, q, z0, w0, pi, si):
    """Review z33's positive control: the integer identity behind T (asserted; see the docstring)."""
    va, vb, vc, vd = perm; sb, sc, sd = signs
    e2 = (p**k * q**l)**2
    pib, sib = pari.conj(pi), pari.conj(si)
    assert (pi / pib)**2 == z0 and (si / sib)**2 == w0
    x = {}
    for v in perm:
        al, be = v
        G = pi**(k + al) * pib**(k - al) * si**(l + be) * sib**(l - be)
        xv = int(pari.imag(G**2))
        assert e2 - xv >= 0 and pari.issquare(e2 - xv) and pari.issquare(e2 + xv), ('not a square', k, l, v, p, q)
        x[v] = xv
    P1, P2 = evals(k, l, perm, signs, z0, w0)
    pref = z0**k * w0**l * 2 * I / e2
    assert P1 == pref * (sc * x[vc] - x[va] - sb * x[vb]), ('control P1', k, l, perm, signs, p, q)
    assert P2 == pref * (sd * x[vd] - x[va] + sb * x[vb]), ('control P2', k, l, perm, signs, p, q)

def mixed_check():
    """Patterns AB / BA (written proof, section 4): for every prime q of the table, every h <= v_q/2 and d <= h, no
    prime P = 1 mod 4, P != q, has P^2 | Re(sigma^(2d)) or P^2 | Im(sigma^(2d)).  Returns the number of (q, d) checked."""
    n = 0
    for q, dd in U.FS2.items():
        hmax = max(dd.values()) // 2
        for d in range(1, hmax + 1):
            assert U.lemma_s_primes(q, d, 1) == [], (q, d)
            n += 1
    return n

def main(K, unfiltered=False):
    lines = ['mixed patterns: Lemma S checked for %d (q, d)' % mixed_check()]
    gmax = max(v for d in U.FS2.values() for v in d.values()) // 2
    for k in range(1, K + 1):
        for l in range(1, K + 1):
            nbb = nev = nab = 0
            for S1, S2, perm in bb_cases(k, l, gmax):
                out = U.analyse(k, l, S1, S2, perm)
                if not (out['piB'] and out['siB']):
                    if out['piB'] != out['siB']:
                        assert out['verdict'] in ('AB-closed', 'BA-closed'), (k, l, perm, out); nab += 1
                    continue
                nbb += 1
                pairs = [(p, q) for p in GP_UNF for q in GP_UNF if p != q] if unfiltered else out['pairs']
                assert all(p in GP and q in GP for (p, q) in pairs), pairs
                for (p, q) in pairs:
                    for z0, pi in zip(points(p), gauss_primes(p)):
                        for w0, si in zip(points(q), gauss_primes(q)):
                            for j, signs in enumerate(itertools.product((1, -1), repeat=3)):
                                assert evals(k, l, perm, signs, 1, 1) == (0, 0), ('control (1, 1)', k, l, perm, signs)
                                if j == 0:
                                    control(k, l, perm, signs, p, q, z0, w0, pi, si)
                                P1, P2 = evals(k, l, perm, signs, z0, w0)
                                nev += 1
                                assert not (P1 == 0 and P2 == 0), ('SOLUTION', k, l, perm, signs, p, q)
            if nev or k == l:
                line = 'k=%d l=%d bb_supports_x_roles=%d ab_ba_closed=%d evaluations=%d solutions=0' % (k, l, nbb, nab, nev)
                lines.append(line)
    tot = sum(int(x.split('evaluations=')[1].split()[0]) for x in lines[1:])
    lines.append('total evaluations=%d solutions=0' % tot)
    for x in lines: print(x)
    return lines

if __name__ == '__main__':
    unf = '--unfiltered' in sys.argv
    K = int([x for x in sys.argv[1:] if x.isdigit()][0]) if any(x.isdigit() for x in sys.argv[1:]) else 90
    assert K <= 124       # factor tables committed: n <= 180 and n <= 248 (n <= 300 was not reached by PARI here)
    if K > 90:
        U.use_table(248)
        assert max(v for d in U.FS2.values() for v in d.values()) <= 3 and set(U.FS2) == set(GP)
    else:
        assert max(v for d in U.FS2.values() for v in d.values()) <= 3 and set(U.FS2) == set(GP_UNF)
    lines = main(K, unf)
    ref = os.path.join(HERE, 'direct90_unfiltered_%d.txt' % K if unf else 'direct%d.txt' % K)
    if '--write' in sys.argv:
        open(ref, 'w').write('\n'.join(lines) + '\n'); print('# wrote', ref)
    elif os.path.exists(ref):
        assert open(ref).read().split('\n')[:-1] == lines; print('# matches')
    else:
        print('# no reference file', ref)
