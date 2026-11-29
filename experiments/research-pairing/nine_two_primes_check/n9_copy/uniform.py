#!/usr/bin/env python3
# Written by an AI model (N9), not read by a person.
"""Case-by-case check of the case analysis of NINE_TWO_PRIMES.md section 4 (Theorems 90/124), every case, k, l <= KMAX.

For each case (support, assignment, signs; the enumeration of nine2.py) the script recomputes, from the vectors alone:
 - the pattern at pi ('A' if S2 has role a or b, else 'B') and at sigma (same with S1);
 - in pattern B at pi: the FS2 exponent n = |e(a) - e(b)| / gcd(m, 2l) (e(X1) = 0, e(S1) = m = l - beta, e(X2) = 2l) and
   the admissible p: primes = 1 mod 4 with p^(2g) | 2^n - 1 or 2^n + 1 (from the exact table fs2_primes_180.txt,
   valid for n <= 180, or fs2_primes_<N>.txt after use_table(N)), g = k - alpha;  at sigma the same with n' = |f(a) - f(b)| / gcd(m', 2k), q, h = l - |beta|;
 - in pattern A at pi: d = gcd(m, 2l) <= h (asserted) and Lemma S: p^(2g) divides Re or Im of sigma^(2d), N(sigma) = q;
   at sigma likewise with d' = gcd(m', 2k) <= g;
 - the verdict of the proof: AA closed (Prop. A); AB / BA closed when for no admissible q (resp. p) the number
   Re or Im of sigma^(2d) (resp. pi^(2d')) has a square prime factor P = 1 mod 4, P != q, of exponent >= 2g; BB closed when the admissible p, q are all equal to one prime or absent; otherwise the case is listed as
   'BB-left' with its (p, q, g, h) (decided by direct90.py).
With --resultants (KMAX <= 6) it also checks the closed form |Res_w(B1, B2)| = (2^n +- 1)^d of Prop. FS (PARI).
Ends with '# matches' against uniform_<KMAX>.txt (written with --write).
"""
import sys, os, math, itertools

HERE = os.path.dirname(os.path.abspath(__file__))
ROLES = 'abcd'

def load_fs2(path):
    """{p: {n: v_p(2^n - 1) or v_p(2^n + 1) (whichever is >= 2)}} for n <= 180."""
    tab = {}
    for line in open(path):
        parts = line.split()
        p = int(parts[0][2:])
        for x in parts[1:]:
            lhs, v = x.split(':v=')
            n = int(lhs[2:-2])
            tab.setdefault(p, {})[n] = int(v)
    return tab

NMAX = 180
FS2 = load_fs2(os.path.join(HERE, 'fs2_primes_180.txt'))

def use_table(nmax):
    """Switch to the exact table fs2_primes_<nmax>.txt (valid for n <= nmax)."""
    global NMAX, FS2
    NMAX = nmax
    FS2 = load_fs2(os.path.join(HERE, 'fs2_primes_%d.txt' % nmax))

def two_squares(p):
    a = 1
    while True:
        b2 = p - a * a
        b = math.isqrt(b2)
        if b * b == b2: return a, b
        a += 1

def lemma_s_primes(q, d, gap):
    """Primes P = 1 mod 4, P != q, with P^(2 gap) dividing Re(sigma^(2d)) or Im(sigma^(2d)), N(sigma) = q (exact;
    trial division, the numbers are below q^d).  Lemma S: pattern A at the other place needs such a P."""
    a, b = two_squares(q)
    x, y = 1, 0
    for _ in range(2 * d): x, y = x * a - y * b, x * b + y * a
    out = set()
    for N in (abs(x), abs(y)):
        assert 0 < N < q**d
        P = 2
        while P * P <= N:
            if N % P == 0:
                e = 0
                while N % P == 0: N //= P; e += 1
                if P % 4 == 1 and P != q and e >= 2 * gap: out.add(P)
            P += 1
        # a leftover N > 1 is a prime to the first power: never enough, as gap >= 1
    return sorted(out)

def cases(k, l):
    X1, X2 = (k, l), (k, -l)
    S1s = [(k, b) for b in range(-l + 1, l)]
    S2s = [(a, l) for a in range(0, k)] + [(a, -l) for a in range(1, k)]
    for S1 in S1s:
        for S2 in S2s:
            for perm in itertools.permutations([X1, X2, S1, S2]):
                for signs in itertools.product((1, -1), repeat=3):
                    yield S1, S2, perm, signs

def admissible_primes(n, gap):
    """Primes p = 1 mod 4 with p^(2*gap) | 2^n - 1 or 2^n + 1 (n <= 180, from the exact table)."""
    assert 1 <= n <= NMAX
    return sorted(p for p, d in FS2.items() if d.get(n, 0) >= 2 * gap)

def analyse(k, l, S1, S2, perm):
    X1, X2 = (k, l), (k, -l)
    role = {v: ROLES[i] for i, v in enumerate(perm)}
    piB = role[S2] in 'cd'; siB = role[S1] in 'cd'
    g = k - S2[0]; h = l - abs(S1[1]); m = l - S1[1]
    eps = 1 if S2[1] == l else -1
    mp = k - eps * S2[0]
    e = {X1: 0, S1: m, X2: 2 * l}
    f = {X1: 0, S2: mp, X2: 2 * k}
    a, b = perm[0], perm[1]
    out = dict(piB=piB, siB=siB, g=g, h=h)
    if piB:
        n = abs(e[a] - e[b]) // math.gcd(m, 2 * l)
        assert abs(e[a] - e[b]) % math.gcd(m, 2 * l) == 0 and 1 <= n <= 2 * l
        out['P'] = admissible_primes(n, g); out['n'] = n
    else:
        d = math.gcd(m, 2 * l); assert d <= h; out['d'] = d
    if siB:
        n2 = abs(f[a] - f[b]) // math.gcd(mp, 2 * k)
        assert abs(f[a] - f[b]) % math.gcd(mp, 2 * k) == 0 and 1 <= n2 <= 2 * k
        out['Q'] = admissible_primes(n2, h); out['n2'] = n2
    else:
        d2 = math.gcd(mp, 2 * k); assert d2 <= g; out['d2'] = d2
    # verdict
    if not piB and not siB:
        out['verdict'] = 'A'                      # Proposition A
    elif piB and siB:
        pairs = [(p, q) for p in out['P'] for q in out['Q'] if p != q]
        out['verdict'] = 'BB-left' if pairs else 'BB-closed'
        out['pairs'] = pairs
    elif siB:                                     # pi: A, sigma: B.  Lemma S: p^(2g) | Re or Im of sigma^(2d)
        ok = [q for q in out['Q'] if lemma_s_primes(q, out['d'], g)]
        out['verdict'] = 'AB-left' if ok else 'AB-closed'
    else:                                         # pi: B, sigma: A.  Lemma S at sigma: q^(2h) | Re/Im pi^(2 d2)
        ok = [p for p in out['P'] if lemma_s_primes(p, out['d2'], h)]
        out['verdict'] = 'BA-left' if ok else 'BA-closed'
    return out

def check_resultants(k, l, S1, S2, perm, signs, out):
    sys.path.insert(0, HERE)
    import nine2 as N
    pari, z, w = N.pari, N.z, N.w
    P1, P2 = N.polys(k, l, perm, signs)
    if out['piB']:
        R = abs(int(pari.polresultant(pari.subst(P1, z, 0), pari.subst(P2, z, 0), w)))
        n = out['n']; d = math.gcd(l - S1[1], 2 * l)
        assert R in ((2**n + 1)**d, (2**n - 1)**d), ('closed form pi', k, l, perm, signs, R, n, d)
    if out['siB']:
        R = abs(int(pari.polresultant(pari.subst(P1, w, 0), pari.subst(P2, w, 0), z)))
        eps = 1 if S2[1] == l else -1
        n = out['n2']; d = math.gcd(k - eps * S2[0], 2 * k)
        assert R in ((2**n + 1)**d, (2**n - 1)**d), ('closed form sigma', k, l, perm, signs, R, n, d)

def main(K, resultants=False):
    lines = []
    for k in range(1, K + 1):
        for l in range(1, K + 1):
            st = {}
            left = set()
            for S1, S2, perm, signs in cases(k, l):
                out = analyse(k, l, S1, S2, perm)
                st[out['verdict']] = st.get(out['verdict'], 0) + 1
                if out['verdict'] == 'BB-left':
                    for (p, q) in out['pairs']: left.add((p, q, out['g'], out['h']))
                assert out['verdict'] in ('A', 'AB-closed', 'BA-closed', 'BB-closed', 'BB-left'), (k, l, out)
                if resultants: check_resultants(k, l, S1, S2, perm, signs, out)
            line = 'k=%d l=%d ' % (k, l) + ' '.join('%s=%d' % (x, st[x]) for x in sorted(st))
            if left: line += ' BB-left-pairs=' + ','.join('(%d,%d,g%d,h%d)' % t for t in sorted(left))
            print(line, flush=True); lines.append(line)
    return lines

if __name__ == '__main__':
    K = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 4
    lines = main(K, '--resultants' in sys.argv)
    ref = os.path.join(HERE, 'uniform_%d%s.txt' % (K, '_res' if '--resultants' in sys.argv else ''))
    if '--write' in sys.argv:
        open(ref, 'w').write('\n'.join(lines) + '\n'); print('# wrote', ref)
    elif os.path.exists(ref):
        assert open(ref).read().split('\n')[:-1] == lines; print('# matches')
    else:
        print('# no reference file', ref)
