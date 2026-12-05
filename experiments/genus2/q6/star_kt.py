"""Written by an AI model (g2), not read by a person.
star_k.py with triangular square roots for the lone cells (d = 8, K0 containing the centre).
Centre star: s00 = R (four roots: patterns 1111, 211, 22, 31; normalised as in star_k.py), F = 2 R^2, every antipodal
pair (c, -c) in K0 gives P = lam D(S), P' = mu D(S^c), lam mu = 2 (S a 4-sub-multiset of the doubled roots of R, up
to complement; S = S^c dropped: Gamma in a line).  Two pairs with the same root set: composite (star8 lemma), dropped.
If the centre and the pair cells span the plane's linear forms, every lone cell's form G_c = l_c o f is a known
combination and must be a square: case split on the order k (0..4) of its square root at (1:0), then the square root
is solved triangularly (leading coefficient h invertible, 2 h w = 1).  If they do not span (one pair), the first lone
cell is a generic quartic g (residual torus of patterns 22, 31 normalised on it, as in star_k.py) and the others are
triangular.  Option lineodd (shape I with two antipodal pairs in K0, the fourth line {a, 00, -a} through the centre
outside K0): some odd point is odd exactly for a and -a (all three types occur in shape I), it lies over the triple
point of that line, so it is a root of R, and there l_a, l_{-a} have the same odd order e (their sum 2 R^2 has even
order 2 m > e).  WLOG that root is at (1:0) (pattern 1111, 22; in 211 and 31 also the multiple root at (0:1): the
simple roots are exchanged by a Moebius map fixing the multiple one); case split on e.
Option abpoint (seven-cell K0 with the centre: the two cells a, b outside K0 are odd; in shape II the type {a, b}
occurs, in the (0,1)-pair shape every odd point has this type): Gamma passes through L_a cap L_b at some parameter
y, i.e. l_a o f and l_b o f have a common zero (y affine, or (1:0)).
usage: star_kt.py "K0" [p] [seconds per case] [lineodd] [abpoint]   (p = 0: over Q)"""
import sys, itertools, time, hashlib
import multiprocessing as mp
from sage.all__sagemath_singular import PolynomialRing, QQ, GF, matrix, vector
K0 = [tuple(int(v) for v in x.split(',')) for x in sys.argv[1].split(';')]
assert (0, 0) in K0
P0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
TLIM = int(sys.argv[3]) if len(sys.argv) > 3 else 120
LINEODD = 'lineodd' in sys.argv
ABPOINT = 'abpoint' in sys.argv
F0 = GF(P0) if P0 else QQ
DD, EE = 8, 4
pairs = []
for c in K0:
    cc = (-c[0], -c[1])
    if c < cc and cc in K0 and c != (0, 0): pairs.append((c, cc))
lones = [c for c in K0 if c != (0, 0) and not any(c in p for p in pairs)]
known = [(0, 0)] + [c for p in pairs for c in p]
def rank(cells): return matrix(QQ, [[1, c[0], c[1]] for c in cells]).rank() if cells else 0
GEN = None
if rank(known) < 3:
    GEN = lones[0]; known = known + [GEN]
assert rank(known) == 3
tri = [c for c in lones if c != GEN]
# shape-I line lemma: the line {a, 00, -a} through the centre with both outer cells outside K0
ALINE = next(((i, j) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0) and (i, j) not in K0 and (-i, -j) not in K0 and (i, j) < (-i, -j)), None)
ABC = [c for c in [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)] if c not in K0]
def specials(pat):
    # (location, multiplicity of R there): WLOG positions as explained in the module docstring
    return {'1111': [('inf', 1)], '211': [('inf', 1), ('zero', 2)], '22': [('inf', 2)], '31': [('inf', 1), ('zero', 3)]}[pat]
basis = next(b for b in itertools.combinations(known, 3) if rank(list(b)) == 3)
Mb = matrix(QQ, [[1, c[0], c[1]] for c in basis]).transpose()
coef = {c: Mb.solve_right(vector(QQ, [1, c[0], c[1]])) for c in [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]}
# consistency relations among the known cells beyond the antipodal ones (e.g. a third pair): imposed on the squares
extra_rel = [c for c in known if c not in basis]
patterns = {'1111': [0, 1, 2, 3], '211': [0, 0, 1, 2], '22': [0, 0, 1, 1], '31': [0, 0, 0, 1]}
def subsets(rootidx):
    mult = [k for k in rootidx for _ in range(2)]; subs = {}
    for S in itertools.combinations(range(DD), EE):
        k1 = tuple(sorted(mult[i] for i in S)); k2 = tuple(sorted(mult[i] for i in range(DD) if i not in S))
        kk = min(k1, k2)
        if kk not in subs and k1 != k2: subs[kk] = k1
    return list(subs.values()), mult
def build(pat, rcase, choice, ks, spec=None):
    names = ['I2', 'rho'] + ['l%d' % (k + 1) for k in range(len(pairs))] + ['m%d' % (k + 1) for k in range(len(pairs))]
    if GEN: names += ['g%d' % k for k in range(EE + 1)]
    names += ['h%d' % e for e in range(len(tri))] + ['w%d' % e for e in range(len(tri))] + ['yl', 'yab', 'z', 't', 's']
    R = PolynomialRing(F0, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
    lin = [t, s, t - s, t - G['rho'] * s]
    rootidx = patterns[pat]; subs, mult = subsets(rootidx)
    Rf = R(1)
    for k in rootidx: Rf *= lin[k]
    def D(lbls):
        r = R(1)
        for k in lbls: r *= lin[k]
        return r
    def comp(lbls):
        rest = list(mult)
        for k in lbls: rest.remove(k)
        return rest
    eqs = [G['I2'] ** 2 + 1]
    if pat == '1111': eqs.append(G['z'] * G['rho'] * (G['rho'] - 1) - 1)
    else: eqs += [G['rho'], G['z']]
    sq = {(0, 0): Rf ** 2}
    lam = [G['l%d' % (k + 1)] for k in range(len(pairs))]; mu = [G['m%d' % (k + 1)] for k in range(len(pairs))]
    for k, ((c, cc), S) in enumerate(zip(pairs, choice)):
        P = lam[k] * D(S); Pp = mu[k] * D(comp(S))
        eqs.append(lam[k] * mu[k] - 2)
        sq[c] = (P + Pp) ** 2 / F0(4); sq[cc] = -(P - Pp) ** 2 / F0(4)
    m0 = rootidx.count(0)
    if GEN:
        g = sum(G['g%d' % k] * t ** (EE - k) * s ** k for k in range(EE + 1)); sq[GEN] = g ** 2
        if pat in ('22', '31'):
            inv = {'22': 2, '31': 1}[pat]; order = [k for k in range(EE + 1) if k != inv]; pos = order.index(rcase)
            eqs += [G['g%d' % k] for k in order[:pos]] + [G['g%d' % rcase] - 1]
    elif pat in ('22', '31'):
        for k, S in enumerate(choice):
            if S.count(0) != m0: eqs.append(lam[k] - 1); break
    def form(c): return sum(F0(coef[c][i]) * sq[b] for i, b in enumerate(basis))
    for c in extra_rel:
        e = form(c) - sq[c]; eqs += [e.coefficient({t: DD - j, s: j}) for j in range(DD + 1)]
    for e_, c in enumerate(tri):
        Gc = [form(c).coefficient({t: DD - j, s: j}) for j in range(DD + 1)]
        kk_ = ks[e_]; n = 4 - kk_; h, w = G['h%d' % e_], G['w%d' % e_]
        eqs += Gc[:2 * kk_] + [h ** 2 - Gc[2 * kk_], 2 * h * w - 1]
        gt = [h]
        for j in range(1, n + 1): gt.append((Gc[2 * kk_ + j] - sum(gt[a] * gt[j - a] for a in range(1, j))) * w)
        for j in range(n + 1, 2 * n + 1): eqs.append(Gc[2 * kk_ + j] - sum(gt[a] * gt[j - a] for a in range(j - n, n + 1)))
    if ABPOINT:
        # seven-cell K0: the two odd cells a, b have a common odd point (type {a, b} occurs: shape II, x >= 1; (0,1)-pair:
        # all odd points); spec = 'aff' (at t = yab s) or 'inf' (at (1:0))
        fa, fb = form(ABC[0]), form(ABC[1])
        if spec == 'inf': eqs += [fa.coefficient({t: DD, s: 0}), fb.coefficient({t: DD, s: 0})]
        else: eqs += [fa.subs({t: G['yab'], s: 1}), fb.subs({t: G['yab'], s: 1})]
        spec = None
    if spec is not None:
        # line lemma: l_a o f has odd order e at the special root of R (location spec[0]), e = spec[1]
        loc, e = spec; Ga = [form(ALINE).coefficient({t: DD - j, s: j}) for j in range(DD + 1)]
        if loc == 'zero': Ga = Ga[::-1]
        eqs += Ga[:e] + [G['yl'] * Ga[e] - 1]
    return R, R.ideal([x for x in eqs if x != 0]), sq, form
def work(args, q):
    R, I, sq, form = build(*args)
    if I.is_one(): q.put(('unit', '')); return
    line = 'NON-UNIT, dim %d' % (I.dimension() - 2)
    try:
        pr = I.minimal_associated_primes()
        line += '; primes (dim, #gens): ' + str(sorted((P.dimension() - 2, len(P.gens())) for P in pr))
    except Exception as ex: line += '; decomposition failed: %s' % ex
    q.put(('nonunit', line))
def run_one(args, tlim):
    ctx = mp.get_context('fork'); q = ctx.Queue(); p = ctx.Process(target=work, args=(args, q)); p.start(); p.join(tlim)
    if p.is_alive(): p.kill(); p.join(); return ('timeout', '')
    try: return q.get(timeout=5)
    except Exception: return ('error', 'exit code %s' % p.exitcode)
if __name__ == '__main__':
    cachef = 'starkt_cache_%s.txt' % hashlib.md5((str(K0) + str(P0) + str(LINEODD) + ('ab' if ABPOINT else '')).encode()).hexdigest()[:10]
    DONE = {}
    try:
        for ln in open(cachef):
            k_, v_ = ln.rstrip('\n').split('\t', 1); DONE[k_] = v_
    except FileNotFoundError: pass
    CF = open(cachef, 'a')
    print('K0 =', K0, 'line lemma cell', ALINE if LINEODD else None, 'ab point', ABC if ABPOINT else None, 'pairs', pairs, 'lones', lones, 'generic lone', GEN, 'triangular', tri, 'basis', basis,
          'extra relations from', extra_rel, 'field', F0, 'time limit per case', TLIM); sys.stdout.flush()
    t0 = time.time(); tot = {}; NON = []; TO = []
    for pat in patterns:
        subs, mult = subsets(patterns[pat])
        rcases = ((0, 1, 3, 4) if pat == '22' else (0, 2, 3, 4) if pat == '31' else (0,)) if GEN else (0,)
        for rc in rcases:
            cnt = {}
            for choice in itertools.product(subs, repeat=len(pairs)):
                if len(set(choice)) < len(choice): cnt['composite (repeated root set)'] = cnt.get('composite (repeated root set)', 0) + 1; continue
                specl = [None] if not LINEODD else [(loc, e) for loc, mm in specials(pat) for e in range(1, 2 * mm, 2)]
                if ABPOINT: specl = ['aff', 'inf']
                for ks, spec in itertools.product(itertools.product(range(5), repeat=len(tri)), specl):
                    key = '%s|%s|%s|%s|%s' % (pat, rc, choice, ks, spec)
                    if key in DONE: st, line = DONE[key].split('\t') if '\t' in DONE[key] else (DONE[key], '')
                    else:
                        st, line = run_one((pat, rc, choice, ks, spec), TLIM)
                        if st in ('unit', 'nonunit'): CF.write('%s\t%s\t%s\n' % (key, st, line)); CF.flush()
                    cnt[st] = cnt.get(st, 0) + 1
                    if st == 'nonunit': NON.append(key); print('   %s: %s' % (key, line)); sys.stdout.flush()
                    if st in ('timeout', 'error'): TO.append(key); print('   %s: %s %s' % (key, st.upper(), line)); sys.stdout.flush()
            print('  pattern %s rcase %s: %s (%.0f s)' % (pat, rc, cnt, time.time() - t0)); sys.stdout.flush()
    print('RESULT: K0 %s: %d non-unit cases %s; %d TIMEOUT/ERROR cases %s' % (K0, len(NON), NON, len(TO), TO))
