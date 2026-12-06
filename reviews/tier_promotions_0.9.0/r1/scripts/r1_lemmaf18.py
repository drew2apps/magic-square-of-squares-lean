"""r1_lemmaf18.py -- reviewer's independent recomputation for Lemma F (separate AI review, Claude).
PARI (cypari2) for everything; does not import the writer's code except, in part Z, to compare models.
Usage: python3 -I r1_lemmaf.py [path_to_writer_lemma_f_folder]
"""
import sys, itertools
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
G = lambda s: pari(s)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg, flush=True)
    ok = ok and bool(c)

# variables: x, y exist with top priority; create t, s, r below them
G("t; s; r;")
G("F0 = r^2 + t^2; F8 = 1 + r^2*t^2; FL = (r+1)^2*(t-1)^2 + (r-1)^2*(t+1)^2;"
  "FU = (r-1)^2*(t-1)^2 + (r+1)^2*(t+1)^2; F4 = 2*(r^2+1)*(t^2+1);")
FORMS = {'0': G("F0"), '8': G("F8"), 'L': G("FL"), 'U': G("FU"), '4': G("F4")}
ORDER = "08LU4"
X, T, Sv, Rv = G("x"), G("t"), G("s"), G("r")

def evensub(f, v):
    """f even in v -> g with f = g(v^2), as polynomial in x"""
    g = pari.substpol(f, v**2, X)
    assert pari.subst(g, X, v**2) == f
    return g

def tauform(f, D):
    """(1-s)^D f((1+s)/(1-s)) (f in t, formal degree D); must be even in s"""
    q = pari.simplify(pari.subst(f, T, (1 + Sv) / (1 - Sv)) * (1 - Sv)**D)
    assert pari.subst(q, Sv, -Sv) == q
    return q

def piece(Tset):
    f = G(1)
    for j in Tset: f *= FORMS[j]
    return f

atoms = []      # (name, piece, poly in x over Q[r], D)
pieces = []
for k in range(2, 6):
    for c in itertools.combinations(ORDER, k):
        nm = "".join(c); P = piece(c); D = 2 * k
        pieces.append((nm, P, D))
        sig = (('L' in c) == ('U' in c)); tau = (('0' in c) == ('8' in c))
        if k == 2:
            atoms.append((nm, nm, pari.subst(P, T, X), 4)); continue
        if nm == "08LU":
            g = evensub(P, T); atoms.append((nm + "/s", nm, g, 4))
            q = tauform(pari.subst(X * g, X, T), 6); h = evensub(q, Sv)
            atoms.append((nm + "/si/t", nm, h, 4)); atoms.append((nm + "/si/ti", nm, X * h, 4)); continue
        if sig:
            g = evensub(P, T)
            Dg = 2 * ((pari.poldegree(g, X) + 1) // 2); Dx = 2 * ((pari.poldegree(X * g, X) + 1) // 2)
            atoms.append((nm + "/s", nm, g, Dg)); atoms.append((nm + "/si", nm, X * g, Dx)); continue
        if tau:
            q = tauform(P, D); h = evensub(q, Sv)
            Dg = 2 * ((pari.poldegree(h, X) + 1) // 2); Dx = 2 * ((pari.poldegree(X * h, X) + 1) // 2)
            atoms.append((nm + "/t", nm, h, Dg)); atoms.append((nm + "/ti", nm, X * h, Dx)); continue
        atoms.append((nm, nm, pari.subst(P, T, X), 6))
gen = {a[0]: a[3] // 2 - 1 for a in atoms}
check(len(atoms) == 39 and sum(1 for a in atoms if gen[a[0]] == 1) == 29 and sum(1 for a in atoms if gen[a[0]] == 2) == 10,
      f"39 atoms: {sum(1 for a in atoms if gen[a[0]]==1)} of genus 1, {sum(1 for a in atoms if gen[a[0]]==2)} of genus 2")
for nm, P, D in pieces:
    gs = sum(gen[a[0]] for a in atoms if a[1] == nm)
    if gs != len(nm) - 1: check(False, f"genera of {nm}")
check(sum(len(nm) - 1 for nm, _, _ in pieces) == 49, "sum of piece genera 49")

CLASSES = [("E_0L", ["0L", "0U", "8L", "8U"]), ("E_04", ["04", "84"]), ("E_L4", ["L4", "U4"]), ("E_08", ["08"]),
    ("E_LU", ["LU"]), ("E'", ["084/s", "084/si"]), ("E''", ["LU4/s", "LU4/si"]), ("E_1", ["0LU/s", "8LU/si"]),
    ("E_2", ["0LU/si", "8LU/s"]), ("E_t1", ["08L/t", "08U/ti"]), ("E_t2", ["08L/ti", "08U/t"]),
    ("A_2", ["0L4", "0U4", "8L4", "8U4"]), ("E(08LU)", ["08LU/s"]), ("E_a", ["08LU/si/t"]), ("E_b", ["08LU/si/ti"]),
    ("E(LU04)", ["0LU4/s", "8LU4/s"]), ("B(LU04)", ["0LU4/si", "8LU4/si"]), ("E(08L4)", ["08L4/t", "08U4/t"]),
    ("B(08L4)", ["08L4/ti", "08U4/ti"]), ("B(all)", ["08LU4/s", "08LU4/si"])]
A = {a[0]: a for a in atoms}
check(sorted(m for _, ms in CLASSES for m in ms) == sorted(A), "the 20 classes partition the 39 atoms")
check([len(ms) for _, ms in CLASSES] == [4,2,2,1,1,2,2,2,2,2,2,4,1,1,1,2,2,2,2,2], "multiplicity list 4,2,2,1,1,2,...,2")


RATIOS = [(11165,7548),(12201,7360),(12204,9853),(13348,3795),(13899,1180),(12703,2767),(11792,3255),(13000,12921),(12833,7177),(11423,713),(12255,3808),(13041,9680),(12600,6031),(13111,2369),(12959,2287),(11220,9499),(13063,9247),(11039,5400)]
for (mm, nn) in RATIOS:
    r0 = G(f"{mm}/{nn}")
    spec = {an: pari.subst(f, Rv, r0) for an, pn, f, D in atoms}
    def good(f, D, p):
        if pari.denominator(pari.content(f)) % p == 0: return False
        fp = f * pari.Mod(1, p)
        if pari.poldegree(fp, X) < D - 1: return False
        return pari.poldegree(pari.gcd(fp, pari.deriv(fp, X)), X) == 0
    primes = [int(p) for p in pari.primes(80)[1:] if nn % int(p) != 0]
    fro = {}
    for p in primes:
        for an, pn, f, D in atoms:
            if gen[an] == 2 and good(spec[an], D, p): fro[(an, p)] = pari.hyperellcharpoly(spec[an] * pari.Mod(1, p))
    Er0 = {cn: pari.ellinit(pari.ellfromeqn(G("y")**2 - spec[ms[0]])) for cn, ms in CLASSES if gen[ms[0]] == 1}
    cond = {cn: pari.ellglobalred(e)[0] for cn, e in Er0.items()}
    sep = True
    for a, b in itertools.combinations(Er0, 2):
        if cond[a] == cond[b] and not any(pari.ellap(Er0[a], p) != pari.ellap(Er0[b], p) for p in pari.primes(300)[1:] if cond[a] % int(p) != 0):
            sep = False
    g2 = [cn for cn, ms in CLASSES if gen[ms[0]] == 2]
    irr = all(any((dict(CLASSES)[cn][0], p) in fro and pari.polisirreducible(fro[(dict(CLASSES)[cn][0], p)]) for p in primes) for cn in g2)
    pw = all(any((dict(CLASSES)[a][0], p) in fro and (dict(CLASSES)[b][0], p) in fro and fro[(dict(CLASSES)[a][0], p)] != fro[(dict(CLASSES)[b][0], p)] for p in primes) for a, b in itertools.combinations(g2, 2))
    check(sep and irr and pw, f"ratio {mm}:{nn}: 16 elliptic classes pairwise non-isogenous over Q (conductor or a_p), 4 genus-2 classes simple (irreducible charpoly at some p<80) and pairwise distinct")
print("\n" + ("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED"))
sys.exit(0 if ok else 1)
