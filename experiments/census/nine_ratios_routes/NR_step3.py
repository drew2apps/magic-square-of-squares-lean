#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

NR_step3.py: step 3 of SECOND_DESCENT_CHAIN.md (the local step) with FIVE classes, delta_4 kept, for the four
twice-square members used by the NR-1 routes: (719,161), (809,409), (991,263), (223,167).

Part 1 (own test, written for this folder from the statement of the step; no code shared with gauss_descent.py,
indep_class.py, tuple_descent.py or experiments/census/local_step_exhaustion):
  classes   D_0 = D_8 = {i^a d : d | mn squarefree},  D_4 = {1, i} (S = 2k^2),  D_L = D_U = (1+i){i^a d : d | odd
            part of m^2 - n^2 squarefree}  (the Lemma of GAUSS_DESCENT.md section 1; taken as given);
  local     at a prime p, a tuple survives if some primitive (u, v) in Z_p^2 gives, for all five forms and every
            place w of Q(i) above p, a value in the class of delta_j in K_w^*/K_w^*2.  The set W_p of patterns is
            found by a Hensel-lifted search: points lambda (x, 1), lambda (1, p y), x, y modulo p^k, lambda over
            Z_p^*/Z_p^*2 made trivial in K_w where it is; a point whose labels are not all decided at precision
            k (a form of valuation >= k, at 2: v_pi + 5 > 2k) is divided into p points at precision k + 1, up to
            a maximal depth, where an undecided label is kept as a wildcard (so W_p is a superset: exclusions
            are sound, and the true tuples can never be removed).
  labels    p = 2: (v_pi mod 2, the unit modulo pi^5 up to the squares of units);  p = 1 mod 4: at each of the two
            places (v mod 2, residue symbol of the unit);  p = 3 mod 4: (v mod 2, residue symbol of the norm of
            the unit).
  control   for p = 2, 3, 5, 7 every primitive pair (u, v) modulo p^k (no scaling rule) with all labels decided
            must match a pattern of W_p.
  primes    2, the odd primes up to 61, and the primes below 1000 dividing mn(m^2 - n^2)S.
Part 2: runs the repository's two five-class programs on the same ratios (subprocess, their own directories) and
reads their last lines: scripts/census/second_descent/indep_class.py and scripts/census/gauss_descent/gauss_descent.py.
Skip part 2 with --own.  Deterministic; run times are not printed (they are in NOTES.md).  Needs numpy.
usage (from the repository root):  python3 -I experiments/census/nine_ratios_routes/NR_step3.py [--own] [m,n ...]
"""
import sys, pathlib, subprocess, re, itertools
from math import isqrt, gcd
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]

# ------------------------------------------------------------------ Gaussian integers as pairs
def gm(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def gn(x): return x[0] * x[0] + x[1] * x[1]

def is_gsquare(w):
    a, b = w; N = a * a + b * b; s = isqrt(N)
    if s * s != N: return False
    if (s + a) % 2: return False
    x2, y2 = (s + a) // 2, (s - a) // 2
    x, y = isqrt(x2), isqrt(y2)
    return x * x == x2 and y * y == y2 and (2 * x * y == b or -2 * x * y == b)

def primes_of(N):
    N = abs(N); out = []; p = 2
    while p * p <= N:
        if N % p == 0:
            out.append(p)
            while N % p == 0: N //= p
        p += 1
    if N > 1: out.append(N)
    return out

def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)

# ------------------------------------------------------------------ labels
_U2 = {}
def _two_tables():
    if not _U2:
        red = lambda z: ((z[0] - 4 * ((z[1] - z[1] % 4) // 4)) % 8, z[1] % 4)       # modulo pi^5 = (4 + 4i) up to a unit, and 8
        units = [(a, b) for a in range(8) for b in range(4) if (a + b) % 2 == 1]
        sq = {red(gm(u, u)) for u in units}
        assert len(units) == 16 and len(sq) == 2
        _U2['red'] = red; _U2['sq'] = sorted(sq)
    return _U2

def label2(z, k):
    """Class of z in Q_2(i)^*/squares when z is known modulo 2^k; None if not decided."""
    N = gn(z)
    if N == 0: return None
    v = 0
    while N % 2 == 0: N //= 2; v += 1
    if v + 5 > 2 * k: return None
    w = z
    for _ in range(v):                       # divide by 1 + i:  z (1 - i) / 2
        w = ((w[0] + w[1]) // 2, (w[1] - w[0]) // 2)
    T = _two_tables(); r = T['red'](w)
    return (v % 2, min(T['red'](gm(r, s)) for s in T['sq']))

_ROOT = {}
def sqrt_m1(p, K):
    if (p, K) not in _ROOT:
        g = next(x for x in range(2, p) if leg(x, p) == -1); r = pow(g, (p - 1) // 4, p); M = p
        for _ in range(K):
            M *= p; r = (r - (r * r + 1) * pow(2 * r, -1, M)) % M
        _ROOT[(p, K)] = r % p ** K
    return _ROOT[(p, K)]

KBIG = 30
def label_split(z, p, k):
    r = sqrt_m1(p, KBIG); M = p ** KBIG; out = []
    for rr in (r, M - r):
        t = (z[0] + z[1] * rr) % M; v = 0
        if t == 0: out.append(None); continue
        while t % p == 0: t //= p; v += 1
        out.append(None if v >= k else (v % 2, leg(t, p)))
    return tuple(out)

def label_inert(z, p, k):
    a, b = z
    if a == 0 and b == 0: return None
    v = 0
    while a % p == 0 and b % p == 0: a //= p; b //= p; v += 1
    if v >= k: return None
    return (v % 2, leg(a * a + b * b, p))

def label(z, p, k):
    if p == 2: return label2(z, k)
    return label_split(z, p, k) if p % 4 == 1 else label_inert(z, p, k)

def undecided(lab, p):
    if lab is None: return True
    return p % 4 == 1 and (lab[0] is None or lab[1] is None)

def matches(pat, lab, p):
    """pat: a label with possible wildcards (None); lab: a decided label."""
    if pat is None: return True
    if p % 4 == 1: return all(a is None or a == b for a, b in zip(pat, lab))
    return pat == lab

# ------------------------------------------------------------------ the system
def forms(m, n, u, v):
    return [(m * v, n * u), (n * v, m * u), (u, v), (m * u - n * v, n * u - m * v), (m * u + n * v, n * u + m * v)]

def class_sets(m, n):
    def gen(prs, mult):
        out = []
        for a in (0, 1):
            for c in itertools.product((0, 1), repeat=len(prs)):
                d = 1
                for ci, p in zip(c, prs):
                    if ci: d *= p
                z = (d, 0)
                if a: z = gm(z, (0, 1))
                out.append(gm(z, mult))
        return out
    odd = lambda N: [p for p in primes_of(N) if p != 2]
    P0 = odd(m * n); PL = odd(m * m - n * n)
    return [gen(P0, (1, 0)), gen(P0, (1, 0)), [(1, 0), (0, 1)], gen(PL, (1, 1)), gen(PL, (1, 1))]

def patterns(m, n, p, kmax):
    """W_p as a set of 5-tuples of labels (None = wildcard)."""
    lam = [1, 5] if p == 2 else ([1, next(x for x in range(2, p) if leg(x, p) == -1)] if p % 4 == 1 else [1])
    W = set(); k0 = 3 if p == 2 else 1
    stack = [('x', x, k0) for x in range(p ** k0)] + [('y', y, k0) for y in range(p ** (k0 - 1))]
    while stack:
        kind, c, k = stack.pop()
        u, v = (c, 1) if kind == 'x' else (1, p * c)
        vals = forms(m, n, u, v); labs = [label(z, p, k) for z in vals]
        if any(undecided(l, p) for l in labs) and k < kmax:
            step = p ** k if kind == 'x' else p ** (k - 1)
            stack += [(kind, c + t * step, k + 1) for t in range(p)]
            continue
        for l in lam:
            W.add(tuple(label((z[0] * l, z[1] * l), p, k) for z in vals) if l != 1 else tuple(labs))
    return W

def control_pairs(m, n, p, k, W):
    """Every primitive pair modulo p^k with all labels decided must match a pattern of W."""
    bad = 0; tested = 0; Wl = list(W)
    seen = set()
    for u in range(p ** k):
        for v in range(p ** k):
            if u % p == 0 and v % p == 0: continue
            labs = tuple(label(z, p, k) for z in forms(m, n, u, v))
            if any(undecided(l, p) for l in labs) or labs in seen: continue
            seen.add(labs); tested += 1
            if not any(all(matches(pt[j], labs[j], p) for j in range(5)) for pt in Wl): bad += 1
    return tested, bad

def gstr(z):
    a, b = z
    if b == 0: return str(a)
    if a == 0: return '%di' % b
    return '%d%+di' % (a, b)

def own_step3(m, n, pmax=61, badmax=1000, stop_at=0):
    """stop_at = 2: stop at the first prime after which 2 tuples are left (the two true tuples can never be
    removed, so later primes change nothing)."""
    D = class_sets(m, n); S = m * m + n * n
    bad = [p for p in primes_of(m * n * (m * m - n * n) * S) if p < badmax]
    small = [p for p in range(3, pmax + 1) if all(p % q for q in range(2, isqrt(p) + 1))]
    plist = [2] + sorted(set(small) | set(q for q in bad if q != 2))
    alive = np.ones([len(d) for d in D], dtype=bool); hist = []; ctrl = []
    for p in plist:
        kmax = 9 if p == 2 else (4 if p <= 7 else (3 if p <= 61 else 2))          # depth of the Hensel-lifted search
        W = patterns(m, n, p, kmax)
        if p in (2, 3, 5, 7):
            t, b = control_pairs(m, n, p, {2: 5, 3: 3, 5: 2, 7: 2}[p], W); ctrl.append((p, t, b))
        dl = [[label(z, p, KBIG) for z in Dj] for Dj in D]
        ok_p = np.zeros_like(alive)
        for pt in W:
            vecs = [np.array([matches(pt[j], l, p) for l in dl[j]], dtype=bool) for j in range(5)]
            ok_p |= vecs[0][:, None, None, None, None] & vecs[1][None, :, None, None, None] & vecs[2][None, None, :, None, None] & vecs[3][None, None, None, :, None] & vecs[4][None, None, None, None, :]
        alive &= ok_p; hist.append((p, int(alive.sum())))
        if stop_at and hist[-1][1] <= stop_at: break
    left = [tuple(D[j][ix[j]] for j in range(5)) for ix in np.argwhere(alive)]
    deg = []
    for (u, v) in ((0, 1), (1, 0)):
        vals = forms(m, n, u, v); tup = []
        for j in range(5):
            c = [d for d in D[j] if is_gsquare(gm(vals[j], d))]
            assert len(c) == 1, 'degenerate class not unique'
            tup.append(c[0])
        deg.append(tuple(tup))
    return D, plist, hist, left, deg, ctrl

def run_repo(rel, script, args):
    r = subprocess.run([sys.executable, '-I', script] + args, cwd=str(ROOT / rel), capture_output=True, text=True)
    return r.stdout

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; own_only = '--own' in sys.argv
    ratios = [tuple(int(x) for x in a.split(',')) for a in args] or [(719, 161), (809, 409), (991, 263), (223, 167)]
    ok = True
    for (m, n) in ratios:
        S = m * m + n * n; assert S % 2 == 0 and isqrt(S // 2) ** 2 == S // 2 and gcd(m, n) == 1
        D, plist, hist, left, deg, ctrl = own_step3(m, n)
        print('ratio (%d,%d): |D_j| = %s, %d tuples' % (m, n, [len(d) for d in D], int(np.prod([len(d) for d in D]))))
        print('  own test, primes %s' % plist)
        print('  tuples left after each prime: ' + ' '.join('%d:%d' % h for h in hist))
        last = max([p for (p, c), (q, c2) in zip(hist[1:], hist[:-1]) if c != c2] + [hist[0][0]])
        print('  last prime that removes a tuple: %d' % last)
        print('  control (all primitive pairs modulo p^k, no scaling rule): ' + ', '.join('p = %d: %d decided patterns, %d not matched' % c for c in ctrl))
        print('  tuples left: %d' % len(left))
        for t in sorted(left): print('    (' + ', '.join(gstr(z) for z in t) + ')')
        print('  tau_0 (u, v) = (0, 1): (' + ', '.join(gstr(z) for z in deg[0]) + ');  tau_infinity (1, 0): (' + ', '.join(gstr(z) for z in deg[1]) + ')')
        exact = sorted(left) == sorted(deg) and deg[0] != deg[1]
        d4 = deg[0][2] == (0, 1) and deg[1][2] == (1, 0)
        print('  left == {tau_0, tau_infinity}, distinct: %s;  delta_4 = i at tau_0 and 1 at tau_infinity (as NR-1 uses): %s' % (exact, d4))
        ok &= exact and d4 and all(c[2] == 0 for c in ctrl)
        if not own_only:
            o1 = run_repo('scripts/census/second_descent', 'indep_class.py', ['%d,%d' % (m, n)])
            m1 = re.search(r'tuples left: (\d+)', o1); t1 = re.findall(r'^    \((.*?)\)\s+quartic classes', o1, re.M)
            e1 = 'left == the degenerate tuples (and these are distinct): True' in o1
            print('  repository, indep_class.py: tuples left %s; equal to the degenerate tuples: %s; tuples: %s' % (m1.group(1) if m1 else '?', e1, ' | '.join(t1)))
            o2 = run_repo('scripts/census/gauss_descent', 'gauss_descent.py', ['%d,%d' % (m, n)])
            m2 = re.search(r'tuples left (\d+) after primes up to (\d+) \(last change at p = (\d+)\); degenerate solutions present: (\w+)', o2)
            print('  repository, gauss_descent.py: ' + ('tuples left %s after primes up to %s (last change at p = %s); degenerate solutions present: %s' % m2.groups() if m2 else 'output not parsed'))
            # the same classes as the own test: each entry of a tuple of indep_class.py times the entry here is a square
            def parse(tok):
                tok = tok.strip()
                if not tok.endswith('i'): return (int(tok), 0)
                mm = re.fullmatch(r'(?:(-?\d+)(?=[+-]))?([+-]?\d+)i', tok)
                return (int(mm.group(1) or 0), int(mm.group(2)))
            theirs = [tuple(parse(tok) for tok in s.split(',')) for s in t1]
            same = len(theirs) == len(left) and all(any(all(is_gsquare(gm(x, y)) for x, y in zip(t, t2)) for t2 in left) for t in theirs)
            print('  the two tuples of the own test and of indep_class.py are the same classes (products of entries are squares in Z[i]): %s' % same)
            ok &= bool(m1) and m1.group(1) == '2' and e1 and bool(m2) and m2.group(1) == '2' and m2.group(4) == 'kept' and same
    print('# matches' if ok else '# DIFFERS')

if __name__ == '__main__':
    print("Written by an AI model, not read by a person.")
    main()
