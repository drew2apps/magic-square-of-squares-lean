"""Written by an AI model (z50), not read by a person.

z50: own 2-descent on the six curves of the round-14 closures, with own models and S = {2} u bad u {3,5,7,11}.
Usage: python3 -I z50_run_descent.py D1 4    (or C1 5, C2 4, C2 6, D1 5, D1 6)
Also: images of the known rational points / quadratic pairs (lower bound), torsion by #J(F_p) (hyperellcharpoly).
"""
import sys, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z50_descent import Descent, pari, P, f2_rank, monic_odd_from_lead

print("Written by an AI model (z50), not read by a person.")
fam, k = sys.argv[1], int(sys.argv[2])
x = P('x')

def Sm(m, z):
    a, b = P(1), z
    if m == 0:
        return a
    for _ in range(m - 1):
        a, b = b, z * b - a
    return b

def diag_H(k):
    # (1+t^2)^(2k) - N(t)^2 with N = Im(1+it)^(2k) + (1+t^2) Im(1+it)^(2k-2), x = t^2  (own construction)
    t = P('t')
    def Im_pow(m):
        return pari.imag(pari.Pol((1 + P('I') * t)**m, 't'))
    N = Im_pow(2 * k) + (1 + t**2) * Im_pow(2 * k - 2)
    Ht = (1 + t**2)**(2 * k) - N**2
    # substitute t^2 = x
    H = pari.substpol(Ht, 't^2', x)
    return H, N

if fam == 'D1':
    H, N = diag_H(k)
    fac = pari.factor(H)
    print(f"D1, k = {k}: H(x) = {H}\n   factors: {fac}")
    h = pari.divrem(H, x - 1)[0]
    assert pari.divrem(H, x - 1)[1] == 0
    n = 2 * k - 1
    ht = pari.simplify(pari.substpol(h, 'x', 1 + 1 / x) * x**n)   # Y^2 = ht(X), X = 1/(x-1), Y = y X^k
    f, c = monic_odd_from_lead(ht)          # X' = c X = c/(x-1)
    print(f"   odd model: Y^2 = {ht} (X = 1/(x-1)); monic: X' = {c}*X: f = {f}")
    def to_model(x0):
        if x0 == 'inf':
            return P(0)
        return c / (P(x0) - 1)
    known = ['0', '-1', '3', '1/3', 'inf']
    quad = {4: ['x^2 - 6*x + 1'], 5: ['x^2 - 6*x + 1', 'x^2 - 10*x + 5', '5*x^2 - 10*x + 1'],
            6: ['x^2 - 10*x + 5', '5*x^2 - 10*x + 1', 'x^2 - 14*x + 1']}[k]
    Horig = H
elif fam in ('C1', 'C2'):
    f1 = 4 + x * Sm(k - 1, x + 2)**2
    print(f"{fam}, k = {k}: f1 = {f1}")
    n = 2 * k - 1
    if fam == 'C1':
        f, c = f1, P(1)
        to_model = lambda x0: P(x0)
        Horig = f1
    else:
        F = pari.simplify(pari.substpol(f1, 'x', -1 / x) * x**n)  # y^2 = -x f1(x), x = -1/X, Y = y X^k
        f, c = monic_odd_from_lead(F)   # X' = c X = -c/x
        print(f"   odd model: Y^2 = {F} (X = -1/x); monic X' = {c}*X: f = {f}")
        to_model = lambda x0: (-c / P(x0)) if x0 != 'inf' else P(0)
        Horig = -x * f1
    known = [str(a) for a in range(-4, 1)]
    quad = []
else:
    raise SystemExit("unknown family")

t0 = time.time()
D = Descent(f, extra=(3, 5, 7, 11), seed=50 + k, scale=c)
print(f"   genus {D.g}; disc f factored: {pari.factor(abs(pari.poldisc(f)))}")
print(f"   class-map spot checks against nfislocalpower: mismatches {D.check_class_maps(4)}")
dim, info = D.selmer()
for (p, r, tgt, tries, ok) in info:
    print(f"   place {p}: local image dim {r} (target {tgt}) after {tries} samples: {'complete' if ok else 'INCOMPLETE'}")
print(f"   dim Sel^2 = {dim}; dim J(Q)[2] = 0 (f irreducible); rank bound {dim}  [{time.time()-t0:.1f}s]")
allok = all(i[4] for i in info)
print(f"   all local images complete: {allok}")

# known points
vecs = []
names = []
for x0 in known:
    if x0 == 'inf':
        yy2 = pari.pollead(Horig)
    else:
        yy2 = pari.subst(Horig, 'x', P(x0))
    if not pari.issquare(yy2):
        continue
    if x0 != 'inf' and yy2 == 0:
        continue
    X0 = to_model(x0)
    # check the point lies on the monic model
    Y2 = pari.subst(f, 'x', X0)
    assert pari.issquare(Y2), (x0, X0, Y2)
    if Y2 == 0:
        continue
    if fam in ('C1',) and x0 == 'inf':
        continue
    v, el = D.divisor_class_vector(x - X0)
    vecs.append(v)
    names.append(f"x={x0}")
    assert D.in_selmer_locally(el), "known class not in local images!"
r_rat = f2_rank(vecs)
print(f"   rational points (orig. x): {names}; F2-rank of classes in prod_v L_v*/L_v*2: {r_rat}")
for q in quad:
    qp = P(q)
    Kq = pari.nfinit(pari.polredabs(qp))
    # is H(x) a square in Q[x]/q ?  factor Y^2 - H over Q[x]/(q)
    a_, b_, c_ = [pari.polcoef(qp, i) for i in (2, 1, 0)]
    Dq = b_**2 - 4 * a_ * c_
    nfq = pari.nfinit(P('y')**2 - Dq)
    xr = (-b_ + P('y')) / (2 * a_)
    Hy = pari.subst(Horig, 'x', xr)
    sq = pari.nffactor(nfq, x**2 - Hy)
    is_sq = int(pari.matsize(sq)[0]) == 2
    # minimal polynomial of X' = to_model(x) over Q
    if fam == 'D1':
        Xm = pari.Mod(c, qp / pari.pollead(qp)) / pari.Mod(x - 1, qp / pari.pollead(qp))
    u = pari.minpoly(Xm)
    u = u / pari.pollead(u)
    v, el = D.divisor_class_vector(u)
    insel = D.in_selmer_locally(el)
    vecs.append(v)
    names.append(f"{{{q}}}")
    print(f"   quadratic pair {{{q} = 0}}: H(x) square in Q(x): {is_sq}; X' minimal polynomial {u}; class in local images: {insel}")
print(f"   all known classes: {names}; F2-rank {f2_rank(vecs)}  => rank J(Q) >= {f2_rank(vecs)} (J(Q)[2] = 0)")
# torsion
gl = 0
orders = []
for p in pari.primes(16):
    p = int(p)
    if p == 2 or pari.poldisc(f) % p == 0:
        continue
    cp = pari.hyperellcharpoly(pari.Mod(1, p) * f)
    Np = int(pari.subst(cp, 'x', 1))
    orders.append((p, Np))
    gl = pari.gcd(gl, Np)
print(f"   #J(F_p) for good odd p < 55: {orders}; gcd = {gl}")
print(f"   total time {time.time()-t0:.1f}s")
