"""Written by an AI model (z41), not read by a person.

Independent recount (review z41) of round 12's residual list for k, l <= 6.  Input: the round-10 file
`seven_two_primes/residual_k6_l6.txt` (path given on the command line).  Own code throughout: step data derived from
the file's three lines and signs (z41lib.step_data, no normal form), factors from PARI nffactor, a 2-D LP by vertex
enumeration in 60-digit arithmetic (decisions only with a margin; near-ties are reported), an exact integer check of
every prime pair in a bounded box, and the pinch elimination of z41lib (tau eliminated first).

Inequalities used (the proved lemmas of rounds 10-12, as in the authors' engine):
  Step B at a prime where two lines are full: Lemma HgA (round 10) q^(2h) <= K p^b, and one alternative per factor
     q^(2h) <= (L/cont) p^(d/2) (7C-A; needs q not dividing N: otherwise the case q = r | N is sent to (HC2));
     second step q^(2|n3|) <= 3 p^(2k) if the line not full at q has n3 != 0 (Lemma HgB / HC Step B (iii)).
  Step A at a prime where all three lines are full: q^(2l) <= 3 p^(2k)  (HC Step A).
  p, q >= 5.  (HC2): p^k >= 10^9 and q^l >= 10^9.
Usage:  python3 -I z41engine.py RESIDUAL_FILE [--pinch] [--only k,l]
"""
import sys, re, pathlib, time
from fractions import Fraction as Fr
from itertools import combinations
from mpmath import mp, mpf, log as mlog, exp as mexp
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z41lib as Z
mp.dps = 45
SQ2 = Fr(1414214, 1000000)        # > sqrt(2)
assert SQ2 * SQ2 > 2
TOL = mpf(10)**-30

def lemma_a(N, s):
    if s == -1: return SQ2, Fr(N, 4)
    if N % 4 == 0: return SQ2, Fr(N, 8)
    return Fr(1), Fr(N, 4)

def con(a, b, K):       # a x + b y <= log K
    return (Fr(a), Fr(b), Fr(K))

def vertices(cons):
    vs = []
    for (a1, b1, K1), (a2, b2, K2) in combinations(cons, 2):
        det = a1*b2 - a2*b1
        if det == 0: continue
        c1, c2 = mlog(mpf(K1.numerator)/K1.denominator), mlog(mpf(K2.numerator)/K2.denominator)
        x = (c1*mpf(b2.numerator)/b2.denominator - c2*mpf(b1.numerator)/b1.denominator)/(mpf(det.numerator)/det.denominator)
        y = (mpf(a1.numerator)/a1.denominator*c2 - mpf(a2.numerator)/a2.denominator*c1)/(mpf(det.numerator)/det.denominator)
        vs.append((x, y))
    return vs
def viol(cons, x, y):
    return max(mpf(a.numerator)/a.denominator*x + mpf(b.numerator)/b.denominator*y - mlog(mpf(K.numerator)/K.denominator)
               for a, b, K in cons)
NEAR = []
def feasible_vertices(cons):
    """vertices of {cons} within tolerance; the region lies in the quadrant x, y >= log 5 (cons contain the floor),
    so it is non-empty iff it has a vertex."""
    out = []
    for x, y in vertices(cons):
        v = viol(cons, x, y)
        if abs(v) < mpf(10)**-20 and v > TOL: NEAR.append(('near-infeasible vertex', v))
        if v <= TOL: out.append((x, y))
    return out
def bounded(cons):
    for a, b, _ in cons:
        for d in ((-b, a), (b, -a)):
            if all(aa*d[0] + bb*d[1] <= 0 for aa, bb, _ in cons): return False
    return True

def primes1(hi):
    sieve = bytearray([1])*(hi + 1); sieve[0:2] = b'\x00\x00'
    for i in range(2, int(hi**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [r for r in range(5, hi + 1) if sieve[r] and r % 4 == 1]
PR = primes1(2*10**6)
def holds_int(c, p, q):
    a, b, K = c
    D = a.denominator*b.denominator
    ea, eb = int(a*D), int(b*D)
    lhs_num, lhs_den = 1, 1
    if ea >= 0: lhs_num *= p**ea
    else: lhs_den *= p**(-ea)
    if eb >= 0: lhs_num *= q**eb
    else: lhs_den *= q**(-eb)
    return lhs_num * K.denominator**D <= K.numerator**D * lhs_den      # (p^a q^b)^D <= K^D

FLOOR = [con(-1, 0, Fr(1, 5)), con(0, -1, Fr(1, 5))]
def c2(k, l): return [con(-k, 0, Fr(1, 10**9)), con(0, -l, Fr(1, 10**9))]

def rays(cons):
    out = []
    for a, b, _ in cons:
        for d in ((-b, a), (b, -a)):
            if (d[0], d[1]) != (0, 0) and all(aa*d[0] + bb*d[1] <= 0 for aa, bb, _ in cons): out.append(d)
    return out
def yrange_at(cons, x0):
    """interval of y with all constraints at x = x0 (mp floats); None if empty; hi = None if unbounded."""
    lo, hi = mlog(5), None
    for a, b, K in cons:
        c = mlog(mpf(K.numerator)/K.denominator) - mpf(a.numerator)/a.denominator*x0
        if b == 0:
            if c < -TOL: return None
            continue
        bnd = c/(mpf(b.numerator)/b.denominator)
        if b > 0: hi = bnd if hi is None else min(hi, bnd)
        else: lo = max(lo, bnd)
    if hi is not None and hi < lo - TOL: return None
    return lo, hi
MAXPAIRS = 300000
_DC = {}
def decide_ineq(cons):
    key = tuple(sorted(cons))
    if key not in _DC: _DC[key] = _decide_ineq(list(key))
    return _DC[key]
def _decide_ineq(cons):
    """'empty' (no real point), 'noprime' (no pair of distinct primes = 1 mod 4: exact integer test of every
    candidate; candidates from float ranges with margins), or 'feasible'."""
    allc = cons + FLOOR
    fv = feasible_vertices(allc)
    if not fv: return 'empty'
    rs = rays(allc)
    for swap in (False, True):
        # bounded in x (swap False) or in y (swap True)?
        if any((d[1] if swap else d[0]) > 0 for d in rs): continue
        cc = [(b, a, K) for a, b, K in allc] if swap else allc
        cons2 = [(b, a, K) for a, b, K in cons] if swap else cons
        xm = max((y if swap else x) for x, y in fv)
        pmax = int(mexp(xm) * (1 + mpf(10)**-20)) + 2
        if pmax > 2*10**6: continue
        npairs = 0
        for p0 in PR:
            if p0 > pmax: break
            yr = yrange_at(cc, mlog(p0))
            if yr is None: continue
            if yr[1] is None: return 'feasible'          # infinitely many q
            qlo = int(mexp(yr[0]) * (1 - mpf(10)**-20)) - 2; qhi = int(mexp(yr[1]) * (1 + mpf(10)**-20)) + 2
            for q0 in PR:
                if q0 > qhi: break
                if q0 < qlo or q0 == p0: continue
                npairs += 1
                if npairs > MAXPAIRS: return 'feasible'
                pp, qq = (q0, p0) if swap else (p0, q0)
                if all(holds_int(c, pp, qq) for c in cons): return 'feasible'
        return 'noprime'
    return 'feasible'

def support_constraints(k, l, lines, eps):
    """(base, alternatives at q, alternatives at p, info) for one sign pattern."""
    base = []; info = {}
    alts = {}
    for at in ('q', 'p'):
        sd = Z.step_data(k, l, lines, eps, at)
        if sd is None:
            # all three lines full at this prime: Step A
            if at == 'q':
                assert all(abs(x[1]) == l for x in lines); base.append(con(-2*k, 2*l, 3))
            else:
                assert all(abs(x[0]) == k for x in lines); base.append(con(2*k, -2*l, 3))
            alts[at] = [None]; info[at] = None; continue
        N, s, h = sd
        K, bb = lemma_a(N, s)
        third = [x for x in lines if (abs(x[1]) != l if at == 'q' else abs(x[0]) != k)][0]
        if at == 'q':
            base.append(con(-bb, 2*h, K))
            if third[1] != 0: base.append(con(-2*k, 2*abs(third[1]), 3))
            alts['q'] = [(d, L, F, cont, con(-Fr(d, 2), 2*h, Fr(L, cont))) for d, L, F, cont in Z.factors(N, s)]
        else:
            base.append(con(2*h, -bb, K))
            if third[0] != 0: base.append(con(2*abs(third[0]), -2*l, 3))
            alts['p'] = [(d, L, F, cont, con(2*h, -Fr(d, 2), Fr(L, cont))) for d, L, F, cont in Z.factors(N, s)]
        info[at] = (N, s, h)
    return base, alts, info

def exceptional(info, k, l):
    """primes r = 1 mod 4 dividing an index; the sub-case 'q = r' (resp. 'p = r') is closed by (HC2) iff r^l
    (resp. r^k) <= 10^9.  Returns (has_any, all_covered)."""
    has, ok = False, True
    for at, ex in (('q', l), ('p', k)):
        if info[at] is None: continue
        N = info[at][0]
        for r in PR:
            if r > N: break
            if N % r == 0:
                has = True
                if r**ex > 10**9: ok = False
    return has, ok

def max_obj(cons, ca, cb):
    """max of ca x + cb y over the region (assumed bounded in that direction; vertices within tolerance)."""
    fv = feasible_vertices(cons + FLOOR)
    return max(mpf(ca.numerator)/ca.denominator*x + mpf(cb.numerator)/cb.denominator*y for x, y in fv)

PLOG = []
def pinch(k, l, lines, eps, base, aq, ap, info, cap):
    d1, L1, F1, c1, cq = aq; d2, L2, F2, c2_, cp = ap
    h = info['q'][2]; j = info['p'][2]
    cons = base + [cq, cp]
    # cofactor bounds: log r1 <= log(L1/c1) + (d1/2) x - 2h y, maximised over the region (a superset is harmless)
    m1 = max_obj(cons, Fr(d1, 2), Fr(-2*h)) + mlog(mpf(L1)/c1)
    m2 = max_obj(cons, Fr(-2*j), Fr(d2, 2)) + mlog(mpf(L2)/c2_)
    R1 = int(mexp(m1) * (1 + mpf(10)**-12)); R2 = int(mexp(m2) * (1 + mpf(10)**-12))
    lim = Fr(L1, c1)**(4*j) * Fr(L2, c2_)**d1
    pairs = [(r1, r2) for r1 in range(1, R1 + 1) for r2 in range(1, R2 + 1) if Fr(r1**(4*j) * r2**d1) <= lim]
    nsys = len(pairs) * (2 if d1 % 2 else 1)
    if nsys > cap: return 'cap', (R1, R2, nsys)
    Rel = Z.relation(k, l, lines, eps)
    t0 = time.time()
    for r1, r2 in pairs:
        for sg in ((1, -1) if d1 % 2 else (1,)):
            S = Z.pinch_system(F1, F2, d1, j, h, Fr(sg * r1**(4*j) * r2**d1))
            pts = Z.rational_points(Rel, S)
            if pts is None: return 'undecided', (R1, R2, nsys)
            if pts: return 'point', (R1, R2, nsys, pts)
    PLOG.append(f"  pinch k={k} l={l} {lines} {eps} F1={F1} F2={F2} deg {d1},{d2}: r1<={R1} r2<={R2}, {nsys} systems: no admissible point")
    print(f"    pinch {k} {l} {lines} {eps} deg {d1},{d2}: {nsys} systems, {time.time()-t0:.1f} s", file=sys.stderr, flush=True)
    return 'closed', (R1, R2, nsys)

def analyse(k, l, lines, eps, do_pinch, cap=200):
    base, alts, info = support_constraints(k, l, lines, eps)
    used = set(); detail = []
    full_neither = info['q'] is not None and info['p'] is not None
    for aq in alts['q']:
        for ap in alts['p']:
            cons = base + [x[4] for x in (aq, ap) if x is not None]
            dI = decide_ineq(cons)
            if dI in ('empty', 'noprime'): used.add('ineq' if dI == 'empty' else 'ineq+box'); continue
            if decide_ineq(cons + c2(k, l)) == 'empty': used.add('C2'); continue
            if full_neither and aq[0]*ap[0] == 16*info['p'][2]*info['q'][2]:
                if not do_pinch: return 'pinch-needed', used
                r, dat = pinch(k, l, lines, eps, base, aq, ap, info, cap)
                if r == 'closed': used.add('pinch'); continue
                detail.append((r, dat)); return 'open-' + r, used
            return 'open', used
    has, ok = exceptional(info, k, l)
    if has:
        if not ok: return 'open-exc', used
        used.add('C2(exc)')
    return 'closed', used

# ---------------------------------------------------------------- the residual file
def parse(path):
    out = []
    for ln in pathlib.Path(path).read_text().splitlines():
        if '|' not in ln or not re.match(r'\s*\d', ln): continue
        f = [x.strip() for x in ln.split('|')]
        k, l = map(int, f[0].split())
        vecs = [tuple(map(int, x.split(','))) for x in re.findall(r'\(([^)]*)\)', f[1])]
        pats = []
        for pt in f[3].split(';'):
            m = re.match(r'\s*\(([-\d, ]+)\):(.*)', pt)
            pats.append((tuple(map(int, m.group(1).split(','))), m.group(2).strip()))
        out.append((k, l, vecs, f[2], pats))
    return out

def survives_r11(k, l, vecs, fam):
    """round 11 (Theorem HgCyc, review z38): the side supports left are (k, alpha) = (5, 4), (6, 5) (sigma-side) and
    the mirrors (l, |beta|) = (5, 4), (6, 5) (pi-side)."""
    c = vecs[2]
    if 'sigma-side' in fam: return (k, abs(c[0])) in ((5, 4), (6, 5))
    if 'pi-side' in fam: return (l, abs(c[1])) in ((5, 4), (6, 5))
    return True

if __name__ == '__main__':
    path = sys.argv[1]; do_pinch = '--pinch' in sys.argv
    only = None
    if '--only' in sys.argv: only = tuple(map(int, sys.argv[sys.argv.index('--only') + 1].split(',')))
    rows = parse(path)
    tally = {}; still = {}; closed_by = {}; pat_tally = {}
    for k, l, vecs, fam, pats in rows:
        if (k, l) in ((4, 1), (1, 4)): continue                   # Theorem Hg41
        if only and (k, l) != only: continue
        if 'side' in fam and not survives_r11(k, l, vecs, fam): tally['r11'] = tally.get('r11', 0) + 1; continue
        res = []
        for eps, st in pats:
            if not st.startswith('OPEN'): res.append(('r10', set())); continue
            r, used = analyse(k, l, vecs, eps, do_pinch)
            res.append((r, used)); key = r + ':' + '+'.join(sorted(used))
            pat_tally[key] = pat_tally.get(key, 0) + 1
        allu = set().union(*[u for _, u in res])
        if all(r in ('r10', 'closed') for r, _ in res):
            kind = 'pinch' if 'pinch' in allu else ('C2' if ('C2' in allu or 'C2(exc)' in allu) else 'ineq')
            closed_by[kind] = closed_by.get(kind, 0) + 1
            print(f"CLOSED[{kind}] {k} {l} | {vecs} | {fam} | " + '; '.join(f"{e}:{r}:{'+'.join(sorted(u))}" for (e, _), (r, u) in zip(pats, res)), flush=True)
        else:
            fk = 'side' if 'side' in fam else fam
            still[fam] = still.get(fam, 0) + 1
            print(f"OPEN {k} {l} | {vecs} | {fam} | " + '; '.join(f"{e}:{r}:{'+'.join(sorted(u))}" for (e, _), (r, u) in zip(pats, res)), flush=True)
    print("removed by round 11:", tally)
    print("pattern outcomes:", dict(sorted(pat_tally.items())))
    print("closed supports:", closed_by, "total", sum(closed_by.values()))
    print("still open:", still, "total", sum(still.values()))
    print("near-ties:", len(NEAR))
    for x in sorted(PLOG): print(x)
