# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Which genus-1 pieces of the degenerate class cover have Jacobian isomorphic (over Q(i)) to M4a, M6, M4c, M4e, M4b?
# Pieces: y^2 = prod_{f in S} f(X)/f(1), S a subset of size 3 or 4 of {X, L1..L4, L1b..L4b} (|S| = 3: branched at oo).
# Step 1 numerically exact at two fibres (j-invariants in Q(i)); step 2 exact over Q(i)(r, s) for the matches.
# Also the action of complex conjugation c on pieces: L_k <-> L_kb, X -> 1/X, so S = (e, S_L) -> (e + |S_L| mod 2, bar S_L).
import sympy as sp, pickle, itertools
r, s, X = sp.symbols('r s X'); I = sp.I
d = pickle.load(open('rp_link.pkl', 'rb')); L = dict(d['L']); L['X'] = X
names = ['X', '1', '2', '3', '4', '1b', '2b', '3b', '4b']
def IJ(q):
    c0, c1, c2, c3, c4 = [sp.expand(q).coeff(X, 4-i) for i in range(5)]
    return (sp.expand(12*c0*c4 - 3*c1*c3 + c2**2), sp.expand(72*c0*c2*c4 + 9*c1*c2*c3 - 27*c0*c3**2 - 27*c4*c1**2 - 2*c2**3))
def jinv(q):
    Iq, Jq = IJ(q); A = -27*Iq; B = -27*Jq
    return sp.nsimplify(sp.simplify(1728*4*A**3/(4*A**3 + 27*B**2)))
targets = {'M4a': ['1', '2', '3', '4'], 'M6': ['1', '2', '3', '3b'], 'M4c': ['1', '1b', '3', '4b'], 'M4e': ['1', '2b', '3', '4b'], 'M4b': ['1', '1b', '3', '3b']}
def conjS(S):
    SL = [k for k in S if k != 'X']; e = (1 if 'X' in S else 0) + len(SL)
    SLb = [k[:-1] if k.endswith('b') else k + 'b' for k in SL]
    return tuple(sorted((['X'] if e % 2 else []) + SLb))
found = {}
for tau in [(2, 1), (3, 2), (5, 2)]:
    sub = {r: tau[0], s: tau[1]}
    Ls = {k: sp.expand(v.subs(sub)) for k, v in L.items()}
    jt = {nm: jinv(sp.expand(sp.prod([Ls[k] for k in S]))) for nm, S in targets.items()}
    for n in (3, 4):
        for S in itertools.combinations(names, n):
            q = sp.expand(sp.prod([Ls[k] for k in S]))
            if sp.degree(q, X) < 3: continue
            j = jinv(q)
            for nm, jj in jt.items():
                if sp.simplify(j - jj) == 0: found.setdefault(nm, {}).setdefault(tuple(sorted(S)), 0); found[nm][tuple(sorted(S))] += 1
for nm, D in found.items():
    full = [S for S, c in D.items() if c == 3]
    print(nm, 'pieces with equal j on all three fibres:', full)
    print('   conjugation orbits:', sorted(set(tuple(sorted([S, conjS(S)])) for S in full)))
pickle.dump(found, open('rp_census.pkl', 'wb'))
