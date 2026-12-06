"""Written by an AI model, not read by a person.

The enumeration behind Theorems LL-2 and LL-5 of LOCAL_LAW.md, and the same tables at 3 and 7.

For a prime p and a level N, every class of (m : n) in P^1(Z/p^N) is searched with ll_lib.joint: discs of (u : v) of
depth k <= N, the forms evaluated modulo p^k; a class of a form is used only when the lifting lemma decides it
(LL-A2 at 2: content 2^b with b + 3 <= k; LL-A5 at odd p: valuation < k).  For a label tuple the answer is
    pass       a disc on which the four classes are decided and equal to the labels: holds for EVERY coprime (m, n) in the
               class modulo p^N (and every unit multiple, the answer being closed under the unit of Z_p);
    fail       every disc is dropped because a decided class is wrong: holds for every (m, n) of the class;
    undecided  some disc of depth N is neither: the class of (m : n) must be refined.
Completeness: the discs of depth 1 cover P^1(Z_p) (charts (t, 1), t mod p, and (1, t), p | t), a disc is replaced by
its p sub-discs, and it is dropped only by a decided class; so "fail" is a proof for the class, and "pass" also.

Printed: p = 2: all 24 classes modulo 16 are decided for every label tuple (Theorem LL-2G) and tau+, tau- pass exactly
when 4 | m.  p = 5: levels 1 to 5 for the common label of tau+ and tau-; at level 5 nothing is undecided and the
passing classes are those with 25 | m^2 + n^2.  p = 3 and p = 7: the same search for tau+ and tau-, levels 1 to 6.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_enum.py"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ll_lib as LL
print('# Written by an AI model, not read by a person. Output of ll_enum.py.')

ok = True
# ---------------- p = 2 ----------------
print('p = 2, level 4 (modulo 16): classes of (m : n), all label tuples')
cl = LL.p1_classes(2, 4); und = 0; tab = {}
for m, n in cl:
    sure, maybe = LL.joint(2, m, n, 4); und += bool(maybe); tab[(m, n)] = sure
print('  classes: %d; with an undecided disc: %d; distinct allowed sets: %d' % (len(cl), und, len(set(frozenset(s) for s in tab.values()))))
ok &= und == 0
for name, t in LL.TAU.items():
    lab = LL.tuple_label(t, 2); ps = sorted(c for c in cl if lab in tab[c]); law = sorted(c for c in cl if c[0] % 4 == 0 and c[1] % 2 == 1)
    print('  %s label %s: passes on %d classes: %s' % (name, lab, len(ps), ' '.join('%d:%d' % c for c in ps)))
    print('     equal to the classes with 4 | m: %s' % (ps == law)); ok &= ps == law
for N in (1, 2, 3):
    c = LL.p1_classes(2, N); u = sum(bool(LL.joint(2, m, n, N)[1]) for m, n in c)
    print('  level %d: %d classes, %d with an undecided disc' % (N, len(c), u))
print('  allowed sets modulo 16 (labels as tuples of 1, 2, 3, 6; one tuple per orbit of the unit 3), by class:')
NAME2 = {0: 1, 1: 2, 2: 3, 3: 6}
groups = {}
for c in cl: groups.setdefault(frozenset(tab[c]), []).append(c)
for s, cs in sorted(groups.items(), key=lambda kv: kv[1]):
    reps = sorted(set(min(t, LL.unit_orbit(t, 2)) for t in s))
    print('    %s: %d orbits: %s' % (' '.join('%d:%d' % c for c in cs), len(reps), ' '.join('(' + ','.join(str(NAME2[l]) for l in t) + ')' for t in reps) or 'none'))

# ---------------- p = 5 ----------------
l5 = set(LL.tuple_label(t, 5) for t in LL.TAU.values())
print('p = 5: labels of tau+ and tau-: %s (the same label: %s)' % (sorted(l5), len(l5) == 1)); ok &= len(l5) == 1
lab = next(iter(l5)); target = {lab, LL.unit_orbit(lab, 5)}
for N in range(1, 6):
    cl = LL.p1_classes(5, N); P = []; U = []; F = 0
    for m, n in cl:
        sure, maybe = LL.joint(5, m, n, N, target)
        if sure: P.append((m, n))
        elif maybe: U.append((m, n))
        else: F += 1
    law = [c for c in cl if (c[0]**2 + c[1]**2) % 25 == 0] if N >= 2 else []
    print('  level %d: %d classes: pass %d, fail %d, undecided %d; classes with 25 | m^2+n^2: %d; every pass among them: %s; every undecided among them: %s'
          % (N, len(cl), len(P), F, len(U), len(law), set(P) <= set(law) if N >= 2 else 'n/a', set(U) <= set(law) if N >= 2 else 'n/a'))
    if N <= 2: print('     undecided: %s' % ' '.join('%d:%d' % c for c in U))
    if N == 5: ok &= not U and sorted(P) == sorted(law)
    if N >= 2: ok &= set(P) <= set(law) and set(U) <= set(law)

# ---------------- p = 3, 7 ----------------
for p, top in ((3, 6), (7, 4)):
    for name, t in LL.TAU.items():
        lab = LL.tuple_label(t, p); target = {lab, LL.unit_orbit(lab, p)}
        print('p = %d, %s label %s' % (p, name, lab))
        for N in range(1, top + 1):
            cl = LL.p1_classes(p, N); P = []; U = []
            for m, n in cl:
                sure, maybe = LL.joint(p, m, n, N, target)
                if sure: P.append((m, n))
                elif maybe: U.append((m, n))
            print('  level %d: %d classes: pass %d, fail %d, undecided %d%s' % (N, len(cl), len(P), len(cl) - len(P) - len(U), len(U),
                  ('; pass: ' + ' '.join('%d:%d' % c for c in P) + '; undecided: ' + ' '.join('%d:%d' % c for c in U)) if len(P) + len(U) <= 16 else ''))
print('# matches' if ok else '# DIFFERS')
