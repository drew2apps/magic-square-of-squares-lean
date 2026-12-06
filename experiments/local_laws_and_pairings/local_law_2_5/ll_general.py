"""Written by an AI model, not read by a person.

Do laws of the kind of LL-2, LL-5 hold for every tuple the census meets?  (LOCAL_LAW.md, section 6.)

G1.  For p = 2, 3, 5, 7 and a level N (4, 2, 5, 2): for every class of (m : n) modulo p^N the three-valued search
     ll_lib.joint for ALL label tuples.  A label orbit (tuple of labels up to the unit of Z_p) is "uniform at level N" when
     no class leaves it undecided; then its passing set is a union of classes modulo p^N, proved by the enumeration.
G2.  The residual tuples of experiments/local_laws_and_pairings/explore4/out_997.jsonl, out_15000_0.jsonl, out_15000_1.jsonl
     (tuples left by every bad prime, as stored there): their labels at 2, 3, 5, 7; for each distinct label orbit the
     number of passing / failing / undecided classes, the smallest modulus p^k on which the decided answer is constant;
     and the consistency check: the label of every stored tuple lies in ll_lib.exact_allowed(p, m, n).
G3.  Near the degenerate points x0 = 0, infinity, 1, -1 (and +-i when p = 1 mod 4) of (m : n): ratios with local
     parameter p^a w (m/n, n/m, (m -+ n)/n, (m -+ i n)/n), a = 1..6, w a unit of either quadratic character, 5 random
     completions each (fixed seed).  Tested: the exact allowed set depends only on (x0, a, chi(w)); and how it depends
     on a.  Primes 3, 5, 7, 13, 17.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_general.py"""
import sys, json, math, random, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parent.parent.parent
sys.path.insert(0, str(HERE))
import ll_lib as LL
print('# Written by an AI model, not read by a person. Output of ll_general.py.')

ok = True
LEVEL = {2: 4, 3: 2, 5: 5, 7: 2}
TAB = {}
print('G1. all label tuples, three-valued search')
for p, N in LEVEL.items():
    cl = LL.p1_classes(p, N); TAB[p] = {c: LL.joint(p, c[0], c[1], N) for c in cl}
    nl = LL.nlabels(p); orbits = sorted(set(min(t, LL.unit_orbit(t, p)) for t in __import__('itertools').product(range(nl), repeat=4)))
    undc = [c for c in cl if TAB[p][c][1]]
    res = collections.Counter(('inf' if c[1] % p == 0 else c[0] % p) for c in undc)
    never = sum(1 for o in orbits if not any(o in TAB[p][c][0] or o in TAB[p][c][1] for c in cl))
    unif = sum(1 for o in orbits if not any(o in TAB[p][c][1] for c in cl))
    print('  p = %d, level %d: %d classes, %d with some undecided label (by residue of m/n mod p: %s)' % (p, N, len(cl), len(undc), dict(sorted(res.items(), key=str))))
    print('     label orbits: %d; never allowed on any class: %d; uniform at this level (no class undecided): %d; distinct decided sets: %d'
          % (len(orbits), never, unif, len(set(frozenset(TAB[p][c][0]) for c in cl))))

def ckey(c, p, N, k):
    if k == 0: return ('a', 'any')
    M = p**k
    return ('a', (c[0]*pow(c[1], -1, p**N)) % M) if c[1] % p else ('b', (c[1]*pow(c[0], -1, p**N)) % M)
def min_modulus(p, N, P, U):
    """Smallest k such that the classes outside U have an answer that depends only on (m : n) modulo p^k."""
    for k in range(0, N + 1):
        seen = {}; good = True
        for c in TAB[p]:
            if c in U: continue
            if seen.setdefault(ckey(c, p, N, k), c in P) != (c in P): good = False; break
        if good: return k
    return None
SYM = {2: {0: '1', 1: '2', 2: '3', 3: '6'}}
def show(t, p):
    if p == 2: return '(' + ','.join(SYM[2][l] for l in t) + ')'
    if p % 4 == 1: return '(' + ','.join(('p' if l & 1 else '') + ('r' if l & 2 else '') or '1' for l in t) + ')'
    return '(' + ','.join('p' if l else '1' for l in t) + ')'
print('G1b. the whole table: smallest k with the allowed set a function of (m : n) modulo p^k, and the sets (one tuple per unit orbit;')
print('     1 = square unit, r = non-square unit, p = the prime; at 2 the classes 1, 2, 3, 6)')
for p, N in LEVEL.items():
    full = all(not TAB[p][c][1] for c in TAB[p])
    kk = next(k for k in range(N + 1) if all(len(set(frozenset(TAB[p][c][0]) for c in TAB[p] if ckey(c, p, N, k) == key)) == 1 for key in set(ckey(c, p, N, k) for c in TAB[p])))
    print('  p = %d: every class decided at level %d: %s; the allowed set depends only on (m : n) modulo %d^%d' % (p, N, full, p, kk))
    ok &= full
    groups = {}
    for c in TAB[p]: groups.setdefault(frozenset(TAB[p][c][0]), set()).add(ckey(c, p, N, kk))
    for s_, keys in sorted(groups.items(), key=lambda kv: sorted(kv[1], key=str)):
        reps = sorted(set(min(t, LL.unit_orbit(t, p)) for t in s_))
        ks = sorted(keys, key=str)
        print('     m/n = %s%s (mod %d^%d): %s' % (','.join(str(x[1]) for x in ks if x[0] == 'a'), ''.join('; n/m = ' + ','.join(str(x[1]) for x in ks if x[0] == 'b') if any(x[0] == 'b' for x in ks) else ''), p, kk, ' '.join(show(t, p) for t in reps) or 'none'))

print('G2. residual tuples stored in explore4')
recs = []
for name in ('out_997.jsonl', 'out_15000_0.jsonl', 'out_15000_1.jsonl'):
    for line in open(REPO / 'experiments' / 'local_laws_and_pairings' / 'explore4' / name):
        if line.strip().startswith('{'):
            r = json.loads(line)
            for t in r['tuples']: recs.append((r['m'], r['n'], tuple(t[0])))
ratios = sorted(set((m, n) for m, n, t in recs)); recs = sorted(set(recs))
print('  %d distinct ratios, %d distinct (ratio, tuple) pairs, %d distinct tuples' % (len(ratios), len(recs), len(set(t for m, n, t in recs))))
EX = {}
for p in (2, 3, 5, 7):
    N = LEVEL[p]; byorb = collections.defaultdict(set); inside = 0
    for m, n, t in recs:
        lab = LL.tuple_label(t, p); o = min(lab, LL.unit_orbit(lab, p)); byorb[o].add((m, n, t))
        if (p, m, n) not in EX: EX[(p, m, n)] = LL.exact_allowed(p, m, n)
        inside += lab in EX[(p, m, n)]
    print('  p = %d: stored tuples whose label is in the exact allowed set of their ratio: %d of %d; distinct label orbits met: %d' % (p, inside, len(recs), len(byorb)))
    ok &= inside == len(recs)
    nun = 0
    for o, S in sorted(byorb.items(), key=lambda kv: -len(kv[1])):
        P = set(c for c in TAB[p] if o in TAB[p][c][0]); U = set(c for c in TAB[p] if o in TAB[p][c][1])
        k = min_modulus(p, N, P, U); nun += not U
        print('     label %s: %5d pairs at %4d ratios; classes mod %d^%d: pass %d, fail %d, undecided %d; decided answer constant modulo %d^%s%s'
              % (show(o, p), len(S), len(set((m, n) for m, n, t in S)), p, N, len(P), len(TAB[p]) - len(P) - len(U), len(U), p, k, '' if U else '  UNIFORM'))
    print('     uniform at level %d: %d of %d label orbits met' % (N, nun, len(byorb)))

print('G3. near the degenerate points: does the exact allowed set depend only on (x0, a, chi(w))?')
rnd = random.Random(7)
for p in (3, 5, 7, 13, 17):
    BIG = 14; M = p**BIG; pts = ['0', 'inf', '1', '-1'] + (['i', '-i'] if p % 4 == 1 else [])
    iota = LL.sqrt_m1(p, BIG) if p % 4 == 1 else None
    nonres = next(x for x in range(2, p) if LL.chi(x, p) == 1)
    groups = {}; bad = 0; cases = 0
    for x0 in pts:
        for a in range(1, 7):
            for ch in (0, 1):
                sets = []
                for rep in range(5):
                    while True:
                        w = rnd.randrange(1, M // p**a)
                        if w % p and LL.chi(w, p) == ch: break
                    while True:
                        n = rnd.randrange(1, p**3)
                        if n % p: break
                    q = p**a * w
                    if x0 == '0': m, n2 = q*n, n
                    elif x0 == 'inf': m, n2 = n, q*n
                    elif x0 == '1': m, n2 = n + q*n, n
                    elif x0 == '-1': m, n2 = -n + q*n, n
                    elif x0 == 'i': m, n2 = (iota*n + q*n) % M, n
                    else: m, n2 = (-iota*n + q*n) % M, n
                    if x0 in ('i', '-i'): assert LL.vp(m*m + n2*n2, p) == a
                    g = math.gcd(m, n2); m, n2 = m//g, n2//g
                    sets.append(frozenset(LL.exact_allowed(p, m, n2))); cases += 1
                bad += len(set(sets)) > 1; groups[(x0, a, ch)] = sets[0]
    ids = {}; 
    for s in groups.values(): ids.setdefault(s, len(ids))
    print('  p = %d: %d ratios in %d groups (x0, a, chi); groups with two different allowed sets: %d; distinct allowed sets: %d' % (p, cases, len(groups), bad, len(ids)))
    ok &= bad == 0
    for x0 in pts:
        row = ' '.join('a=%d:%s' % (a, '/'.join('%d(%d)' % (ids[groups[(x0, a, ch)]], len(groups[(x0, a, ch)])) for ch in (0, 1))) for a in range(1, 7))
        per = all(groups[(x0, a, ch)] == groups[(x0, a + 2, ch)] for a in range(2, 5) for ch in (0, 1))
        per1 = all(groups[(x0, a, ch)] == groups[(x0, a + 2, ch)] for a in range(1, 5) for ch in (0, 1))
        print('     x0 = %3s: set id (number of label tuples) for chi = 0/1: %s; period 2 in a from a = 2: %s; from a = 1: %s' % (x0, row, per, per1))
        ok &= per
print('# matches' if ok else '# DIFFERS')
