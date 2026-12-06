"""Written by an AI model, not read by a person.

G2B_coverage.py: which routes apply at which pairs.  Reads the data files of this folder (G2B_ranks_data/*.jsonl,
written by G2B_K.py and G2B_ranks.py) and of round 16 (M2_closure_r120.txt: the 25 pairs with r <= 120 that the 17
rank-0 routes leave; moonshot_m2_check/CK2_table.jsonl: PARI's rank bound and K for E_a at both ratios of every pair
with r <= 120).  Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_coverage.py > .../G2B_coverage.txt

A rank-one route is counted as APPLICABLE at a pair when: PARI's upper bound for the rank is 1; the torsion is the
expected one (V: Z/2 x Z/2; W: Z/4 x Z/2; B+, B-, D: Z/2); the candidate generator is not divisible by any prime
<= 19 modulo torsion (and the 2-part of the section is the expected one); the values of the 2-isogeny map are as
the statement needs (B: three non-squares; D: alpha(T1) a non-square); K below the threshold (V: 16, W: 5, B: 20,
D: 20).  FULL SATURATION IS NOT CERTIFIED by this rule (it is certified only where G2B_demo.py ran, for V).
For E_a (M2-U of round 16): rank bound 1 and K < 48 (square type) or K < 24 (twice-square type) in CK2_table.jsonl
(saturation tested there to 19).
The data files hold PARI's proved UPPER bounds only (no lower bounds: review, item 1).
No PARI call here; pure bookkeeping.  Deterministic.  A second.
"""
import re
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
R16 = HERE.parent / 'round16_moonshot'
THR = {'V': 16, 'W': 5, 'B+': 20, 'B-': 20, 'D': 20}
TORS = {'V': [2, 2], 'W': [4, 2], 'B+': [2], 'B-': [2], 'D': [2]}
ROUTES = ('V', 'W', 'B+', 'B-', 'D')


def applicable(name, A):
    if A.get('hi') != 1 or 'K' not in A:
        return False
    good = A['tors'] == TORS[name] and not A['div'] and A['K'] < THR[name]
    if name in ('B+', 'B-'):
        good = good and A['two'] == 1 and A['alpha'] == [False, False, False]
    elif name == 'D':
        good = good and A['two'] == 0 and A['alpha'] == [False, True, False]
    else:
        good = good and A['two'] == 0
    return good


def load(name):
    out = {}
    f = HERE / 'G2B_ranks_data' / name
    if f.exists():
        for line in f.read_text().splitlines():
            j = json.loads(line); out[(j['r'], j['s'])] = j
    return out


ea = {}
for line in (R16 / 'moonshot_m2_check' / 'CK2_table.jsonl').read_text().splitlines():
    j = json.loads(line)
    if j['hi'] == 1 and j['K'] < (48 if j['typ'] == 'sq' else 24):
        ea.setdefault((j['r'], j['s']), []).append('Ea(%s)' % j['typ'])
txt = (R16 / 'moonshot_m2_surfaces' / 'M2_closure_r120.txt').read_text()
line = [l for l in txt.splitlines() if 'least upper bound' in l][0]
left25 = sorted(set([(int(a), int(b)) for a, b in re.findall(r'\((\d+), (\d+), \d+\)', line)] + [(56, 5)]))
EA_R500 = {(56, 5), (236, 55), (236, 95), (269, 100), (297, 32), (379, 108), (484, 105), (496, 79)}   # MOONSHOT_M2.md, M2-20
twelve = [(56, 5), (236, 55), (236, 95), (269, 100), (297, 32), (321, 64), (329, 16), (349, 116), (379, 108), (407, 126), (484, 105), (496, 79)]
Kleft = load('K_left.jsonl'); Ksam = load('K_sample12.jsonl')
ranks = load('ranks_list.jsonl'); ranks.update(load('ranks_list4.jsonl'))
ok = True
print('Written by an AI model, not read by a person.')
print('## A. The 25 pairs with r <= 120 left by the 17 rank-0 routes (M2-9.6): rank-one routes applicable')
stats = {'ea': 0, 'new': 0, 'any': 0}
none25 = []
kr = {n_: [] for n_ in ROUTES}
for pr in left25:
    row = Kleft[pr]
    new = [n_ for n_ in ROUTES if applicable(n_, row[n_])]
    e = ea.get(pr, [])
    stats['ea'] += bool(e); stats['new'] += bool(new); stats['any'] += bool(e or new)
    if not (e or new):
        none25.append(pr)
    print('  %-10s E_a: %-18s new: %-22s %s' % (pr, ','.join(e) or '-', ','.join(new) or '-', '' if (e or new) else 'NO ROUTE'))
print('  M2-U on E_a applicable at %d of 25; a new route (V, W, B+, B-, D) at %d of 25; some rank-one route at %d of 25; none at %d: %s' % (
    stats['ea'], stats['new'], stats['any'], len(none25), none25))
eleven = [pr for pr in left25 if not ea.get(pr)]
print('  the 11 pairs without a route after round 16: %s' % eleven)
r11 = [pr for pr in eleven if any(applicable(n_, Kleft[pr][n_]) for n_ in ROUTES)]
print('  of these a new route applies at %d: %s; without a candidate route: %s' % (len(r11), r11, [pr for pr in eleven if pr not in r11]))
ok = ok and len(eleven) == 11
print('## B. The twelve pairs with r <= 500 at which all 17 root numbers are -1 (M2-9.4)')
left12 = []
for pr in twelve:
    row = Kleft[pr]
    new = [n_ for n_ in ROUTES if applicable(n_, row[n_])]
    e = pr in EA_R500
    if not (e or new):
        left12.append(pr)
    print('  %-11s E_a (M2-20): %-4s new: %-22s %s' % (pr, 'yes' if e else '-', ','.join(new) or '-', '' if (e or new) else 'NO ROUTE'))
four = [pr for pr in twelve if pr not in EA_R500]
print('  the 4 pairs without a route after round 16: %s; a new route applies at %s; without a candidate route: %s' % (four, [pr for pr in four if pr not in left12], left12))
print('## C. The pairs still without a rank-one route: root number w and PARI\'s proved upper bound hi for the rank of every elliptic class (names of G2B_ranks.py; mu_Q in brackets)')
print('   (PARI\'s lower bounds are not used: they depend on its random state.  "parity minimum" = the least rank compatible with the root number and the generic rank rho, where the sections are independent)')
MU = {'Mix': 4, 'V': 2, 'W': 2, 'EaS': 2, 'EaT': 2, 'BpT': 2, 'BmT': 2, 'BpS': 2, 'BmS': 2, 'D2S': 2, 'D2T': 2, 'E08': 1, 'ELU': 1, 'D1a': 1, 'D1b': 1, 'D1c': 1}
RHO = {'Mix': 3, 'V': 1, 'W': 1, 'EaS': 1, 'EaT': 1, 'BpT': 1, 'BmT': 1, 'BpS': 2, 'BmS': 2, 'D2S': 1}     # generic ranks (G2B_generic.txt; round 16)
for pr in none25 + left12:
    if pr in ranks:
        j = ranks[pr]
        print('  %-11s %s' % (pr, '  '.join('%s[%d]: w=%+d hi=%d' % (k, MU[k], j[k][0], j[k][1]) for k in MU if k in j)))
        proved = ['%s (rank <= %d < mu = %d)' % (k, j[k][1], MU[k]) for k in MU if k in j and j[k][1] < MU[k]]
        poss = []; dead = []
        for k in RHO:
            if k in j:
                pmin = RHO[k] if (-1) ** RHO[k] == j[k][0] else RHO[k] + 1
                (poss if pmin < MU[k] else dead).append('%s (parity minimum %d, hi = %d, mu = %d)' % (k, pmin, j[k][1], MU[k]))
        print('      rank < mu proved by the upper bound: %s;  rank < mu not excluded by parity (needs the rank to be at its parity minimum): %s;  excluded by parity: %d of %d classes with a known generic rank' % (
            proved or 'none', poss or 'none', len(dead), len(dead) + len(poss)))
print('## C2. Rank-0 curves outside the chain at the pairs of A and B that had no route after round 16 (upper bound 0)')
for pr in eleven + four:
    if pr in ranks:
        z = [k for k in MU if k in ranks[pr] and ranks[pr][k][1] == 0]
        if z:
            print('  %-11s rank 0: %s' % (pr, z))
print('## D. Frequencies on a sample: every 12th pair with r <= 120 (%d pairs done)' % len(Ksam))
N = len(Ksam)
if N:
    cnt = {n_: 0 for n_ in ROUTES}; rk1 = {n_: 0 for n_ in ROUTES}; anynew = 0; eacnt = 0; anyall = 0; both = 0
    Kr = {n_: [] for n_ in ROUTES}
    for pr, row in Ksam.items():
        new = [n_ for n_ in ROUTES if applicable(n_, row[n_])]
        for n_ in ROUTES:
            rk1[n_] += row[n_].get('hi') == 1
            if row[n_].get('hi') == 1 and 'K' in row[n_]:
                Kr[n_].append(row[n_]['K'])
        for n_ in new:
            cnt[n_] += 1
        e = bool(ea.get(pr))
        anynew += bool(new); eacnt += e; anyall += bool(new or e); both += bool(new) and e
    for n_ in ROUTES:
        print('  route %-2s: rank bound 1 at %d of %d; applicable at %d (%.1f %%); K in [%.2f, %.2f] (threshold %d)' % (
            n_, rk1[n_], N, cnt[n_], 100.0 * cnt[n_] / N, min(Kr[n_]) if Kr[n_] else 0, max(Kr[n_]) if Kr[n_] else 0, THR[n_]))
    print('  E_a (M2-U) applicable at %d (%.1f %%); some new route at %d (%.1f %%); both at %d (independent: %.1f expected); some rank-one route at %d (%.1f %%); none at %d (%.1f %%)' % (
        eacnt, 100.0 * eacnt / N, anynew, 100.0 * anynew / N, both, eacnt * anynew / N, anyall, 100.0 * anyall / N, N - anyall, 100.0 * (N - anyall) / N))
    pnone = (N - anyall) / N
    print('  heuristic residual: (25/2930) * %.3f = %.2e of all pairs if "no rank-0 route" and "no rank-one route" were independent; observed among the 25: %d (%.2f), among the twelve: %d (%.2f)' % (
        pnone, 25 / 2930 * pnone, len(none25), len(none25) / 25, len(left12), len(left12) / 12))
# F: the full scan r <= 120 (G2B_K.py 2 120 PART 2), as far as it has run
full = {}
for part in (0, 1):
    full.update(load('K_2_120_%d.jsonl' % part))
allpairs = [(r, s) for r in range(2, 121) for s in range(1, r) if __import__('math').gcd(r, s) == 1 and (r - s) % 2 == 1]
print('## F. All pairs with r <= 120: %d of %d scanned (in the order of r; the scan is cut by the time box if below %d)' % (len(full), len(allpairs), len(allpairs)))
if full:
    rmax_done = max(r for (r, s) in allpairs if all((r2, s2) in full for (r2, s2) in allpairs if r2 <= r)) if all(pr in full for pr in allpairs[:1]) else 0
    cnt = {n_: 0 for n_ in ROUTES}; anynew = eac = anyall = 0; none = []
    for pr, row in full.items():
        new = [n_ for n_ in ROUTES if applicable(n_, row[n_])]
        for n_ in new:
            cnt[n_] += 1
        e = bool(ea.get(pr))
        anynew += bool(new); eac += e; anyall += bool(new or e)
        if not (new or e):
            none.append(pr)
    Nf = len(full)
    print('  complete for r <= %d.  Applicable: %s' % (rmax_done, ', '.join('%s %d (%.1f %%)' % (n_, cnt[n_], 100.0 * cnt[n_] / Nf) for n_ in ROUTES)))
    print('  E_a (M2-U): %d (%.1f %%); some new route: %d (%.1f %%); some rank-one route (no class step needed): %d (%.1f %%); none: %d (%.1f %%)' % (
        eac, 100.0 * eac / Nf, anynew, 100.0 * anynew / Nf, anyall, 100.0 * anyall / Nf, len(none), 100.0 * len(none) / Nf))
    l25 = [pr for pr in none if pr in left25]
    print('  pairs scanned with no rank-one route AND no rank-0 route among the 17 (i.e. in the list of 25): %s' % sorted(l25))
    # parity: all five new curves with root number +1
    allplus = [pr for pr, row in full.items() if all(row[n_]['w'] == 1 for n_ in ROUTES)]
    print('  all five root numbers w(V), w(W), w(B+), w(B-), w(D) equal to +1 (rank >= 2 on each by parity, the generic rank being 1): %d of %d (%.1f %%; 2^-5 = 3.1 %%)' % (len(allplus), Nf, 100.0 * len(allplus) / Nf))
    for n_ in ROUTES:
        wm = sum(1 for row in full.values() if row[n_]['w'] == -1)
        r1 = sum(1 for row in full.values() if row[n_].get('hi') == 1)
        print('    %-2s: w = -1 at %d (%.1f %%); rank bound 1 at %d (%.1f %% of those with w = -1)' % (n_, wm, 100.0 * wm / Nf, r1, 100.0 * r1 / max(wm, 1)))
# G: the pair-curve rank-0 route (no class step): y^2 = F0 F8 and y^2 = L U have the 8 rational points t = 0,
# infinity, +-1 at every ratio; if the Jacobian has rank 0 and torsion of order 8, these are all.
pc = {}
for part in (0, 1):
    pc.update(load('ranks_pc_%d.jsonl' % part))
print('## G. The pair curves E_08 = Jac(F0 F8), E_LU = Jac(L U) at the square-type ratio: %d of %d pairs with r <= 120 scanned' % (len(pc), len(allpairs)))
if pc:
    def pc0(pr):
        j = pc.get(pr)
        return bool(j) and any(len(j[k]) == 3 and j[k][1] == 0 and j[k][2] == 8 for k in ('E08', 'ELU'))
    z08 = sum(1 for j in pc.values() if j['E08'][1] == 0); zLU = sum(1 for j in pc.values() if j['ELU'][1] == 0)
    other_t = sum(1 for j in pc.values() for k in ('E08', 'ELU') if j[k][1] == 0 and j[k][2] != 8)
    closed_pc = [pr for pr in pc if pc0(pr)]
    print('  rank bound 0: E_08 at %d, E_LU at %d; torsion of order other than 8 among these: %d; pairs at which the pair-curve argument applies (rank bound 0, torsion of order 8): %d (%.1f %%)' % (
        z08, zLU, other_t, len(closed_pc), 100.0 * len(closed_pc) / len(pc)))
    if full:
        both_scanned = [pr for pr in pc if pr in full]
        r1 = lambda pr: bool(ea.get(pr)) or any(applicable(n_, full[pr][n_]) for n_ in ROUTES)
        noclass = [pr for pr in both_scanned if r1(pr) or pc0(pr)]
        rest_ = [pr for pr in both_scanned if not (r1(pr) or pc0(pr))]
        print('  pairs with a candidate route that needs no class step (a rank-one route applicable, or a pair curve of rank bound 0): %d of %d (%.1f %%); without: %d' % (
            len(noclass), len(both_scanned), 100.0 * len(noclass) / len(both_scanned), len(rest_)))
        print('  of the pairs with no rank-one route, a pair curve has rank bound 0 (torsion of order 8) at %d' % sum(1 for pr in both_scanned if not r1(pr) and pc0(pr)))
        print('  pairs of the list of 25 with a pair curve of rank 0: %s' % sorted(pr for pr in left25 if pc0(pr)))
        print('  pairs with no route at all (none of the 17, no rank-one route, no pair curve of rank 0): %s' % sorted(pr for pr in rest_ if pr in left25))
allK = {n_: [row[n_]['K'] for row in list(Kleft.values()) + list(Ksam.values()) + list(full.values()) if row[n_].get('hi') == 1 and 'K' in row[n_]] for n_ in ROUTES}
print('## E. K over all rank-bound-1 cases computed (sample, full scan and the pairs of A, B; cases counted with repetition): %s' % {n_: (len(v), round(min(v), 2), round(max(v), 2)) for n_, v in allK.items() if v})
ok = ok and all(max(v) < THR[n_] for n_, v in allK.items() if v)
print('# matches' if ok else '# DIFFERS')
