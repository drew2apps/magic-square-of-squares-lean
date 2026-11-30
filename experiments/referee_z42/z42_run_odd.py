"""z42: LL-5, LL-3, LL-7, LL-T at 3, 5, 7 by own enumeration (z42_enum_odd).  Written by an AI model (z42), not read
by a person.  Experiment."""
import sys, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z42_enum_odd as E

TAUS = [(2, 1, 1, 7), (2, 1, 14, 2)]
OK = [True]
# LOCAL_LAW section 6, one tuple per unit orbit; keys: the class of (m : n) modulo p^kmod, as E.classkey
def exp5(k):
    t, r = k
    if r == 0: return [('1','1','1','1'), ('1','1','r','r'), ('1','r','1','1'), ('1','r','r','r')]
    if t == 's' or r % 5 == 0: return [('1','r','1','1'), ('1','r','r','r')]
    if r in (1, 24): return [('1','1','1','1'), ('1','1','1','r'), ('1','1','r','1'), ('1','1','r','r')]
    if r % 5 in (1, 4): return [('1','1','1','r'), ('1','1','r','1')]
    if r in (7, 18): return [('1','r','1','r'), ('1','r','r','1')]
    return []
def exp7(k):
    t, r = k
    if t == 's' or r == 0: return [('1','1','1','1'), ('1','p','1','1'), ('p','1','1','1')]
    if r in (1, 6): return [('1','1','1','1'), ('1','1','1','p'), ('1','1','p','1')]
    return []
EXP = {5: exp5, 7: exp7, 3: lambda k: [('1','1','1','1')]}

def summarise(p, N, res, rule, kmod):
    tl = [tuple(E.lab_of(p, d) for d in t) for t in TAUS]
    und = sum(1 for r in res.values() if any(s == '?' for s in r.values()))
    mism = 0; by = {}
    for (m0, n0), r in res.items():
        for t in tl:
            want = 'pass' if rule(m0, n0) else 'fail'
            if r[t] != want: mism += 1
        al = frozenset(T for T, s in r.items() if s == 'pass')
        by.setdefault(E.classkey(p, kmod, m0, n0), set()).add(al)
    nonuni = [k for k, s in by.items() if len(s) > 1]
    globals()['_last'] = (und, mism, not nonuni)
    print('p = %d, N = %d: %d classes; classes with an undecided tuple: %d; tau+/tau- against the rule: %d mismatches; '
          'allowed set a function of the class mod %d^%d: %s (%d classes there)' % (p, N, len(res), und, mism, p, kmod, not nonuni, len(by)))
    return by

def show(p, by):
    names = {0: '1', 1: 'r', 2: 'p', 3: 'pr'} if p % 4 == 1 else {0: '1', 2: 'p'}
    und, mism, uni = _last; good = und == 0 and mism == 0 and uni
    for k, s in by.items():
        (al,) = s
        orb = sorted({min(T, tuple(l ^ 1 for l in T)) if p % 4 == 1 else T for T in al})
        good &= sorted(tuple(names[l] for l in T) for T in orb) == sorted(EXP[p](k))
    print('  p = %d: every class decided, rule and table of LOCAL_LAW section 6 confirmed: %s' % (p, good)); OK[0] &= good
    groups = {}
    for k, s in by.items():
        (al,) = s
        groups.setdefault(al, []).append(k)
    for al, ks in sorted(groups.items(), key=lambda x: sorted(x[1])):
        # one tuple per unit orbit (p = 1 mod 4: T ~ T xor 1)
        orb = sorted({min(T, tuple(l ^ 1 for l in T)) if p % 4 == 1 else T for T in al})
        print('   %d classes, e.g. %s: %s' % (len(ks), sorted(ks)[:4], [tuple(names[l] for l in T) for T in orb]))

if __name__ == '__main__':
    t0 = time.time()
    # p = 5: reduced discs with unit closure at N = 1..5; full discs at N = 2, 3 as a check of the reduction
    r25 = lambda m, n: (m * m + n * n) % 25 == 0
    for N in (2, 3):
        a = E.run(5, N, full=True); b = E.run(5, N, full=False)
        print('p = 5, N = %d: full (u, v) enumeration and reduced + unit closure agree on all %d classes and all 256 tuples: %s'
              % (N, len(a), a == b))
    for N in (1, 2, 3, 4):
        res = E.run(5, N, full=False); summarise(5, N, res, r25, min(N, 2))
    res5 = E.run(5, 5, full=False); by = summarise(5, 5, res5, r25, 2); show(5, by)
    # p = 3
    for N, full in ((1, True), (2, True), (3, True), (4, False)):
        res = E.run(3, N, full=full); by = summarise(3, N, res, lambda m, n: True, 0)
    show(3, by)
    # p = 7
    r7 = lambda m, n: (m * m - n * n) % 7 == 0
    for N, full in ((1, True), (2, True), (3, False)):
        res = E.run(7, N, full=full); by = summarise(7, N, res, r7, 1)
    show(7, by)
    print('time %.0f s' % (time.time() - t0), file=sys.stderr)
    print('# matches' if OK[0] else '# DIFFERS'); sys.exit(0 if OK[0] else 1)
