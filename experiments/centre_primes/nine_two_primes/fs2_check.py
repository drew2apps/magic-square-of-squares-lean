#!/usr/bin/env python3
# Written by an AI model (N9), not read by a person.
"""Brute-force test of Proposition FS2 (g = 1) on the actual first-step polynomials, l <= LMAX.

For every case with pattern B at pi (S2 of role c or d), B_j(w) = P_j(0, w) (nine2.polys) depend only on l, S1, the
roles of X1, X2, S1 and the signs.  Lemma FS with g = 1 says: B1(w0) = B2(w0) = 0 in Z[i]/pi^2 = Z/p^2 with w0 a unit.
FS2 says this forces p^2 | 2^n - 1 or p^2 | 2^n + 1, n = |e(a) - e(b)| / gcd(m, 2l).  Here, for p in PRIMES, every
unit residue w mod p^2 is tried; the script asserts: a common root mod p^2 exists  =>  p^2 | 2^n +- 1, and counts how
often the right-hand side holds (so the test is not vacuous: for p = 5, l >= 5 common roots do occur).
It also checks the converse direction is not claimed (reports cases with p^2 | 2^n +- 1 but no common root).
Ends with '# matches' against fs2_check_<LMAX>.txt.
"""
import sys, os, math, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
PRIMES = (5, 13, 17, 29, 37, 41)

def cases_k2(l):
    k = 2
    X1, X2 = (k, l), (k, -l)
    for b in range(-l + 1, l):
        S1 = (k, b)
        for S2 in [(0, l), (1, l), (1, -l)]:
            for perm in itertools.permutations([X1, X2, S1, S2]):
                if perm.index(S2) < 2: continue          # pattern B at pi only
                for signs in itertools.product((1, -1), repeat=3):
                    yield S1, S2, perm, signs

def Bpolys(l, S1, perm, signs):
    """Coefficient dicts {exponent: coeff} of B1 = P1(0, w), B2 = P2(0, w).  T(v)(0, w) = -w^(l - beta) if alpha = k."""
    k = 2
    va, vb, vc, vd = perm; sb, sc, sd = signs
    def T0(v):
        return {l - v[1]: -1} if v[0] == k else {}
    def comb(terms):
        out = {}
        for c, d in terms:
            for e, x in d.items(): out[e] = out.get(e, 0) + c * x
        return {e: x for e, x in out.items() if x}
    B1 = comb([(sc, T0(vc)), (-1, T0(va)), (-sb, T0(vb))])
    B2 = comb([(sd, T0(vd)), (-1, T0(va)), (sb, T0(vb))])
    return B1, B2

def main(L):
    lines = []
    for l in range(1, L + 1):
        seen = {}
        for S1, S2, perm, signs in cases_k2(l):
            B1, B2 = Bpolys(l, S1, perm, signs)
            m = l - S1[1]
            e = {perm.index((2, l)): 0, perm.index(S1): m, perm.index((2, -l)): 2 * l}
            n = abs(e[0] - e[1]) // math.gcd(m, 2 * l)
            key = (tuple(sorted(B1.items())), tuple(sorted(B2.items())), n)
            seen[key] = 1
        roots = rhs = both = 0
        for (B1, B2, n) in seen:
            for p in PRIMES:
                M = p * p
                has = False
                for w in range(1, M):
                    if w % p == 0: continue
                    if sum(c * pow(w, ex, M) for ex, c in B1) % M == 0 and sum(c * pow(w, ex, M) for ex, c in B2) % M == 0:
                        has = True; break
                r = ((2**n - 1) % M == 0) or ((2**n + 1) % M == 0)
                assert (not has) or r, ('FS2 fails', l, B1, B2, n, p)
                roots += has; rhs += r; both += has and r
        line = 'l=%d distinct_first_step_pairs=%d common_root_mod_p2=%d rhs_holds=%d' % (l, len(seen), roots, rhs)
        print(line, flush=True); lines.append(line)
    return lines

if __name__ == '__main__':
    L = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 6
    lines = main(L)
    ref = os.path.join(HERE, 'fs2_check_%d.txt' % L)
    if '--write' in sys.argv:
        open(ref, 'w').write('\n'.join(lines) + '\n'); print('# wrote', ref)
    elif os.path.exists(ref):
        assert open(ref).read().split('\n')[:-1] == lines; print('# matches')
    else:
        print('# no reference file', ref)
