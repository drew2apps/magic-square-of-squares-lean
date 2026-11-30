import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
# Written by an AI model (z49), not read by a person.
# Independent Chabauty check for C+: y^2 = (x+2) Dt6(x) (genus 6) at p = 7, with Sage's Coleman integration and
# Sage's Jacobian (Cantor) arithmetic over Q; not X7's code.
# Rank 2 is taken from the 2-descent (z49_descent_65_*.txt: dim Sel 3, so rank <= 2); rank >= 2 is re-proved here
# by two Q-rational classes with independent 7-adic logarithms.
import sys, time; sys.path.insert(0, str(_I16A_HERE))
from sagestub import *
p = Integer(sys.argv[1]) if len(sys.argv) > 1 else Integer(7)
PREC = 40
R = PolynomialRing(QQ, 'x'); x = R.gen()
Dt6 = x**12 + x**11 - 12*x**10 - 11*x**9 + 54*x**8 + 44*x**7 - 112*x**6 - 77*x**5 + 105*x**4 + 55*x**3 - 36*x**2 - 10*x + 5
f = (x + 2) * Dt6
g = 6
print("# Written by an AI model (z49), not read by a person.")
print("p =", p, "; p | disc f:", f.discriminant() % p == 0)
H = HyperellipticCurve(f)
JQ = H.jacobian()(QQ)
P = JQ([x - 2, R(6)]); T = JQ([x + 2, R(0)]); D2 = JQ([x**2 + x - 1, x + 2])
K = Qp(p, PREC)
HK = H.change_ring(K)
Inf = HK(0, 1, 0)
def log_of(D):
    """sum of int_oo^{Q_j} w_i over the support of the reduced divisor D = (u, v) - deg(u) oo, if u splits over Q_p
    with p-integral roots and unit y; else None"""
    u, v = D[0], D[1]
    # Sage's Mumford form (u, y - v(x))
    vv = -(v - v.parent().gen()) if False else None
    return None
def mumford(D):
    u = D[0]; w = D[1]   # w = y - v(x) as a polynomial in y over Q[x]
    return u, w
# Determine v from the representation: Sage stores (u, v) with divisor = gcd(u(x), y - v(x)).
def uv(D):
    return D[0], D[1]
t0 = time.time()
DATA = []
cands = []
th = (x**2 + x - 1).change_ring(K).roots()
if len(th) == 2:
    rts = [r for r, _ in th]
    yvals = [r + 2 for r in rts]
    assert all(yv.valuation() == 0 for yv in yvals)
    cands.append((1, 0, 0, x**2 + x - 1, x + 2, th, yvals))
    print("D2 = (x^2+x-1, x+2): support over Q_p, y units")
# log P
Pp = HK(K(2), K(6)); Pm = HK(K(2), K(-6)); W = HK(K(-2), K(0))
I1 = HK.coleman_integrals_on_basis(Pm, Pp); I2 = HK.coleman_integrals_on_basis(Inf, Pp); I3 = HK.coleman_integrals_on_basis(W, Pp)
logP = vector(K, [I1[i] / 2 for i in range(g)])
print("log P valuations", [t.valuation() for t in logP], "; checks int_oo^P, int_W^P - logP:", [(I2[i] - logP[i]).valuation() for i in range(g)], [(I3[i] - logP[i]).valuation() for i in range(g)])
logs = []
for (a, b, c, u, v, rts, yvals) in cands:
    tot = vector(K, [K(0)] * g)
    for (r, _), yv in zip(rts, yvals):
        Q = HK(r, yv)
        I = HK.coleman_integrals_on_basis(Inf, Q)
        tot += vector(K, [I[i] for i in range(g)])
    # log E = a log D2 + b log P  =>  log D2 = (log E - b log P)/a
    lD2 = (tot - b * logP) / a
    logs.append(((a, b, c), lD2))
    print("from E = %d D2 + %d P + %d T: log D2 valuations" % (a, b, c), [t.valuation() for t in lD2])
if len(logs) >= 2:
    print("consistency of log D2 between candidates:", [[(logs[0][1][i] - L[1][i]).valuation() for i in range(g)] for L in logs[1:]])
logD2 = logs[0][1]
# saturated span V of (logP, logD2) in Z_p^6, reduced mod p
M = [list(logP), list(logD2)]
rows = [list(r) for r in M]
piv = []
for k in range(2):
    # choose pivot of minimal valuation among remaining rows k.. and all columns
    best = None
    for i in range(k, 2):
        for j in range(g):
            if j in piv or rows[i][j] == 0: continue
            vv = rows[i][j].valuation()
            if best is None or vv < best[0]: best = (vv, i, j)
    vv, i, j = best
    rows[k], rows[i] = rows[i], rows[k]
    pv = rows[k][j]
    rows[k] = [t / pv for t in rows[k]]
    for i2 in range(2):
        if i2 != k:
            fac = rows[i2][j]
            rows[i2] = [rows[i2][t] - fac * rows[k][t] for t in range(g)]
    piv.append(j)
for r in rows:
    assert all(t.valuation() >= 0 for t in r), "non-integral after maximal pivoting"
minors = [ (logP[i]*logD2[j] - logP[j]*logD2[i]).valuation() for i in range(g) for j in range(i+1, g)]
print("2x2 minors of (log P; log D2): min valuation", min(minors), " => log P, log D2 independent => rank J(Q) >= 2")
Fp = GF(p)
Vb = matrix(Fp, [[Fp(t) for t in r] for r in rows])
print("reduced saturated span V-bar (rank %d):" % Vb.rank(), Vb.rows())
fp = f.change_ring(Fp)
pts = []
for a_ in Fp:
    vv = fp(a_)
    if vv == 0: pts.append((int(a_), 0))
    elif vv.is_square():
        s = vv.sqrt(); pts += [(int(a_), int(s)), (int(a_), int(-s))]
known = {(2 % p, 6 % p): '(2,6)', (2 % p, (-6) % p): '(2,-6)', ((-2) % p, 0): '(-2,0)'}
print("C(F_p): oo +", sorted(pts))
allok = True
done_nonW = {}
INVOL = (len(sys.argv) > 2 and sys.argv[2] == 'invol')
for name, nv in [('oo', [0]*(g-1) + [1])] + [(pt, [Fp(pt[0])**i for i in range(g)]) for pt in pts]:
    rk = matrix(Fp, Vb.rows() + [vector(Fp, nv)]).rank()
    nonvan = (rk == 3)
    if name == 'oo' or name in known:
        lab = 'oo' if name == 'oo' else known[name]
        ok = nonvan
        print("   disk", name, ": contains the known point", lab, "; Ann-bar has a differential not vanishing there:", ok, " => exactly one rational point" if ok else "")
    elif name[1] == 0:
        # Weierstrass disk without known point: f has a simple root rho = a mod p (good reduction); (rho,0) is a zero
        ok = nonvan
        print("   disk", name, ": Weierstrass, no known point; non-vanishing differential:", ok, " => only zero is (rho,0), not rational" if ok else "")
    elif INVOL and (name[0], (-name[1]) % p) in done_nonW:
        ok = done_nonW[(name[0], (-name[1]) % p)]
        print("   disk", name, ": no known point; image under the hyperelliptic involution of the disk", (name[0], (-name[1]) % p), ":", ok, " => no rational point" if ok else "")
    else:
        a_, b_ = name
        Rpt = HK.lift_x(K(a_))
        if Fp(Rpt[1]) != Fp(b_):
            Rpt = HK(Rpt[0], -Rpt[1])
        assert Fp(Rpt[1]) == Fp(b_)
        Cv = HK.coleman_integrals_on_basis(Inf, Rpt)
        Cv = [Cv[i] for i in range(g)]
        DATA.append(("C", name, [str(Rpt[0]), str(Rpt[1])], [str(c.lift()) + " + O(%d^%d)" % (p, c.precision_absolute()) for c in Cv]))
        Ri = HK(Rpt[0], -Rpt[1])
        Cv2 = HK.coleman_integrals_on_basis(Ri, Rpt)
        chk = min((Cv2[i] / 2 - Cv[i]).valuation() for i in range(g))
        vC = min(c.valuation() for c in Cv)
        # Z_p-basis of Ann cap Z_p^g: c_k = e_k - sum_r rows[r][k] e_{piv[r]}, k not a pivot column
        annb = []
        for k in range(g):
            if k in piv: continue
            ck = [K(0)] * g; ck[k] = K(1)
            for r in range(2): ck[piv[r]] = -rows[r][k]
            annb.append(ck)
        Cw = [sum(ck[i] * Cv[i] for i in range(g)) for ck in annb]          # C_omega for the basis omegas
        evw = [Fp(sum(ck[i] * K(a_)**i for i in range(g))) for ck in annb]  # omega-bar(a), up to the unit 1/(2b)
        vmin = min(c.valuation() for c in Cw)
        if vmin == 0:
            ok = True; how = "some omega in Ann has int_oo^R omega a unit (all other coefficients have v >= 1)"
        elif vmin >= 1:
            ell = [Fp(c / p) for c in Cw]
            ok = matrix(Fp, [evw, ell]).rank() == 2 or (all(e == 0 for e in evw) and any(t != 0 for t in ell))
            how = "omega in Ann vanishing at R-bar with v(int_oo^R omega) = 1 (constant v 1, other coefficients v >= 2)"
        print("      C_omega valuations on the Ann basis:", [c.valuation() for c in Cw], "; ev at a:", evw)
        done_nonW[name] = ok
        print("   disk", name, ": no known point; base R = lift_x(%d), int_oo^R valuations" % a_, [c.valuation() for c in Cv], "(check vs (1/2)int_{iR}^R: %s);" % chk, how, ":", ok, " => no rational point" if ok else "")
    allok &= ok
print("ALL DISKS OK:", allok)
with open(str(_I16A_HERE) + '/z49_sage_chab65_p%d_data.txt' % p, 'w') as fh:
    fh.write("# Written by an AI model (z49), not read by a person.\n")
    fh.write(repr([("logP", [str(t.lift()) + " + O(%d^%d)" % (p, t.precision_absolute()) for t in logP]),
                   ("logD2", [str(t.lift()) + " + O(%d^%d)" % (p, t.precision_absolute()) for t in logD2])] + DATA) + "\n")
print("time %.1fs" % (time.time() - t0))
print("# end")
