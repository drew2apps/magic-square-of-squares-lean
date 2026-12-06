# Written by an AI model, not read by a person.
"""L8 (round 18, after review z48), (HC2): a second implementation of hourglass_fixed_prime_power's per-prime-power
search, for the rerun to p^k <= 10^9 that does not use the original Python.  Experiment (tier D), not counted.

It is written from the description in hgfix.py's docstrings and NOTES.md (the two shapes (2a), (2b), step A without
q, step B from the square factors of Re and Im of pi^(2t)), and keeps the same counting conventions so that the
statistics can be compared: cands (number of candidate primes q), fourth (fourth-power norms met in step A), tests
(exact relation evaluations), zeroC (zero C, must be 0), sols.  It imports nothing from hgfix.py and does not use
PARI: primes, square roots of -1, factoring, fourth roots and prime-power tests are sympy 1.14.0
(primerange, sqrt_mod, factorint, integer_nthroot, perfect_power, isprime), and the Gaussian arithmetic is its own.

usage (repository root):
  python3 -I experiments/seven_squares/fixed_cofactor_sweeps_extended/hc2_indep.py range LO HI KMIN   prime powers LO < p^k <= HI, p = 1 (mod 4),
                                                                     k >= KMIN (KMIN = 2 with the C port for k = 1)
  python3 -I experiments/seven_squares/fixed_cofactor_sweeps_extended/hc2_indep.py primes K P1,P2,...  the prime powers P^K for the primes given
Output: one COUNTS line (pk with_cand cands fourth tests zeroC sols maxk), then a SOL line per configuration."""
import sys
from math import gcd, isqrt
from sympy import primerange, factorint, integer_nthroot, perfect_power, isprime
from sympy.ntheory.residue_ntheory import sqrt_mod

SIGNS = ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))


def mul(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def conj(x): return (x[0], -x[1])
def plus(*xs): return (sum(x[0] for x in xs), sum(x[1] for x in xs))
def sc(c, x): return (c * x[0], c * x[1])


def two_squares(p):
    """the pair (a, b), a > b > 0, a^2 + b^2 = p (p prime, 1 mod 4), by Euclid's algorithm on (p, sqrt(-1) mod p)."""
    r = sqrt_mod(p - 1, p)
    x, y = p, r
    while y * y > p: x, y = y, x % y
    z = isqrt(p - y * y)
    assert y * y + z * z == p
    return (max(y, z), min(y, z))


def powers(g, n):
    out = [(1, 0)]
    for _ in range(n): out.append(mul(out[-1], g))
    return out


def prime_power_of(r):
    """(q, l) when r = q^l with q prime, l >= 1; None otherwise."""
    if r < 2: return None
    if isprime(r): return (r, 1)
    pp = perfect_power(r)
    if pp and isprime(pp[0]): return (int(pp[0]), int(pp[1]))
    return None


def search(p, k, w=(1, 1), qlist=None):
    """w = (num, den): the third line weighted num/den (planted controls only; the problem itself has (1, 1));
    qlist: a fixed {q: H} in place of the candidate list (controls only)."""
    wn, wd = w
    a, b = two_squares(p)
    PW = powers((a, b), 4 * k)
    def Pi(m): return PW[4 * m] if m >= 0 else conj(PW[-4 * m])
    P = Pi(k); cP = conj(P)
    st = dict(cands=0, fourth=0, tests=0, zeroC=0); sols = []

    def holds(q, l, sg, lines, e):
        """exact evaluation of e1 x1 + e2 x2 + e3 x3 for the three lines, x(m, n) = p^(2(k-|m|)) q^(2(l-|n|))
        Im(Pi_m Sigma_n), the third line weighted num/den."""
        SW = powers(sg, 4 * l)
        def Sg(n): return SW[4 * n] if n >= 0 else conj(SW[-4 * n])
        st['tests'] += 1
        x = [p ** (2 * (k - abs(m))) * q ** (2 * (l - abs(n))) * mul(Pi(m), Sg(n))[1] for (m, n) in lines]
        tot = wd * (e[0] * x[0] + e[1] * x[1]) + wn * e[2] * x[2]
        if tot == 0: sols.append((p, k, q, l, sg, lines, e))

    def prim(C):
        c = gcd(abs(C[0]), abs(C[1]))
        return (None, 0) if c == 0 else ((C[0] // c, C[1] // c), c)

    # step A: shape (2a) with third line (m, l), |m| < k; C is free of q
    for m in range(-k + 1, k):
        for e in SIGNS:
            C = plus(sc(wd * e[0], P), sc(-wd * e[1], cP), sc(wn * e[2] * p ** (2 * (k - abs(m))), Pi(m)))
            g, c = prim(C)
            if c == 0: st['zeroC'] += 1; continue
            N = g[0] ** 2 + g[1] ** 2
            if N <= 1: continue
            r, exact = integer_nthroot(N, 4)
            if not exact: continue
            st['fourth'] += 1
            ql = prime_power_of(int(r))
            if ql is None: continue
            q, l = ql
            if q % 4 != 1 or q == p: continue
            s0 = two_squares(q)
            for sg in (s0, conj(s0)): holds(q, l, sg, [(k, l), (k, -l), (m, l)], e)

    # step B: candidate primes q from the square factors of Re and Im of pi^(2t), 1 <= t <= 2k
    cand = {}
    for t in (range(1, 2 * k + 1) if qlist is None else ()):
        for v in PW[2 * t]:
            v = abs(v)
            if v < 25: continue
            for q, ex in factorint(v).items():
                if ex >= 2 and q % 4 == 1: cand[q] = max(cand.get(q, 0), ex // 2)
    if qlist is not None: cand = dict(qlist)
    st['cands'] = len(cand)
    for q in sorted(cand):
        H = cand[q]
        s0 = two_squares(q)
        for sg in (s0, conj(s0)):
            SP = powers(sg, 2 * H)

            def via(Cp, h, lines_of, e):
                g, c = prim(Cp)
                if c == 0: st['zeroC'] += 1; return
                N = g[0] ** 2 + g[1] ** 2; v = 0
                while N % q == 0: N //= q; v += 1
                if N != 1 or (v + 2 * h) % 4: return
                l = (v + 2 * h) // 4
                if l > h: holds(q, l, sg, lines_of(l), e)

            for h in range(1, H + 1):
                S2, cS2 = SP[2 * h], conj(SP[2 * h])
                for e in SIGNS:
                    base = mul(S2, plus(sc(wd * e[0], P), sc(-wd * e[1], cP)))
                    for m in range(-k, k + 1):
                        Cp = plus(base, mul(sc(wn * e[2] * p ** (2 * (k - abs(m))), Pi(m)), cS2))
                        via(Cp, h, lambda l, m=m, h=h: [(k, l), (k, -l), (m, l - h)], e)
                    for m3 in range(-k + 1, k):
                        b2 = mul(S2, plus(sc(wd * e[0], P), sc(wn * e[2] * p ** (2 * (k - abs(m3))), Pi(m3))))
                        for s, c in ((1, P), (-1, sc(-1, cP))):
                            Cp = plus(b2, mul(sc(wd * e[1], c), cS2))
                            via(Cp, h, lambda l, m3=m3, h=h, s=s: [(k, l), (k, s * (l - h)), (m3, l)], e)
                for e in SIGNS:      # lines with n = 0: l = h
                    for m in range(1, k + 1): holds(q, h, sg, [(k, h), (k, -h), (m, 0)], e)
                    for m3 in range(-k + 1, k): holds(q, h, sg, [(k, h), (k, 0), (m3, h)], e)
    return sols, st


def main():
    todo = []
    if sys.argv[1] == 'range':
        LO, HI, KMIN = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        top = HI if KMIN <= 1 else isqrt(HI)
        for p in primerange(5, top + 1):
            if p % 4 != 1: continue
            k = 1
            while p ** k <= HI:
                if k >= KMIN and p ** k > LO: todo.append((int(p), k))
                k += 1
    else:
        K = int(sys.argv[2]); todo = [(int(x), K) for x in sys.argv[3].split(',') if x]
    tot = dict(pk=0, with_cand=0, cands=0, fourth=0, tests=0, zeroC=0, sols=0); maxk = 0; allsols = []
    for p, k in todo:
        sols, st = search(p, k)
        tot['pk'] += 1; tot['with_cand'] += st['cands'] > 0
        for x in ('cands', 'fourth', 'tests', 'zeroC'): tot[x] += st[x]
        tot['sols'] += len(sols); allsols += sols; maxk = max(maxk, k)
    print('COUNTS ' + ' '.join('%s=%d' % kv for kv in tot.items()) + ' maxk=%d' % maxk)
    for s in allsols: print('SOL', s)


if __name__ == '__main__':
    main()
