"""Written by an AI model (g2), not read by a person.
d = 8, K0 without the centre, containing (at least) two antipodal pairs; the other cells of K0 ('extra') arbitrary.
As in starJ.py: F := 2 E o f = s_c^2 + s_{-c}^2 for every pair, P_k = s_{c-} + i s_{c+} = lam_k D(S_k),
P_k' = lam_k^{-1} D(S_k^c), F = D(all roots) (scale of f), and for a genus-2 curve |u_00| in {2, 4}, i.e. F has exactly
2 or 4 roots of odd multiplicity (checked for the configurations served, see G2.md).  Two pairs (c+ = (i1, j1),
(i2, j2)) determine f: E = F/2 and s_{c+}^2 - s_{c-}^2 = -(P^2 + P'^2)/2 = 2 (i alpha + j beta).  Every extra cell
c = (i, j): l_c o f = E + i alpha + j beta must be a square g_c^2 (constants absorbed); the square root is solved
triangularly after a case split on its order k at (1:0) (k = 0..4, leading coefficient of g_c / s^k invertible) --
much faster than a generic quartic g_c (kept as build(m, tr) without ks, the cross-check).
A third pair would add its relation (starJ.py).  Root-set pairs up to complements and permutations of equal-
multiplicity roots; an odd root of F is placed at (1:0).  Lemma (genus-2 data of the four two-pair classes
without the centre: the two extra cells are the antipodes of the two odd non-centre cells): every odd root p of F
has v_p = {00, c'} (c' odd, not in K0; a grid triple would make -c' in K0 odd), so f(p) is the triple point of the
line {c', 00, -c'} and the extra cell -c' vanishes at p: every odd root of F is a zero of an extra square root.
More precisely: ord_p(l_00) = ord_p(l_c') =: e is odd (else l_{-c'} = 2 l_00 - l_c' would have odd order), so the
square root of l_{-c'} vanishes to order >= (e+1)/2 at p, and the other extra cell does not vanish at p (its line
does not pass through the triple point of {c', 00, -c'}).
S_1 = S_2 (or complement): the four pair cells span the linear forms and lie in
span(D^2, D D', D'^2) -> Gamma a conic; S = S^c -> Gamma in a line; both skipped.
usage: starP.py 'K0 as i,j;i,j;...' [p] [seconds per system]   (p = 0: over Q)"""
import sys, itertools, time
from sage.all__sagemath_singular import QQ, GF, PolynomialRing, matrix, CyclotomicField, Partitions
import multiprocessing as mp
TLIM = int(sys.argv[3]) if len(sys.argv) > 3 else 120
K0 = [tuple(int(x) for x in c.split(',')) for c in sys.argv[1].split(';')]
P0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
BASE = QQ if P0 == 0 else GF(P0)
assert (0, 0) not in K0 and len(K0) == 6
pairs = []
for c in K0:
    mc = (-c[0], -c[1])
    if mc in K0 and c < mc: pairs.append((c, mc))
pairs = [(a, b) if (a[0], a[1]) < (b[0], b[1]) else (b, a) for a, b in pairs]
assert len(pairs) == 2, pairs
extra = [c for c in K0 if not any(c in pr for pr in pairs)]
print('K0', K0, 'pairs (c-, c+):', pairs, 'extra:', extra)
def patterns():
    out = []
    for lam in Partitions(8):
        lam = list(lam)
        if sum(1 for x in lam if x % 2) in (2, 4):
            lam = sorted(lam, reverse=True); o = next(x for x in lam if x % 2); lam.remove(o)
            out.append(tuple([o] + lam))
    return out
def submultisets(m): return [a for a in itertools.product(*[range(x + 1) for x in m]) if sum(a) == 4]
def canon(a, m): return min(a, tuple(x - y for x, y in zip(m, a)))
def rootpairs(m):
    subs = sorted(set(canon(a, m) for a in submultisets(m)))
    subs = [a for a in subs if a != tuple(x - y for x, y in zip(m, a))]
    groups = {}
    for i, x in enumerate(m): groups.setdefault(x, []).append(i)
    perms = []
    for combo in itertools.product(*[itertools.permutations(g) for g in groups.values()]):
        sig = list(range(len(m)))
        for g, pg in zip(groups.values(), combo):
            for a_, b_ in zip(g, pg): sig[a_] = b_
        perms.append(sig)
    seen = set(); out = []
    for tr in itertools.product(subs, repeat=2):
        if tr[0] == tr[1]: continue
        key = min(tuple(canon(tuple(a[sig[i]] for i in range(len(m))), m) for a in tr) for sig in perms)
        if key in seen: continue
        seen.add(key); out.append(tr)
    return out
(cm1, cp1), (cm2, cp2) = pairs
DET = cp1[0] * cp2[1] - cp1[1] * cp2[0]
assert DET != 0
SPLIT = None
def build(m, tr, ks=None):
    """ks[e] = k: the square root g_e of the extra cell e has a zero of order exactly k at (1:0) (k = 0..4);
    then G_e = l_e o f (times 4 DET) has G_0 = .. = G_{2k-1} = 0, g_e = s^k g~, g~ of degree 4-k with leading
    coefficient h_e != 0 (h_e^2 = G_{2k}, 2 h_e w_e = 1), the other coefficients of g~ solved triangularly, and the
    remaining coefficients of G_e - s^{2k} g~^2 set to zero.  Without ks: the generic formulation (g_e unknown)."""
    k = len(m); nx = max(0, k - 3)
    if ks is None: gn = ['g%d_%d' % (e, j) for e in range(len(extra)) for j in range(5)]
    else: gn = ['h%d' % e for e in range(len(extra))] + ['w%d' % e for e in range(len(extra))]
    ny = 0 if SPLIT is None else len(SPLIT)
    names = ['x%d' % i for i in range(nx)] + ['mu1', 'mu2', 'nu1', 'nu2'] + gn + ['y%d' % i for i in range(ny)] + ['zz', 't', 's']
    R = PolynomialRing(BASE, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
    roots = [s, t, t - s] + [t - G['x%d' % i] * s for i in range(nx)] if k >= 3 else [s, t]
    def D(a):
        out = R(1)
        for r_, e in zip(roots, a): out *= r_ ** e
        return out
    F = D(m)
    Q = [G['mu%d' % (kk + 1)] * D(a) ** 2 + G['nu%d' % (kk + 1)] * D(tuple(x - y for x, y in zip(m, a))) ** 2 for kk, a in enumerate(tr)]
    A4 = -Q[0] * cp2[1] + Q[1] * cp1[1]; B4 = -Q[1] * cp1[0] + Q[0] * cp2[0]      # = 4 DET alpha, 4 DET beta
    eqs = []
    for e, c in enumerate(extra):
        form = 2 * DET * F + c[0] * A4 + c[1] * B4                              # = 4 DET l_c o f
        Gc = [form.coefficient({t: 8 - j, s: j}) for j in range(9)]
        if ks is None:
            g = sum(G['g%d_%d' % (e, j)] * t ** (4 - j) * s ** j for j in range(5))
            eqs += [(form - g ** 2).coefficient({t: 8 - j, s: j}) for j in range(9)]
            continue
        kk_ = ks[e]; n = 4 - kk_; h, w = G['h%d' % e], G['w%d' % e]
        eqs += Gc[:2 * kk_] + [h ** 2 - Gc[2 * kk_], 2 * h * w - 1]
        gt = [h]
        for j in range(1, n + 1):
            gt.append((Gc[2 * kk_ + j] - sum(gt[a] * gt[j - a] for a in range(1, j))) * w)
        for j in range(n + 1, 2 * n + 1):
            eqs.append(Gc[2 * kk_ + j] - sum(gt[a] * gt[j - a] for a in range(j - n, n + 1)))
    if ks is not None:
        # Lemma (odd roots of F): every odd root of F is a zero of the square root of one of the two extra cells.
        # The root (1:0) (label 0, odd) is handled by the case split (not both k = 0, see KS); the others here.
        oddl = [lbl for lbl in range(1, len(m)) if m[lbl] % 2]
        for io, lbl in enumerate(oddl):
            pt = {1: (0, 1), 2: (1, 1)}.get(lbl, ('x', lbl - 3))
            Gforms = [2 * DET * F + c[0] * A4 + c[1] * B4 for c in extra]
            def at(Gf, j):     # j-th t-derivative of Gf at the point, s = 1
                d_ = Gf
                for _ in range(j): d_ = d_.derivative(t)
                return d_.subs({t: G['x%d' % pt[1]], s: 1}) if pt[0] == 'x' else d_.subs({t: pt[0], s: pt[1]})
            if SPLIT is None: eqs.append(at(Gforms[0], 0) * at(Gforms[1], 0))
            else:
                # refined: SPLIT[io] = which extra vanishes at this odd root, to order >= e + 1; the other does not
                ch = SPLIT[io]; eqs += [at(Gforms[ch], j) for j in range(m[lbl] + 1)]
                eqs.append(G['y%d' % io] * at(Gforms[1 - ch], 0) - 1)
    eqs += [G['mu1'] * G['nu1'] - 1, G['mu2'] * G['nu2'] - 1]
    xs = [G['x%d' % i] for i in range(nx)]; nd = R(1)
    for i in range(nx):
        nd *= xs[i] * (xs[i] - 1)
        for j in range(i + 1, nx): nd *= xs[i] - xs[j]
    eqs.append(G['zz'] * nd - 1)
    if k == 2:
        wt = [2 * a[1] - m[1] for a in tr]
        i0 = next((i for i in range(2) if wt[i] != 0), None)
        if i0 is not None: eqs.append(G['mu%d' % (i0 + 1)] - 1)
    return R, R.ideal(eqs)
def KSm(m):
    # label 0 is an odd root of F of multiplicity e0; by the lemma exactly one extra square root vanishes there,
    # to order >= (e0 + 1)/2 (orders of l_00, l_c' at p are equal and odd, l_{-c'} = 2 l_00 - l_c' has even order)
    e0 = m[0]; lo = (e0 + 1) // 2
    return [(k, 0) for k in range(lo, 5)] + [(0, k) for k in range(lo, 5)]
def work(m, tr, ks, q):
    R, I = build(m, tr, ks)
    if I.is_one(): q.put(('unit', '')); return
    line = 'case k = %s: NON-UNIT, dim %d' % (ks, I.dimension() - 2)
    try:
        pr = I.minimal_associated_primes()
        line += '; primes (dim, #gens): ' + str(sorted((P.dimension() - 2, len(P.gens())) for P in pr))
    except Exception as ex: line += '; decomposition failed: %s' % ex
    q.put(('nonunit', line))
def work_generic(m, tr, q):
    R, I = build(m, tr)
    if I.is_one(): q.put(('unit', '')); return
    line = 'NON-UNIT, dim %d' % (I.dimension() - 2)
    try:
        pr = I.minimal_associated_primes()
        line += '; primes (dim, #gens): ' + str(sorted((P.dimension() - 2, len(P.gens())) for P in pr))
    except Exception as ex: line += '; decomposition failed: %s' % ex
    q.put(('nonunit', line))
def run_one(m, tr, tlim, ks):
    ctx = mp.get_context('fork'); q = ctx.Queue(); p = ctx.Process(target=work, args=(m, tr, ks, q)); p.start()
    p.join(tlim)
    if p.is_alive():
        p.kill(); p.join(); return ('timeout', '')
    try: return q.get(timeout=5)
    except Exception: return ('error', 'exit code %s' % p.exitcode)
if __name__ == '__main__':
    import hashlib
    cachef = 'starP_cache_%s.txt' % hashlib.md5((str(K0) + str(P0)).encode()).hexdigest()[:10]
    DONE = {}
    try:
        for ln in open(cachef):
            k_, st_, li_ = ln.rstrip('\n').split('\t'); DONE[k_] = (st_, li_)
    except FileNotFoundError: pass
    CF = open(cachef, 'a')
    t0 = time.time(); tot = 0; nonunit = []; timeouts = []
    for m in patterns():
        trs = rootpairs(m); cnt = {}
        for tr in trs:
            tot += 1; res = []
            for ks in KSm(m):
                key = '%s|%s|%s' % (m, tr, ks)
                if key in DONE: st, line = DONE[key]
                else:
                    st, line = run_one(m, tr, TLIM, ks)
                    if st in ('unit', 'nonunit'): CF.write('%s\t%s\t%s\n' % (key, st, line)); CF.flush()
                if st == 'unit': continue
                if st == 'timeout': timeouts.append((m, tr, ks)); line = 'case k = %s: TIMEOUT (%d s)' % (ks, TLIM)
                elif st == 'nonunit': nonunit.append((m, tr, ks))
                res.append((st, line))
            st = 'unit' if not res else ('timeout' if any(r[0] == 'timeout' for r in res) else 'nonunit')
            cnt[st] = cnt.get(st, 0) + 1
            for r in res: print('   pattern %s pair %s: %s' % (m, tr, r[1])); sys.stdout.flush()
        print('pattern %s: %d systems, %s (%.0f s)' % (m, len(trs), cnt, time.time() - t0)); sys.stdout.flush()
    print('RESULT: K0 %s, %d systems, %d non-unit cases: %s; %d TIMEOUT cases: %s' % (K0, tot, len(nonunit), nonunit, len(timeouts), timeouts))
