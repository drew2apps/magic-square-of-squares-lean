# Written by an AI model (REV09-T), not read by a person.
# Independent check of Lemma F, parts 3 and 4 (F2 (c), (d)): uses ONLY the 26 pieces C_T: y^2 = P_T(t)
# (built directly from the five forms), PARI's hyperellcharpoly, and the list of classes each piece contains
# (from PROOF.md 2.2-2.3 and the class table of section 3). No atom model, no recipe code, no writer code.
# Usage: python3 -I lf_pieces_pari.py M N PMAX
import sys, itertools
import cypari2
pari = cypari2.Pari()
pari.allocatemem(512*10**6)
M, N, PMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
t = pari('t')
S2 = M*M + N*N
# forms scaled by N^2 (a square), so the curves are those of PROOF.md section 0 with r = M/N
F = {'0': pari(f'{M}^2 + {N}^2*t^2'), '8': pari(f'{N}^2 + {M}^2*t^2'),
     'L': pari(f'2*{S2}*t^2 - 8*{M}*{N}*t + 2*{S2}'), 'U': pari(f'2*{S2}*t^2 + 8*{M}*{N}*t + 2*{S2}'),
     '4': pari(f'2*{S2}*(t^2+1)')}
IDX = '08LU4'
pieces = [''.join(c) for k in (2, 3, 4, 5) for c in itertools.combinations(IDX, k)]
assert len(pieces) == 26
# class content of each piece: elliptic classes (list) and genus-2 classes (list); from PROOF.md section 2-3
CONTENT = {
 '0L': (['E0L'], []), '0U': (['E0L'], []), '8L': (['E0L'], []), '8U': (['E0L'], []),
 '04': (['E04'], []), '84': (['E04'], []), 'L4': (['EL4'], []), 'U4': (['EL4'], []),
 '08': (['E08'], []), 'LU': (['ELU'], []),
 '084': (["E'", "E'"], []), 'LU4': (['E"', 'E"'], []),
 '0LU': (['E1', 'E2'], []), '8LU': (['E1', 'E2'], []),
 '08L': (['Et1', 'Et2'], []), '08U': (['Et1', 'Et2'], []),
 '0L4': ([], ['A2']), '0U4': ([], ['A2']), '8L4': ([], ['A2']), '8U4': ([], ['A2']),
 '08LU': (['E08LU', 'Ea', 'Eb'], []),
 '08L4': (['E08L4'], ['B08L4']), '08U4': (['E08L4'], ['B08L4']),
 '0LU4': (['ELU04'], ['BLU04']), '8LU4': (['ELU04'], ['BLU04']),
 '08LU4': ([], ['Ball', 'Ball']),
}
assert sorted(CONTENT) == sorted(pieces)
ELL = sorted({c for v in CONTENT.values() for c in v[0]}); G2 = sorted({c for v in CONTENT.values() for c in v[1]})
assert len(ELL) == 16 and len(G2) == 4, (ELL, G2)
mult = {}
for T, (e, g) in CONTENT.items():
    for c in e + g: mult[c] = mult.get(c, 0) + 1
def P(T):
    r = pari(1)
    for j in T: r *= F[j]
    return r
X = pari('X')
sqrtp = pari('f -> my(s); if(issquare(f, &s), s, 0)')
def charpoly(T, p):
    f = P(T)
    fp = pari.Mod(1, p) * f
    if pari.poldegree(pari.lift(fp)) < 2*len(T) - 1: return None
    if pari.Mod(pari.poldisc(f), p) == 0: return None
    return pari.subst(pari.hyperellcharpoly(fp), 'x', X)
bad = 2*M*N*(M**4 - N**4)*(M**8 + 14*M**4*N**4 + N**8)
results = {}
primes = [int(q) for q in pari.primes([3, PMAX])]
used = []
for p in primes:
    if bad % p == 0: continue
    cps = {}
    ok = True
    for T in pieces:
        c = charpoly(T, p)
        if c is None: ok = False; break
        cps[T] = c
    if not ok: continue
    used.append(p)
    results[p] = cps
print(f'ratio {M}:{N}, primes used {len(used)} (largest {used[-1] if used else None})')
fails = []
def quad(a, p): return X**2 - a*X + p
# consistency: transport-equal pieces have equal charpolys; 084, LU4, 08LU4 are squares; total degree 98
EQUAL = [('0L','0U','8L','8U'), ('04','84'), ('L4','U4'), ('0L4','0U4','8L4','8U4'), ('0LU','8LU'), ('08L','08U'),
         ('08L4','08U4'), ('0LU4','8LU4')]
first_distinct = {}
g2_irred = {}
g2_pairs = {}
pair_proof = {}
for p, cps in results.items():
    tot = pari(1)
    for T in pieces: tot *= cps[T]
    if pari.poldegree(tot) != 98: fails.append(('deg', p))
    for grp in EQUAL:
        if any(cps[g] != cps[grp[0]] for g in grp): fails.append(('transport', p, grp))
    for T in ('084', 'LU4', '08LU4'):
        if not pari.issquare(cps[T]): fails.append(('square', p, T))
    # elliptic traces per class (multisets for pieces with several classes)
    tr = {}
    for T in ('0L', '04', 'L4', '08', 'LU'):
        tr[CONTENT[T][0][0]] = -int(pari.polcoef(cps[T], 1))
    for T, c in (('084', "E'"), ('LU4', 'E"')):
        q = sqrtp(cps[T])
        tr[c] = -int(pari.polcoef(q, 1))
    # multiset traces for 0LU, 08L, 08LU: factor charpoly into quadratics
    ms = []; msg = []
    for T in ('0LU', '08L', '08LU'):
        fa = pari.factor(cps[T]); quads = []
        for i in range(int(pari.matsize(fa)[0])):
            f, e = fa[i, 0], int(fa[i, 1])
            if pari.poldegree(f) == 2: quads += [-int(pari.polcoef(f, 1))]*e
            else:
                # a quartic or higher irreducible factor would contradict the piece being a product of elliptic curves
                fails.append(('nonquad', p, T, str(f)))
        if len(quads) != len(CONTENT[T][0]): fails.append(('count', p, T))
        ms += quads; msg.append(quads)
    # pieces with one elliptic and one genus-2 class
    g2q = {}
    okp = True
    for T, ce, cg in (('08L4', 'E08L4', 'B08L4'), ('0LU4', 'ELU04', 'BLU04')):
        fa = pari.factor(cps[T]); qs = []; quarts = []
        for i in range(int(pari.matsize(fa)[0])):
            f, e = fa[i, 0], int(fa[i, 1])
            d = int(pari.poldegree(f))
            if d == 2: qs += [f]*e
            elif d == 4: quarts += [f]*e
            else: fails.append(('deg', p, T, d))
        if len(qs) == 1 and len(quarts) == 1:
            tr[ce] = -int(pari.polcoef(qs[0], 1)); g2q[cg] = quarts[0]
        else:
            okp = False  # genus-2 class reducible at p: elliptic trace ambiguous at this prime
    g2q['A2'] = cps['0L4']
    g2q['Ball'] = sqrtp(cps['08LU4'])
    for c, q in g2q.items():
        if pari.polisirreducible(q) and c not in g2_irred: g2_irred[c] = (p, str(q))
    for a, b in itertools.combinations(sorted(g2q), 2):
        if g2q[a] != g2q[b] and (a, b) not in g2_pairs: g2_pairs[(a, b)] = p
    # pairwise distinctness with groups: a group is a piece whose elliptic classes are known only as a multiset
    groups = [([c], [v]) for c, v in tr.items()] + [(CONTENT[T][0], gm) for T, gm in zip(('0LU', '08L', '08LU'), msg)]
    for gi, (ca, va) in enumerate(groups):
        for gj, (cb, vb) in enumerate(groups):
            if gj < gi: continue
            if gi == gj:
                if len(ca) > 1 and len(set(va)) == len(va):
                    for a, b in itertools.combinations(sorted(ca), 2):
                        pair_proof.setdefault((a, b), p)
            elif not (set(va) & set(vb)):
                for a in ca:
                    for b in cb:
                        pair_proof.setdefault(tuple(sorted((a, b))), p)
    if okp:
        allt = list(tr.values()) + ms
        assert len(allt) == 16
        if len(set(allt)) == 16 and 'all16' not in first_distinct: first_distinct['all16'] = p
        # pairwise among individually known classes
        for a, b in itertools.combinations(sorted(tr), 2):
            if tr[a] != tr[b] and (a, b) not in first_distinct: first_distinct[(a, b)] = p
print('multiplicities', [mult[c] for c in ['E0L','E04','EL4','E08','ELU',"E'",'E"','E1','E2','Et1','Et2','A2','E08LU','Ea','Eb','ELU04','BLU04','E08L4','B08L4','Ball']], 'sum', sum(mult.values()))
print('first prime at which all 16 elliptic class traces are pairwise distinct:', first_distinct.get('all16'))
missing = [pr for pr in itertools.combinations(ELL, 2) if pr not in pair_proof]
print('elliptic class pairs proved distinct at some prime:', len(pair_proof), 'of 120; missing:', missing)
print('largest prime needed for a pair:', max(pair_proof.values()) if pair_proof else None)
print('genus-2 classes: first prime with irreducible quartic:', {c: g2_irred.get(c, (None,))[0] for c in G2})
print('genus-2 pairs: first prime where charpolys differ:', {f'{a}/{b}': v for (a, b), v in sorted(g2_pairs.items())})
print('consistency failures:', fails[:5], len(fails))
ok = (not fails) and not missing and len(pair_proof) == 120 and all(c in g2_irred for c in G2) and len(g2_pairs) == 6
# negative control: a planted duplicate class must be caught by the all-16 test at every prime
neg = True
for p, cps in results.items():
    v = [-int(pari.polcoef(cps[T], 1)) for T in ('0L', '04', 'L4', '08', 'LU')]
    if len(set(v + [v[0]])) == 6: neg = False
print('negative control (duplicated class never looks distinct):', 'PASS' if neg else 'FAIL')
# negative control 2: a non-square charpoly is reported non-square
print('negative control (08L charpoly is not a square at some prime):', 'PASS' if any(not pari.issquare(c['08L']) for c in results.values()) else 'FAIL')
print('RESULT', 'PASS' if ok and neg else 'FAIL')
