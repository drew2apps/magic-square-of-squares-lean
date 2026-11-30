"""Written by an AI model (z47), not read by a person.

Reconciled residual list for k, l <= 6 after round 13/13b, one line per (support, sign pattern), built from the
round-13 list (86 supports), round 13b's outputs, review z41's findings and z47's own checks, with one-to-one
consistency tests:
  (1) the 86 supports of the round-13 list = the 54 of residual_k6_l6_round13b.txt + the 32 of closed_round13b.txt,
      disjoint, same lines and families; patterns not OPEN in round 13 keep their status;
  (2) a pattern OPEN in round 13 is labelled 'r13b CLOSED' by the authors iff z47's classification (z41's LP engine,
      z47's rule) finds no genuine cone among its open alternatives, and 'OPEN[cone]' iff it finds one;
  (3) review z41's two F2 supports are among the 32; none of round 12's 11 pinch supports is among the 86.
Usage: python3 -I -B z47_reconcile.py Z41_DIR RP_DIR X7_RESIDUAL OUT_FILE
"""
import sys, re, pathlib
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, sys.argv[1])
import z41engine as E
RP = pathlib.Path(sys.argv[2]); OUT = pathlib.Path(sys.argv[4])
def rows(path):
    out = {}
    for ln in pathlib.Path(path).read_text().splitlines():
        if '|' not in ln or not re.match(r'\s*\d', ln): continue
        f = [x.strip() for x in ln.split('|')]
        pats = {}
        for pt in f[3].split(';'):
            m = re.match(r'\s*\(([-\d, ]+)\):(.*)', pt); pats[tuple(map(int, m.group(1).split(',')))] = m.group(2).strip()
        out[(f[0], f[1])] = (f[2], pats)
    return out
r13 = rows(RP / 'seven_goal_residual/residual_k6_l6_round13.txt')
open13b = rows(RP / 'seven_goal_eliminations/residual_k6_l6_round13b.txt')
closed13b = rows(RP / 'seven_goal_eliminations/closed_round13b.txt')
cl12 = rows(RP / 'seven_cyclotomic/closed_round12.txt')
x7 = rows(sys.argv[3])
ok = True
def check(c, msg):
    global ok
    if not c: ok = False; print("FAIL:", msg)
check(len(r13) == 86 and len(open13b) == 54 and len(closed13b) == 32, "counts 86 = 54 + 32")
check(set(open13b) | set(closed13b) == set(r13) and not (set(open13b) & set(closed13b)), "partition of the 86")
new = {**open13b, **closed13b}
cone_mine = {}
for key, (fam, pats) in r13.items():
    check(new[key][0] == fam, f"family {key}")
    k, l = map(int, key[0].split()); vecs = [tuple(map(int, x.split(','))) for x in re.findall(r'\(([^)]*)\)', key[1])]
    for eps, st in pats.items():
        st2 = new[key][1][eps]
        if not st.startswith('OPEN'): check(st2 == st, f"unchanged {key} {eps}"); continue
        if 'side' in fam: check(st2 == st, f"side unchanged {key} {eps}"); continue
        base, alts, info = E.support_constraints(k, l, vecs, eps); h = info['q'][2]; j = info['p'][2]
        cone = False
        for aq in alts['q']:
            for ap in alts['p']:
                cons = base + [aq[4], ap[4]]
                if E.decide_ineq(cons) in ('empty', 'noprime') or E.decide_ineq(cons + E.c2(k, l)) == 'empty': continue
                d1, d2 = aq[0], ap[0]
                if d1*d2 == 16*j*h or (k > j and d1*l == 4*h*(k - j)) or (l > h and d2*k == 4*j*(l - h)): continue
                if max(Fr(4*h, d1), Fr(l - h, k)) < min(Fr(d2, 4*j), Fr(l, k - j)): cone = True
        cone_mine[(key, eps)] = cone
        check((st2 == 'OPEN[cone]') == cone and (st2.startswith('r13b CLOSED') == (not cone)), f"cone/closed {key} {eps}: {st2}, mine cone={cone}")
F2 = [('3 5', '(3, -5) (3, 5) (2, -4)'), ('5 3', '(5, -3) (5, 3) (4, -2)')]
check(all(x in closed13b for x in F2), "z41's F2 supports among the 32")
pinch12 = [key for key, (fam, pats) in cl12.items() if any('pinch' in s for s in pats.values())]
check(len(pinch12) == 11 and not (set(pinch12) & set(r13)), "round 12's 11 pinch supports not in the 86")
# ---------------------------------------------------------------- the file
def method(st):
    if st.startswith('r13b CLOSED'):
        m = re.search(r'7G-E\(([^)]*)\)', st).group(1)
        tr = {'pinch': 'type I (7C-P, 7G-E-2) + 7G-E-1 + resultants', 'stripII': 'type II (7G-S, 7G-W(b), 7G-E-2) + 7G-E-1 + resultants',
              'stripIII': 'type III (7G-S, 7G-W(b), 7G-E-2) + 7G-E-1 + resultants', 'enum': 'bounded alternative enumerated (7G-E-4)',
              'C2': 'sweep (HC2)'}
        return 'round 13b: ' + '; '.join(tr[x] for x in m.split('+'))
    if st.startswith('r13 CLOSED 7G-M-1a'): return 'round 13: 7G-M-1a (mod 8; HgSide (b), (d))'
    if st.startswith('r10'): return 'round 10: ' + st
    if st.startswith('7C-'): return 'round 12: ' + st + (' (inequalities)' if st == '7C-proof' else ' (inequalities + (HC2))')
    return st
lines = ["Written by an AI model (z47), not read by a person.",
         "Reconciled residual list, seven squares, centre root p^k q^l, k, l <= 6, after rounds 12, 13, 13b and reviews z41, z47.",
         "One line per (support, sign pattern) of the 86 supports of seven_goal_residual/residual_k6_l6_round13.txt.",
         "Support counts: 86 (round 12's run; 84 after review z41's F2) -> 54 open after round 13b: 20 side, 9 interior, 25 shape 2b.",
         "Reconciliation: the 32 supports closed in 13b contain z41's two F2 supports ((3,-5),(3,5),(2,-4) and (5,-3),(5,3),(4,-2), both",
         "  'C2+pinch'; z41 closed them with its own elimination); 84 - 30 = 54. Round 12's 11 pinch supports (F1) are not among the 86",
         "  (closed in round 12; redone with the true signs by z41's independent elimination and by repro_round12.py part (b)).",
         "Columns: k l | lines | family | pattern | status | method | checked by",
         "Status OPEN-side: twist mu = +3 exactly (7G-M-1a with Lemma HgT); X7 claims (unreviewed, tier D) a Chabauty closure of the",
         "  (K, AL) = (5, 4) family, marked 'X7 claim'.  OPEN-cone: some pair of first-step factors gives a genuine cone.",
         "Checks by z47 for 'round 13b': z47_classify.py (196/196 open patterns, same alternatives), z47_stage1_check.py (400/400",
         "  systems, same survivors), z47_stage2_check.py (own resultants; see review for how many of the 968), z47_enum.py (bounded)."]
cnt = Counter(); scnt = Counter()
for key in sorted(r13, key=lambda x: (int(x[0].split()[0]) + int(x[0].split()[1]), x)):
    fam, pats = new[key]
    sopen = key in open13b; scnt[('open ' if sopen else 'closed ') + ('side' if 'side' in fam else fam)] += 1
    for eps in sorted(pats, reverse=True):
        st = pats[eps]
        if st.startswith('OPEN-side'):
            status = 'OPEN-side mu=+3'; meth = '-'
            chk = 'X7 claim (Chabauty, X7-C54)' if 'X7-C54' in x7.get(key, ('', {}))[1].get(eps, '') else '-'
        elif st.startswith('OPEN'):
            status = 'OPEN-cone'; meth = '-'; chk = 'z47 classify: cone'
        else:
            status = 'CLOSED'; meth = method(st)
            chk = ('z47 classify+stage1+stage2(sample)+enum; z41 LP' if st.startswith('r13b') else
                   ('z47 by hand; X7 same 20 patterns' if st.startswith('r13 CLOSED') else 'z41 (round 12 review) / z38'))
        cnt[status] += 1
        lines.append(f"{key[0]} | {key[1]} | {fam} | {eps} | {status} | {meth} | {chk}")
lines.append(f"# patterns: {dict(sorted(cnt.items()))}; supports: {dict(sorted(scnt.items()))}")
lines.append("# consistency checks (1)-(3): " + ("all hold" if ok else "FAILED"))
OUT.write_text('\n'.join(lines) + '\n')
print("Written by an AI model (z47), not read by a person.")
print("patterns:", dict(sorted(cnt.items()))); print("supports:", dict(sorted(scnt.items())))
print("cone patterns (mine):", sum(cone_mine.values()), "of", len(cone_mine))
print("# matches" if ok else "# DIFFERS")
