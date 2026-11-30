"""Written by an AI model (z47), not read by a person.

Independent bookkeeping check of round 13b's run (`run_elim.txt`): for every non-side support of
`seven_goal_residual/residual_k6_l6_round13.txt` and every OPEN sign pattern, list the alternatives (pairs of
first-step factors) that are NOT closed by the inequalities or by the sweep (HC2), using review z41's engine
(own LP in 45-digit arithmetic, own step data in the file's frame, PARI factors; z41engine.py, z41lib.py), and
classify each with z47's own rule: strip type I / II / III if its degree identity holds (first in that order),
otherwise bounded if theta_lo > theta_hi, otherwise genuine cone (CONES.md section 3).  Compare per sign pattern
with the multiset (d1, d2, class) read off `run_elim.txt`.
Usage: python3 -I -B z47_classify.py Z41_DIR RESIDUAL13 RUN_ELIM_TXT
"""
import sys, re
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, sys.argv[1])
import z41engine as E
rows = E.parse(sys.argv[2])
run = open(sys.argv[3]).read().splitlines()

def theirs():
    out = {}; cur = None; pat = None
    for ln in run:
        m = re.match(r'(\d+) (\d+) \| (.*) \| (.*)$', ln)
        if m and not ln.startswith(' '):
            cur = (m.group(1) + ' ' + m.group(2), m.group(3).strip()); continue
        m = re.match(r'\s+\(([-\d, ]+)\) \[normal form', ln)
        if m: pat = tuple(map(int, m.group(1).split(','))); out[(cur, pat)] = Counter(); continue
        m = re.match(r'\s+factors #\S+ \(deg (\d+)\), #\S+ \(deg (\d+)\): (.*)', ln)
        if m:
            d1, d2, rest = int(m.group(1)), int(m.group(2)), m.group(3)
            if rest.startswith('type'): cls = 'strip ' + rest.split()[1]
            elif rest.startswith('bounded'): cls = 'bounded'
            elif rest.startswith('genuine cone'): cls = 'cone'
            else: cls = '?' + rest
            out[(cur, pat)][(d1, d2, cls)] += 1
    return out
TH = theirs()

print("Written by an AI model (z47), not read by a person.")
nsame = ndiff = 0; mine_all = {}
for k, l, vecs, fam, pats in rows:
    if 'side' in fam: continue
    vtxt = ' '.join(f"({a}, {b})" for a, b in vecs)
    for eps, st in pats:
        if not st.startswith('OPEN'): continue
        base, alts, info = E.support_constraints(k, l, vecs, eps)
        h = info['q'][2]; j = info['p'][2]
        cnt = Counter()
        for aq in alts['q']:
            for ap in alts['p']:
                cons = base + [aq[4], ap[4]]
                if E.decide_ineq(cons) in ('empty', 'noprime'): continue
                if E.decide_ineq(cons + E.c2(k, l)) == 'empty': continue
                d1, d2 = aq[0], ap[0]
                if d1*d2 == 16*j*h: cls = 'strip I'
                elif k > j and d1*l == 4*h*(k - j): cls = 'strip II'
                elif l > h and d2*k == 4*j*(l - h): cls = 'strip III'
                else:
                    lo = max(Fr(4*h, d1), Fr(l - h, k)); hi = min(Fr(d2, 4*j), Fr(l, k - j))
                    cls = 'bounded' if lo > hi else 'cone'
                cnt[(d1, d2, cls)] += 1
        key = ((f"{k} {l}", vtxt), eps)
        t = TH.get(key)
        same = (t == cnt)
        nsame += same; ndiff += (not same)
        mine_all[key] = cnt
        if not same: print("DIFF", key, "mine", dict(cnt), "theirs", dict(t) if t is not None else None)
tot = Counter()
for c in mine_all.values(): tot.update(x[2] for x in c.elements())
print("open sign patterns compared:", nsame + ndiff, " same multiset:", nsame, " different:", ndiff)
print("alternatives by class (mine):", dict(sorted(tot.items())))
pc = Counter('cone' if any(x[2] == 'cone' for x in c) else ('bounded' if any(x[2] == 'bounded' for x in c) else ('strips' if c else 'none'))
             for c in mine_all.values())
print("sign patterns by worst alternative (mine):", dict(sorted(pc.items())))
sup = {}
for (s, e), c in mine_all.items(): sup.setdefault(s, []).append(any(x[2] == 'cone' for x in c))
print("supports with a genuine cone in some open pattern:", sum(any(v) for v in sup.values()), " without:", sum(not any(v) for v in sup.values()))
