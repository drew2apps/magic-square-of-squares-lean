"""Written by an AI model (z50), not read by a person.

z50: undercount controls for z50_descent.py in genus 3, 4, 5 (degree 7, 9, 11, the degrees of the review's curves):
curves Y^2 = f(X), f monic irreducible, built to have many small rational points; the F2-rank r0 of the classes
x(P) - theta of the points found (images in prod_v L_v*/L_v*2) is a lower bound for dim Sel^2 (J(Q)[2] = 0), and every
class must lie in the computed local images. A Selmer dimension below r0, or a class outside, would be a bug.
(Controls only: class groups by bnfinit without bnfcertify, i.e. under GRH.)
"""
import sys, random, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z50_descent import Descent, pari, P, f2_rank

print("Written by an AI model (z50), not read by a person.")
x = P('x')
random.seed(2026)
done = {7: 0, 9: 0, 11: 0}
tries = 0
while any(v < 2 for v in done.values()) and tries < 1500:
    tries += 1
    n = random.choice([n for n in done if done[n] < 2])
    # f = prod (x - a_i) + c^2 * h(x)^2-free trick: f(a) = square at chosen a's: f = h(x)^2 + prod_{i}(x - a_i) * m(x)
    roots = random.sample(range(-6, 7), 4)
    g_ = (n - 1) // 2
    h = sum(random.randint(-3, 3) * x**i for i in range(g_ + 1))
    m = x**(n - 4) + sum(random.randint(-2, 2) * x**i for i in range(n - 4))
    f = h**2 * 0 + 1
    pr = 1
    for a in roots:
        pr *= (x - a)
    f = pr * m + h**2
    f = pari.simplify(f)
    if int(pari.poldegree(f)) != n or pari.pollead(f) != 1:
        continue
    if int(pari.matsize(pari.factor(f))[0]) != 1:
        continue
    if pari.poldisc(f) == 0:
        continue
    # bad primes must be factorable quickly
    Dd = abs(pari.poldisc(f))
    if Dd > (10**24 if n < 11 else 10**45):
        continue
    t0 = time.time()
    try:
        D = Descent(f, extra=(3, 5), seed=tries, log=lambda *a: None, certify=False)
        dim, info = D.selmer()
    except Exception as e:
        print(f"  skipped f = {f}: {e}")
        continue
    if not all(i[4] for i in info):
        print(f"  f = {f}: local image incomplete, skipped")
        continue
    vecs, outside = [], 0
    pts = []
    for x0 in range(-30, 31):
        v2 = pari.subst(f, 'x', x0)
        if v2 != 0 and pari.issquare(v2):
            pts.append(x0)
            vv, el = D.divisor_class_vector(x - x0)
            vecs.append(vv)
            if not D.in_selmer_locally(el):
                outside += 1
    r0 = f2_rank(vecs) if vecs else 0
    status = 'OK' if (dim >= r0 and outside == 0) else 'BUG'
    print(f"deg {n} (genus {(n-1)//2}): f = {f}\n   integral points x in {pts}; F2-rank of their classes {r0}; dim Sel^2 = {dim}; classes outside local images: {outside} -> {status}  [{time.time()-t0:.1f}s]")
    sys.stdout.flush()
    done[n] += 1
print(f"controls run: {done}")
