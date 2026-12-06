"""Written by an AI model (z50), not read by a person.

z50: re-check of the authors' rule (b) for C1 (k = 5): every residue disk of C1(F_p) WITHOUT using the problem's
congruence conditions, so that the statement C1(Q) = {oo, (-3,+-1), (0,+-2)} itself is tested.
Constants of integration for an empty disk: choose x0 in Z in the disk, d = squarefree part of f1(x0),
K = Q(sqrt d), Q = (x0, s sqrt d) in C1(K); find c1, c2 with c1 D1 + c2 D2 + [Q - oo] in ker(J -> J(F_p)) (the
embedding K -> Q_p chosen so that Q lies in the disk), compute E = [Q - oo] + c1 D1 + c2 D2 by exact Cantor over K,
embed E into Q_p and take its logarithm (z50_jac.log_J1_general). For omega in Ann, int_oo^Q omega = <log E, omega>.
A rational point P = (x0 + p z, .) of the disk needs <log E, omega> + a0(omega) p z = 0 mod p^2 for all omega
(a0 = A_omega(x0)/(2 y0); higher terms have valuation >= 2 for p >= 3).
Usage: python3 -I z50_constants.py 11
"""
import sys, time, itertools
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z50_jac import pari, X, Jac, reduce_mod_p, find_relations, infinity_expansions, log_J1_general, to_rat
from z50_models import model, known_points

print("Written by an AI model (z50), not read by a person.")
p = int(sys.argv[1])
Kprec, Nint, Nemb = 8, 60, 400
d = model('C1', 5)
f, g = d['f'], d['g']
JQ = Jac(f); Jp = Jac(f, p)
t0 = time.time()
pts = known_points(d)
gens = {x0: (X - Xp, Y * X**0) for (x0, Xp, Y) in pts}
D1, D2 = gens['-3'], gens['0']
print(f"C1 k=5, p = {p}: base D1 = [(-3,{pts[0][2] if pts[0][0]=='-3' else ''}) - oo], D2 = [(0, .) - oo]")
D1p, D2p = reduce_mod_p(D1, p), reduce_mod_p(D2, p)
M = 4 * Kprec + 16
expans = infinity_expansions(f, g, M)

# ---- annihilator (as in z50_chab.py)
def rel_lattice(B=400):
    rels = find_relations(Jp, [D1p, D2p], B)
    Mrel = pari.mattranspose(pari.matrix(len(rels), 2, [c for r in rels for c in r]))
    Hn = pari.mathnf(Mrel)
    Lb = Hn * pari.qflll(Hn)
    return [[int(Lb[i, j]) for i in range(2)] for j in range(2)], pari.matdet(Hn)
basis, idx = rel_lattice()
print(f"  relation lattice index {idx}, LLL basis {basis}")
def combo(cs, Ds, J=JQ):
    E = J.zero
    for c, D in zip(cs, Ds):
        if c:
            E = J.add(E, J.mul(c, D))
    return E
cands = sorted(set(tuple(sum(m[j] * basis[j][i] for j in range(2)) for i in range(2)) for m in itertools.product(range(-2, 3), repeat=2) if any(m)), key=lambda r: sum(map(abs, r)))
logs, chosen = [], []
for r in cands:
    if tuple(-c for c in r) in chosen:
        continue
    if chosen and int(pari.matrank(pari.matrix(len(chosen) + 1, 2, [c for rr in chosen + [r] for c in rr]))) < len(chosen) + 1:
        continue
    E = combo(r, [D1, D2])
    try:
        lv, info = log_J1_general(E, f, g, p, Kprec, expans, N=Nint)
    except (ValueError, AssertionError) as ex:
        continue
    chosen.append(r); logs.append(lv)
    if len(chosen) == 2:
        break
print(f"  relations used {chosen}")
# p-adic kernel of the 2 x 4 log matrix: solve by Cramer on a 2x2 minor of minimal valuation
L = [[c for c in row] for row in logs]
best = None
for (a, b) in itertools.combinations(range(g), 2):
    det = L[0][a] * L[1][b] - L[0][b] * L[1][a]
    if det != 0 and (best is None or pari.valuation(det, p) < best[0]):
        best = (pari.valuation(det, p), a, b, det)
vdet, a, b, det = best
free = [j for j in range(g) if j not in (a, b)]
ann = []
for j in free:
    # w_j = 1, solve L[i][a] w_a + L[i][b] w_b = -L[i][j]
    wa = (-L[0][j] * L[1][b] + L[1][j] * L[0][b]) / det
    wb = (-L[0][a] * L[1][j] + L[1][a] * L[0][j]) / det
    w = [pari(0)] * g
    w[j] = pari(1); w[a] = wa; w[b] = wb
    vmin = min(pari.valuation(c, p) for c in w if c != 0)
    ann.append([c / pari(p)**vmin for c in w])
print(f"  minor valuation {vdet}; annihilator basis mod p: {[[int(pari.lift(pari.Mod(c, p))) for c in w] for w in ann]}  [{time.time()-t0:.1f}s]")
for w in ann:
    for lv in logs:
        s_ = sum(lv[j] * w[j] for j in range(g))
        assert s_ == 0 or pari.valuation(s_, p) >= Kprec - vdet - 1

# ---- disks
fp = pari.Mod(1, p) * f
disks = []
for xb in range(p):
    val = pari.subst(fp, 'x', xb)
    if val == 0:
        disks.append(('W', xb, 0))
    elif pari.issquare(val):
        rr = int(pari.lift(pari.sqrt(val)))
        disks += [('A', xb, rr), ('A', xb, (-rr) % p)]
known = set()
for (x0, Xp, Y) in pts:
    for sg in (1, -1):
        known.add(('A', int(pari.lift(pari.Mod(Xp, p))), int(pari.lift(pari.Mod(sg * Y, p)))))
def Aval(w, xx):
    return sum(w[j] * xx**j for j in range(g))
res = {}
for disk in disks + [('inf', None, None)]:
    if disk[0] == 'inf':
        nv = any(pari.Mod(w[g - 1], p) != 0 for w in ann)
        res[disk] = 'K' if nv else 'K?'
        print(f"    disk {disk}: known point oo; omega-bar nonzero: {nv} -> {res[disk]}")
        continue
    xb = disk[1]
    nv = any(pari.Mod(Aval(w, xb), p) != 0 for w in ann)
    if disk in known:
        res[disk] = 'K' if nv else 'K?'
        print(f"    disk {disk}: known rational point; omega-bar nonzero: {nv} -> {res[disk]}")
        continue
    if disk[0] == 'W':
        res[disk] = 'W' if nv else 'W?'
        print(f"    disk {disk}: Weierstrass, no known point; omega-bar nonzero: {nv} -> {res[disk]}")
        continue
    # empty non-Weierstrass disk: constants
    ts = time.time()
    x0 = None
    for cand in sorted(range(-60, 61), key=abs):
        if cand % p == xb and pari.subst(f, 'x', cand) != 0:
            fx = pari.subst(f, 'x', cand)
            if not pari.issquare(fx):
                x0 = cand
                break
    fx0 = pari.subst(f, 'x', x0)
    core = pari.core(fx0)
    s = pari.sqrtint(fx0 // core) if fx0 > 0 else pari.sqrtint(fx0 // core)
    assert s * s * core == fx0
    rp = pari.lift(pari.sqrt(pari.Mod(core, p)))
    # choose the sign of sqrt(core) mod p so that s*sqrt(core) = ybar
    if (s * rp - disk[2]) % p != 0:
        rp = (-rp) % p
    assert (s * rp - disk[2]) % p == 0
    # p-adic sqrt of core to precision Nemb with that residue
    rN = pari.truncate(pari.sqrt(pari('%s + O(%d^%d)' % (core, p, Nemb))))
    if (rN - rp) % p != 0:
        rN = (-rN) % (pari(p)**Nemb)
    assert (rN * rN - core) % (pari(p)**(Nemb - 2)) == 0
    yv = pari('y')
    Kpol = yv**2 - core
    DQ = (X - x0, pari.Mod(s * yv, Kpol) * X**0)
    DQp = (X - x0, pari.Mod(s * rp, p) * X**0)
    DQp = (DQp[0] * pari.Mod(1, p), DQp[1])
    # find c1, c2 with c1 D1 + c2 D2 = -DQ in J(F_p)
    B = 500
    table = {}
    Q = Jp.zero
    mult1 = {0: Jp.zero}
    for m in range(1, B + 1):
        Q = Jp.add(Q, D1p); mult1[m] = Q; mult1[-m] = Jp.neg(Q)
    for m, Dm in mult1.items():
        table.setdefault(Jp.key(Dm), []).append(m)
    found = None
    for mQ in (1, 2, 3, 4, 6, 8, 12):
        target = Jp.neg(Jp.mul(mQ, DQp))
        for c2 in sorted(range(-B, B + 1), key=abs):
            R = Jp.add(target, Jp.neg(Jp.mul(c2, D2p))) if c2 else target
            k_ = Jp.key(R)
            if k_ in table:
                c1 = min(table[k_], key=abs)
                found = (c1, c2)
                break
        if found:
            break
    assert found, "no small combination"
    c1, c2 = found
    E = JQ.add(JQ.mul(mQ, DQ), combo((c1, c2), [D1, D2]))
    # embed K -> Q_p (y -> rN)
    def emb(poly):
        cs = pari.Vec(pari.Pol(poly))
        out = 0
        for i, c in enumerate(cs):
            cl = pari.lift(c) if str(pari.type(c)) == 't_POLMOD' else c
            val = pari.subst(pari.Pol(cl, 'y'), 'y', rN) if str(pari.type(cl)) == 't_POL' else cl
            out = out + val * X**(len(cs) - 1 - i)
        return out
    Ee = (emb(E[0]), emb(E[1]))
    try:
        lv, info = log_J1_general(Ee, f, g, p, Kprec, expans, N=Nint)
    except (ValueError, AssertionError) as ex:
        res[disk] = f'not computed ({ex})'
        print(f"    disk {disk}: x0 = {x0}, d = {core}: E non-generic ({ex}) -> undecided")
        continue
    y0 = s * rN
    cs_ = [sum(lv[j] * w[j] for j in range(g)) / mQ for w in ann]
    a0 = [Aval(w, x0) / (2 * y0) for w in ann]
    vc = [pari.valuation(c, p) if c != 0 else 99 for c in cs_]
    if min(vc) == 0:
        verdict = 'EMPTY (a constant is a unit)'
    else:
        # first order: c/p + a0 z = 0 mod p for all omega
        sols = set()
        for z in range(p):
            if all(pari.Mod(c / p + a * z, p) == 0 for c, a in zip(cs_, a0)):
                sols.add(z)
        verdict = 'EMPTY (first-order system inconsistent)' if not sols else f'UNDECIDED (first order allows z = {sorted(sols)})'
    res[disk] = verdict
    print(f"    disk {disk}: x0 = {x0}, f(x0) = {fx0} = {s}^2*{core}; m, c1, c2 = {mQ}, {c1}, {c2}; E: {info['inf_deg']} near oo, pairs {info['pairs']}; "
          f"v_p(int_oo^Q omega) = {vc}; -> {verdict}  [{time.time()-ts:.1f}s]")
ok = all(v in ('K', 'W') or v.startswith('EMPTY') for v in res.values())
print(f"  RESULT p = {p}: {'C1(Q) = {oo, (-3,+-1), (0,+-2)} (every disk decided)' if ok else 'not all disks decided'}  [{time.time()-t0:.1f}s]")
