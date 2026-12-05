# Written by an AI model (ms), not read by a person.
# Round 10, item 2 (Lemma F): the "atoms" of J(C(m:n)) -- the 26 hyperelliptic pieces C_T : y^2 = prod_{j in T} F_j(t),
# split further by the involutions induced by sigma: t -> -t (pieces with prod F_j even in t: y^2 = g(x), y^2 = x g(x),
# x = t^2) and tau: t -> 1/t (palindromic pieces; after s = (t - 1)/(t + 1), i.e. t = (1 + s)/(1 - s), the form is even
# in s).  For each atom: Frobenius polynomial at good primes (PARI hyperellcharpoly).  Checks:
#   (a) for every piece, P_{C_T} = product of its atoms' polynomials (the splitting is right);
#   (b) atoms in one H-orbit class have equal polynomials (they are Q-isomorphic);
#   (c) for every class X: v_p(X) = max k with P_X^k | P_J at p; upper bound mu(X) <= min_p v_p(X); lower bound = orbit count;
#   (d) classes pairwise distinct at some p; genus-2 classes irreducible at some p (simple).
# usage: python3 atoms.py m n [pmax]
import sys, itertools, cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
m, n = int(sys.argv[1]), int(sys.argv[2]); pmax = int(sys.argv[3]) if len(sys.argv) > 3 else 400
t, x, s = pari('t'), pari('x'), pari('s')
S = m * m + n * n
F = {'0': m**2 + n**2 * t**2, '8': n**2 + m**2 * t**2,
     'L': (m + n)**2 * (t - 1)**2 + (m - n)**2 * (t + 1)**2,
     'U': (m - n)**2 * (t - 1)**2 + (m + n)**2 * (t + 1)**2, '4': 2 * S * (t**2 + 1)}
keys = ['0', '8', 'L', 'U', '4']

def even_split(f, var):
    """f even in var: f = g(var^2); returns g in x."""
    g = pari.substpol(f, var**2, x)
    assert pari.subst(g, x, var**2) == f
    return g

def mobius_even(f, d):
    """f palindromic of formal degree d in t: (1-s)^d f((1+s)/(1-s)) is even in s; return it."""
    ft = pari.subst(f, t, (1 + s) / (1 - s)) * (1 - s)**d
    ft = pari.simplify(ft)
    assert pari.subst(ft, s, -s) == ft, "not even after Mobius"
    return ft

def atoms_of(T):
    f = pari(1)
    for j in T: f *= F[j]
    d = 2 * len(T)
    sig = (('L' in T) == ('U' in T)); tau = (('0' in T) == ('8' in T))
    if len(T) == 2:
        return f, [(''.join(T), pari.subst(f, t, x))]
    if sig:
        g = even_split(f, t)
        a1, a2 = (''.join(T) + '/s', g), (''.join(T) + '/si', x * g)
        if set(T) == set('08LU'):
            # x g(x) is a palindromic sextic form (roots at 0, oo); split it by x -> 1/x
            k = mobius_even(pari.subst(x * g, x, t), 6)   # formal degree 6
            kk = even_split(pari.subst(k, s, t), t)
            return f, [a1, (''.join(T) + '/si/t', kk), (''.join(T) + '/si/ti', x * kk)]
        return f, [a1, a2]
    if tau and len(T) >= 3:
        ft = mobius_even(f, d)
        g = even_split(pari.subst(ft, s, t), t)
        return f, [(''.join(T) + '/t', g), (''.join(T) + '/ti', x * g)]
    return f, [(''.join(T), pari.subst(f, t, x))]

pieces = []
for r in range(2, 6):
    for T in itertools.combinations(keys, r):
        f, ats = atoms_of(T)
        pieces.append((''.join(T), pari.subst(f, t, x), ats))

# orbit classes (H = <sigma, tau> acting on the indices and on the atoms), as in LEMMA_F_NOTE.md
CLASSES = {
  'E_0L': ['0L', '0U', '8L', '8U'], 'E_04': ['04', '84'], 'E_L4': ['L4', 'U4'], 'E_08': ['08'], 'E_LU': ['LU'],
  "E'(084)": ['084/s', '084/si'], "E''(LU4)": ['LU4/s', 'LU4/si'],
  'E1(0LU)': ['0LU/s', '8LU/si'], 'E2(0LU)': ['0LU/si', '8LU/s'],
  'Et1(08L)': ['08L/t', '08U/ti'], 'Et2(08L)': ['08L/ti', '08U/t'],   # sigma conjugates tau-bar to tau-bar*iota (odd degree 3)
  'A2(0L4)': ['0L4', '0U4', '8L4', '8U4'],
  'E(08LU)': ['08LU/s'], 'Ea(08LU)': ['08LU/si/t'], 'Eb(08LU)': ['08LU/si/ti'],
  'E(0LU4)': ['0LU4/s', '8LU4/s'], 'B(0LU4)': ['0LU4/si', '8LU4/si'],
  'E(08L4)': ['08L4/t', '08U4/t'], 'B(08L4)': ['08L4/ti', '08U4/ti'],
  'B5': ['08LU4/s', '08LU4/si'],
}
allatoms = {a: g for _, _, ats in pieces for a, g in ats}
# sanity: every atom in exactly one class; genera
listed = [a for v in CLASSES.values() for a in v]
assert sorted(listed) == sorted(allatoms), (set(allatoms) ^ set(listed))
def genus(g): return (int(pari.poldegree(g)) - 1) // 2
gtot = sum(genus(g) for g in allatoms.values())
print("ratio", (m, n), "atoms", len(allatoms), "sum of genera", gtot, flush=True)
assert gtot == 49

def good(p):
    for _, fx, ats in pieces:
        if pari.poldisc(fx) % p == 0 or pari.pollead(fx) % p == 0: return False
        for _, g in ats:
            if pari.poldisc(g) % p == 0 or pari.pollead(g) % p == 0: return False
    return True

P_cls_ok = {c: True for c in CLASSES}
ub = {c: 99 for c in CLASSES}
distinct = {}
irred = {c: False for c in CLASSES}
primes = [int(p) for p in pari.primes([3, pmax])]
used = 0
for p in primes:
    if not good(p): continue
    used += 1
    cp = {a: pari.hyperellcharpoly(pari.Mod(1, p) * g) for a, g in allatoms.items()}
    # (a) piece = product of atoms
    PJ = pari(1)
    for name, fx, ats in pieces:
        Pp = pari.hyperellcharpoly(pari.Mod(1, p) * fx)
        prod = pari(1)
        for a, _ in ats: prod *= cp[a]
        assert Pp == prod, ("splitting wrong", name, p)
        PJ *= Pp
    # (b) class members equal; (c) valuations
    for c, mem in CLASSES.items():
        P0 = cp[mem[0]]
        if any(cp[a] != P0 for a in mem): P_cls_ok[c] = False
        k, Q = 0, PJ
        while True:
            qq, rr = pari.divrem(Q, P0)
            if rr != 0: break
            k += 1; Q = qq
        ub[c] = min(ub[c], k)
        if len(pari.factor(P0)[0]) == 1 and pari.factor(P0)[1][0] == 1: irred[c] = True
    for c1, c2 in itertools.combinations(CLASSES, 2):
        if cp[CLASSES[c1][0]] != cp[CLASSES[c2][0]]: distinct[(c1, c2)] = True
    if used >= 40: break
print("good primes used:", used, "(largest", p, ")")
print("%-10s %5s %6s %6s %8s %s" % ("class", "genus", "lower", "upper", "members=", "simple(irreducible P at some p)"))
for c, mem in CLASSES.items():
    gg = genus(allatoms[mem[0]])
    print("%-10s %5d %6d %6d %8s %s" % (c, gg, len(mem), ub[c], P_cls_ok[c], irred[c] if gg == 2 else '-'))
nd = [(a, b) for a, b in itertools.combinations(CLASSES, 2) if (a, b) not in distinct]
print("class pairs never distinguished:", nd)
# Criterion (sharper than min_p v_p, which can stay high through coincidences in different atoms at different primes):
# J ~ prod(atoms) over Q; a genus-2 atom with an irreducible P_p is simple over F_p, hence over Q; two atoms are
# Q-isogenous only if their P_p agree at every p.  So if all genus-2 classes are simple and no two classes agree at
# every tested p, the isotypic multiplicity of each class equals its number of atoms (Poincare reducibility).
ok = all(P_cls_ok.values()) and not nd and all(irred[c] for c in CLASSES if genus(allatoms[CLASSES[c][0]]) == 2)
print("min_p v_p equals the atom count for every class:", all(ub[c] == len(CLASSES[c]) for c in CLASSES))
print("EXACT decomposition at this ratio (multiplicities = atom counts):", ok)
