"""Written by an AI model, not read by a person.

Round 14: the residual list of seven-square supports with centre root p^k q^l, k, l <= 6, after
  - the conductor's report that its agent X7 closed the 20 side supports (review z49; files not seen by this session:
    recorded here as reported, not checked),
  - statements 7H-D-2, 7H-D-3, 7H-D-4 (seven_cone_diagonal: the three supports (k,-k),(k,k),(k-1,-(k-1))),
  - statements 7H-S-7, 7H-S-8, 7H-S-9 (seven_cone_symmetric: the three supports (k,k),(k,-(k-1)),(k-1,-k)).
Input: seven_goal_eliminations/residual_k6_l6_round13b.txt and seven_cone_curves/conegeo_quotients.txt (genus table).
Output: residual_k6_l6_round14.txt, closed_round14.txt, and tallies on stdout.  No mathematics is done here: this is
bookkeeping, one line per support, with the invariant m (the three 2x2 minors of the support divided by their gcd)
and the genus of the lattice-reduced curve C_Lambda from seven_cone_curves.
Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_residual/update14.py
"""
import re, ast
from math import gcd
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE.parent / 'seven_goal_eliminations' / 'residual_k6_l6_round13b.txt').read_text().splitlines()
qt = (HERE.parent / 'seven_cone_curves' / 'conegeo_quotients.txt').read_text().splitlines()
genus = {}
for ln in qt:
    f = [x.strip() for x in ln.split('|')]
    if len(f) == 6 and re.match(r'^\d \d \(', f[0]):
        vecs = tuple(ast.literal_eval(v) for v in re.findall(r'\(-?\d+, -?\d+\)', f[0]))
        genus[vecs] = (int(f[1]), int(f[3]), int(f[4]))          # index, genus of C_Lambda, genus at block level
det = lambda a, b: a[0]*b[1] - a[1]*b[0]
head = ["Written by an AI model, not read by a person.",
        "Residual supports, k <= 6, l <= 6, one representative per sigma <-> sigmabar class, after round 14.",
        "Columns: k l | a b c | family | m = minors/gcd, index | status of each sign pattern that was open after round 13b.",
        "  OPEN[cone; genus g] = open; g = genus of the lattice-reduced curve C_Lambda (seven_cone_curves, 7H-G-3).",
        "  Side supports: closed according to the conductor (agent X7, review z49); not checked by this session."]
openl, closedl = [], []
tally = {'side (X7, as reported)': [0, 0], '7H-D': [0, 0], '7H-S': [0, 0], 'open': [0, 0]}
classes = {}
for ln in src:
    f = [x.strip() for x in ln.split('|')]
    if len(f) < 4 or not re.match(r'^\d+ \d+$', f[0]): continue
    k, l = map(int, f[0].split())
    vecs = tuple(ast.literal_eval(v) for v in re.findall(r'\(-?\d+, -?\d+\)', f[1]))
    pats = [x.strip() for x in f[3].split(';')]
    nopen = sum('OPEN' in x for x in pats)
    if 'side' in f[2]:
        assert nopen == 1
        tally['side (X7, as reported)'][0] += 1; tally['side (X7, as reported)'][1] += 1
        closedl.append(f"{f[0]} | {f[1]} | {f[2]} | " + '; '.join(x.replace('OPEN-side(mu = +3)', 'r14 CLOSED as reported by the conductor (X7, z49; not checked here)') for x in pats))
        continue
    mins = sorted(abs(det(vecs[i], vecs[j])) for i, j in ((0, 1), (0, 2), (1, 2)))
    g = gcd(gcd(mins[0], mins[1]), mins[2]); m = tuple(x // g for x in mins)
    if mins[0] == 0:
        key, stmt = '7H-D', {4: '7H-D-2', 5: '7H-D-3', 6: '7H-D-4'}[k]
        assert vecs == ((k, -k), (k, k), (k-1, -(k-1))) and k == l
    elif mins[1] == mins[2]:
        key, stmt = '7H-S', {4: '7H-S-7', 5: '7H-S-8', 6: '7H-S-9'}[k]
        assert vecs == ((k, k), (k, -(k-1)), (k-1, -k)) and k == l
    else:
        key = 'open'
    tally[key][0] += 1; tally[key][1] += nopen
    if key == 'open':
        idx, gl, gb = genus[vecs]; assert idx == g
        classes.setdefault((m, gl), []).append(vecs)
        openl.append(f"{f[0]} | {f[1]} | {f[2]} | m = {m}, index {g} | " + '; '.join(x.replace('OPEN[cone]', f'OPEN[cone; genus {gl}]') for x in pats))
    else:
        closedl.append(f"{f[0]} | {f[1]} | {f[2]} | m = {m}, index {g} | " + '; '.join(x.replace('OPEN[cone]', f'r14 CLOSED {stmt}') for x in pats))
(HERE / 'residual_k6_l6_round14.txt').write_text('\n'.join(head + openl) + '\n')
(HERE / 'closed_round14.txt').write_text('\n'.join(head[:1] + ["Supports closed in round 14 (or reported closed by the conductor), from the round-13b residual list."] + closedl) + '\n')
print("Written by an AI model, not read by a person.")
for key, (a, b) in tally.items(): print(f"{key}: {a} supports, {b} sign patterns")
print(f"cone supports before: {tally['7H-D'][0] + tally['7H-S'][0] + tally['open'][0]} ({tally['7H-D'][1] + tally['7H-S'][1] + tally['open'][1]} patterns); open after round 14: {tally['open'][0]} supports, {tally['open'][1]} sign patterns")
print("open supports by k + l:", {s: sum(1 for x in openl if sum(map(int, x.split('|')[0].split())) == s) for s in range(7, 13)})
print("open supports by class (m, genus of C_Lambda): " + '; '.join(f"{m} g={gl}: {len(v)}" for (m, gl), v in sorted(classes.items())))
ok = (tally['open'] == [28, 88] and tally['7H-D'] == [3, 12] and tally['7H-S'] == [3, 12] and tally['side (X7, as reported)'] == [20, 20])
print('# matches' if ok else '# DIFFERS')
